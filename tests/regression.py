"""Run on synthetic data. No supplier network or image generation."""
import json,sys,tempfile
from pathlib import Path
from copy import deepcopy
from PIL import Image,ImageCms
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from core import load,ROOT,inspect,panels,registry,card,budget,digest,require
from collections import Counter
counts=Counter()
def test(group,ok):
    require(ok,f"{group} case {counts[group]+1}")
    counts[group]+=1
def rejects(group,fn):
    try:
        fn()
    except (ValueError,KeyError,OSError,TypeError):
        test(group,True)
    else:
        test(group,False)

for slug in registry()['refresh_or_unknown']:
    c=load(ROOT/'references/platforms'/(slug+'.json'))
    for k in c:
        rejects('schema',lambda:card({i:v for i,v in c.items() if i!=k}))
    for url in ['https://','https://a..com','https://127.0.0.1','https://a.local','http://a.com','https://x.com/?token=1']:
        rejects('schema',lambda:card(c|{'sources':[url]}))
    for k in c['evidence']:
        v=deepcopy(c)
        v['evidence'][k]['checked']='2000-01-01'
        test('freshness',k in card(v))
        v['evidence'][k]['checked']='2100-01-01'
        rejects('freshness',lambda:card(v))
    rejects('schema',lambda:card(c|{'color':123}))
    test('schema','formats' in card(c|{'formats':None}))

with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    f=root/'front.png'
    profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
    for n in [8,17,32,63,100,128,200,256]:
        im=Image.new('RGBA',(n,n),'red')
        im.save(f,icc_profile=profile)
        test('art',inspect(f,background='opaque')['checks']['background']=='checked')
        test('art',inspect(f,background='transparent')['failures'])
        test('art',inspect(f,profile='CMYK')['failures'])
        test('art',inspect(f,profile=inspect(f)['icc'])['checks']['profile']=='checked')
        test('art',inspect(f,formats=['JPEG'])['failures'])
        test('art',inspect(f,px=[n+1,n])['failures'])
        test('art',inspect(f,inches=[1,2],dpi=n)['failures'])
        test('art',not inspect(f,inches=[1,1],dpi=n)['failures'])
        test('art',inspect(f,max_bytes=2)['failures'])
        test('art',inspect(f,mode='RGB')['failures'])
        im.putpixel((1,1),(0,0,0,0))
        im.save(f)
        test('art',inspect(f,background='transparent')['status']=='failed')
        im.putpixel((0,1),(0,0,0,0))
        im.save(f)
        test('art',inspect(f,background='transparent')['status']=='pending')
        test('art',inspect(f,profile='sRGB')['status']=='pending')
        rejects('art',lambda:inspect(f,inches=[n,0]))
    base=budget(root)
    other=root/'back.png'
    other.write_bytes(f.read_bytes())
    test('budget',budget(root,base)['growth_bytes']==f.stat().st_size)
    test('budget',budget(root,base,duplicates=True)['duplicates'])
    test('budget',budget(root,base,999999999)['over'])
    test('budget',not budget(root,base)['over'])
    rejects('budget',lambda:budget(root,{'root':'other'}))
    rejects('budget',lambda:budget(root,forecast=-1))
    spec=dict.fromkeys('placement bleed safe_area orientation mirror continuity'.split(),'fixture')
    spec['constraints']=dict(px=[256,256],inches=[1,1],dpi=150,formats=['PNG'],background='transparent')
    ids='supplier sku variant size method template template_revision art_revision'.split()
    data=dict.fromkeys(ids,'example')
    data['required']={'front':spec,'back':spec|{'shared_with':'front','reason':'identical'}}
    data['exports']=[dict(id=p.stem,file=p.name,sha256=digest(p)) for p in (f,other)]
    path=root/'map.json'
    def run(d):
        path.write_text(json.dumps(d))
        return panels(path)
    initial=run(data)
    test('panels',initial['status']=='pending')
    for k in ids:
        rejects('panels',lambda:run(data|{k:None}))
        test('panels',run(data|{k:'changed'})['fingerprint']!=initial['fingerprint'])
    for k in spec:
        d=deepcopy(data)
        del d['required']['front'][k]
        rejects('panels',lambda:run(d))
    for k in spec['constraints']:
        d=deepcopy(data)
        del d['required']['back']['constraints'][k]
        rejects('panels',lambda:run(d))
    for exports in [[],data['exports'][:1],data['exports']*2,data['exports']+[dict(id='extra')]]:
        rejects('panels',lambda:run(data|{'exports':exports}))
    rejects('panels',lambda:run(data|{'required':dict(front=spec,back=spec)}))
    try:
        run(data|{'required':dict(front=spec,left_sleeve=spec,right_sleeve=spec),'exports':data['exports']*2})
    except ValueError as exc:
        test('panels',all(x in str(exc) for x in ['left_sleeve','right_sleeve',"unexpected=['back']","duplicates=['back', 'front']"]))
    else:
        test('panels',False)
    other.write_bytes(b'changed')
    rejects('panels',lambda:run(data))
print(dict(counts),'total',sum(counts.values()))
