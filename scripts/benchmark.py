"""Static reference token counts, excluding runtime messages and tool results."""
import os
import time
import tiktoken
from core import ROOT, read

cache=ROOT.home()/'AppData/Local/Temp/data-gym-cache'
if cache.exists():
    os.environ.setdefault('TIKTOKEN_CACHE_DIR',str(cache))
enc=tiktoken.get_encoding('o200k_base')
refs=ROOT/'references'
routes={'fit':['size-intelligence.md','platforms/yoycol.json'],
        'print':['engineering.md','production.md','methods/dtg.md','platforms/printful.json'],
        'edit':['studio.md','material-fidelity.md'],
        'all':[str(p.relative_to(refs)) for p in refs.rglob('*') if p.is_file()]}
enc.encode('warmup')
for route,files in routes.items():
    start=time.perf_counter()
    total=sum(len(enc.encode(read(p))) for p in [ROOT/'SKILL.md',*[refs/f for f in files]])
    print(route,len(files)+1,total,'tokens',round((time.perf_counter()-start)*1000,2),'ms read+encode')
