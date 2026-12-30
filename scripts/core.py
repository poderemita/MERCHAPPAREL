"""Read-only project and supplier utilities."""
import datetime as dt
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT/'references/platforms'


def read(p):
    return Path(p).read_text(encoding='utf8')


def load(p):
    return json.loads(read(p))


def digest(p):
    with Path(p).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def card(data, days=90):
    from jsonschema import Draft202012Validator, FormatChecker
    validator = Draft202012Validator(load(ROOT/'schemas/supplier.json'), format_checker=FormatChecker())
    err = next(validator.iter_errors(data), None)
    if err:
        raise ValueError(f"{err.json_path}: {err.message}")
    for url in data['sources']:
        host = urlsplit(url).hostname
        require(host and all(re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?',s) for s in host.split('.')), 'invalid host')
        require(not host.endswith(('.local','.internal','.localhost')), 'private host')
    stale = []
    for key, rule in data['evidence'].items():
        for item in [rule]+rule['exceptions']:
            require(item['source'] in data['sources'], 'unlisted source')
            age = (dt.date.today()-dt.date.fromisoformat(item['checked'])).days
            require(age >= 0, 'future evidence')
            if age > days or data[key] is None:
                stale.append(key)
    return sorted(set(stale))


def registry(candidate=None, days=90):
    files = {p.stem:p for p in CARDS.glob('*.json')}
    if candidate:
        files[candidate.stem] = candidate
    require(files, 'empty registry')
    seen, result = set(), {}
    for slug, p in files.items():
        require(p.stat().st_size < 8192 and re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',slug), 'invalid slug or size')
        data = load(p)
        result[slug] = card(data,days)
        names = {x.strip().casefold() for x in [slug,data['name'],*data['aliases']]}
        require(not names & seen, 'duplicate supplier')
        seen.update(names)
    return {'refresh_or_unknown':result}


def budget(root, baseline=None, forecast=0, mib=250, duplicates=False):
    root = root.resolve()
    require(root.is_dir() and forecast>=0 and mib>0, 'invalid budget')
    sizes, groups, categories = {}, {}, {}
    for p in root.rglob('*'):
        if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(root):
            continue
        name = p.relative_to(root).as_posix()
        sizes[name] = p.stat().st_size
        category = name.split('/')[0] if '/' in name else 'root'
        categories[category] = categories.get(category,0)+sizes[name]
        if duplicates:
            groups.setdefault(digest(p),[]).append(name)
    if baseline:
        require(baseline['root']==str(root),'baseline root mismatch')
    prior = baseline['files'] if baseline else {}
    added = sum(max(0,n-prior.get(k,0)) for k,n in sizes.items())
    return dict(root=str(root),files=sizes,total=sum(sizes.values()),baseline=sum(prior.values()),
                growth_bytes=added,forecast_bytes=forecast,projected_total=sum(sizes.values())+forecast,
                over=added+forecast>mib*1048576,by_folder=categories,
                duplicates=[v for v in groups.values() if len(v)>1])


def inspect(path, inches=None, dpi=None, formats=None, background=None, px=None,
            max_bytes=None, profile=None, mode=None):
    from PIL import Image, ImageCms
    import io, math
    pair=lambda a: isinstance(a,(tuple,list)) and len(a)==2 and all(type(x) in (int,float) and math.isfinite(x) and x>0 for x in a)
    require(not inches or pair(inches),'invalid inches')
    require(dpi is None or (inches and type(dpi) in (int,float) and math.isfinite(dpi) and dpi>0),'positive DPI needs inches')
    require(background in (None,'opaque','transparent'),'unknown background')
    with Image.open(path) as im:
        w,h=im.size
        alpha=im.convert('RGBA').getchannel('A')
        hist=alpha.histogram()
        edge=sum(alpha.crop(box).histogram()[0] for box in [(0,0,w,1),(0,h-1,w,h),(0,0,1,h),(w-1,0,w,h)])
        blob=im.info.get('icc_profile')
        icc=ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(blob))).strip() if blob else None
        ppi=[w/inches[0],h/inches[1]] if inches else None
        size=path.stat().st_size
        checks={}
        def record(k,result):
            checks[k]='unknown' if result is None else 'checked' if result else 'failed'
        record('visible',sum(hist[1:])>0)
        record('extension',Image.registered_extensions().get(path.suffix.lower())==im.format)
        record('format',im.format in formats if formats else None)
        record('canvas',list(px)==[w,h] if px else None)
        record('resolution',min(ppi)>=dpi if dpi else None)
        record('bytes',size<=max_bytes if max_bytes else None)
        record('mode',im.mode==mode if mode else None)
        record('profile',icc.casefold()==profile.casefold() if profile and icc else None)
        record('background',None)
        if background=='opaque':
            record('background',hist[255]==w*h)
        if background=='transparent':
            record('background',False if not hist[0] else None)
            record('edge_cutout',edge>0 if hist[0] else False)
        failures=[k for k,v in checks.items() if v=='failed']
        return dict(pixels=[w,h],mode=im.mode,format=im.format,icc=icc,bytes=size,effective_ppi=ppi,
                    transparent=hist[0],coverage=hist[0]/(w*h),partial=sum(hist[1:255]),
                    border_clear=edge/(2*w+2*h),checks=checks,failures=failures,
                    status='failed' if failures else 'pending' if 'unknown' in checks.values() else 'mechanical_only')


def panels(path):
    data=load(path)
    base=path.resolve().parent
    identity=['supplier','sku','variant','size','method','template','template_revision','art_revision']
    absent=[k for k in identity if not isinstance(data.get(k),str) or not data[k].strip()]
    spec=data['required']
    assets=data['exports']
    require(isinstance(spec,dict) and spec and isinstance(assets,list),'missing map')
    ids=[a['id'] for a in assets]
    missing=sorted(set(spec)-set(ids))
    extra=sorted(set(ids)-set(spec))
    duplicates=sorted({k for k in ids if ids.count(k)>1})
    require(not (absent or missing or extra or duplicates),f'missing_identity={absent}, missing={missing}, unexpected={extra}, duplicates={duplicates}')
    seen,results={},{}
    for a in assets:
        key=a['id']
        r=spec[key]
        require(all(isinstance(r.get(k),str) and r[k].strip() for k in
                    ['bleed','safe_area','orientation','mirror','continuity','placement']), 'missing panel instructions')
        file=(base/a['file']).resolve()
        require(file.is_relative_to(base) and file.is_file(),'invalid local file')
        sha=digest(file)
        require(a['sha256']==sha,'art changed')
        if sha in seen:
            require(r.get('shared_with')==seen[sha] and r.get('reason'),'undocumented reuse')
        else:
            seen[sha]=key
        opts=r['constraints']
        require(all(opts.get(k) for k in ['px','inches','dpi','formats','background']), 'missing print constraints')
        require(isinstance(opts['formats'],list),'formats must be a list')
        results[key]=inspect(file,**opts)
    fingerprint=hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()
    return dict(fingerprint=fingerprint,panels=results,status='failed' if any(x['failures'] for x in results.values()) else 'pending',
                review='Compare the fingerprint with the prior review. Confirm every unknown, seam, guide and placement in the designer.')

