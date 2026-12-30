"""Run from the skill root with Python 3.11+."""
import argparse
import json
from pathlib import Path
from core import registry, inspect, panels, budget, load


def main():
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest='task',required=True)
    reg=sub.add_parser('registry')
    reg.add_argument('--candidate',type=Path)
    reg.add_argument('--days',type=int,default=90)
    for name in ('art','panels','budget'):
        cmd=sub.add_parser(name)
        cmd.add_argument('path',type=Path)
        if name=='art':
            cmd.add_argument('--px',nargs=2,type=int)
            cmd.add_argument('--inches',nargs=2,type=float)
            cmd.add_argument('--dpi',type=float)
            cmd.add_argument('--formats',nargs='+',type=str.upper)
            cmd.add_argument('--background',choices=['opaque','transparent'])
            cmd.add_argument('--max-bytes',type=int)
            cmd.add_argument('--profile')
            cmd.add_argument('--mode')
        if name=='budget':
            cmd.add_argument('--baseline',type=load)
            cmd.add_argument('--snapshot',type=Path)
            cmd.add_argument('--duplicates',action='store_true')
            cmd.add_argument('--forecast',type=int,default=0)
            cmd.add_argument('--mib',type=float,default=250)
    args=vars(parser.parse_args())
    task=args.pop('task')
    snapshot=args.pop('snapshot',None)
    out=dict(registry=registry,art=inspect,panels=panels,budget=budget)[task](**args)
    if snapshot:
        with snapshot.open('x',encoding='utf8') as f:
            json.dump(out,f)
    out.pop('files',None)
    print(json.dumps(out))
    return {'failed':1,'pending':3}.get(out.get('status'),0)


if __name__=='__main__':
    try:
        status=main()
    except Exception as exc:
        print(json.dumps({'status':'invalid','reason':str(exc)}))
        status=2
    raise SystemExit(status)
