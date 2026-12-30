"""Check references, dependency imports and release file integrity."""
import sys
import re
import json
import yaml
from PIL import ImageCms
from jsonschema import Draft202012Validator
from core import ROOT,registry,load,read,digest,require

manifest=ROOT/'DISTRIBUTION.json'
files={p.relative_to(ROOT).as_posix():p for p in ROOT.rglob('*') if p.is_file()
       and p!=manifest and not {'.git','.venv','__pycache__'}.intersection(p.relative_to(ROOT).parts)}
front=yaml.safe_load(read(ROOT/'SKILL.md').split('---')[1])
require(front['name']=='merchapparel' and front['description'],'frontmatter')
ui=yaml.safe_load(read(ROOT/'agents/openai.yaml'))['interface']
for key in ('icon_small','icon_large'):
    require((ROOT/ui[key]).is_file(),key)
Draft202012Validator.check_schema(load(ROOT/'schemas/supplier.json'))
print(registry())
for name,p in files.items():
    require(not p.is_symlink() and p.resolve().is_relative_to(ROOT),'outside root')
    if p.suffix=='.json':
        load(p)
    if p.suffix=='.py':
        compile(read(p),name,'exec')
    if p.suffix!='.md':
        continue
    text=read(p)
    for link in re.findall(r'\]\(([^)]+)\)',text):
        if not link.startswith('https://'):
            require((p.parent/link).resolve().is_relative_to(ROOT) and (p.parent/link).is_file(),link)
    for link in re.findall(r'(?<![\w/<.-])(?:[\w-]+/)*[\w-]+\.(?:md|py|json|yaml|txt)\b',text):
        if link in ('OUTSIDE.json','image-manifest.json','llms.txt'):
            continue
        require(any((folder/link).is_file() for folder in [p.parent,ROOT,ROOT/'references',ROOT/'scripts',ROOT/'references/platforms']),name+' missing '+link)
    if p.stem in ('category-routing','creator-category-fit-matrix','product-intelligence','size-intelligence'):
        require(not re.search('Fourthwall|Printful|Yoycol',text,re.I),name+' supplier leak')
result={'version':front['metadata']['version'],'sha256':{k:digest(v) for k,v in sorted(files.items())}}
if sys.argv[1:]==['--build']:
    manifest.write_bytes(json.dumps(result,indent=2).encode())
require(result==load(manifest),'distribution mismatch')
print('Verified',len(files),'files plus manifest')
