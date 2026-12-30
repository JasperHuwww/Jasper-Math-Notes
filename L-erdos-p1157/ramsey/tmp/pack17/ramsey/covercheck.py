"""Reproducible, batched search for short supports via star constraints."""
from pathlib import Path
import subprocess
import sys
import json

root=Path(__file__).resolve().parent
cache=root/'tmp'/'supports_v1'
cache.mkdir(exist_ok=True,parents=True)


def part(m,p,source,start,stop):
    work=cache/f'{m}-{p}'
    work.mkdir(exist_ok=True)
    data=work/f'{start}-{stop}.json'
    if data.exists():
        return json.loads(data.read_text())
    with subprocess.Popen([str(root/'tmp'/'starcheck'),str(m),str(source),str(start),str(stop)],
                          stdout=subprocess.PIPE,stderr=subprocess.PIPE) as proc:
        child=subprocess.run([str(root/'tmp'/'witness')],stdin=proc.stdout,stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE,text=True)
        proc.stdout.close()
        stat=proc.stderr.read().decode()
        rc=proc.wait()
    if rc or child.returncode:
        raise RuntimeError([m,p,start,stop,stat,child.stderr])
    lo,hi,visited,heavy=map(int,stat.split()[-4:])
    assert (lo,hi)==(start,stop)
    rows=[list(map(int,t.split())) for t in child.stdout.splitlines()[1:]]
    assert all(r[:2]==[m,p] for r in rows) and sum(r[3] for r in rows)==heavy
    obj=dict(visited=visited,heavy=heavy,rows=rows,examples=child.stderr)
    tmp=data.with_suffix('.next')
    tmp.write_text(json.dumps(obj))
    tmp.replace(data)
    return obj


def check(m,p):
    source=root/'tmp'/'cores_v1'/f'{p}.txt'
    total=sum(1 for _ in source.open())
    assert total>0
    size=250 if p<=9 else 1000
    rows={}
    visited=0
    for start in range(0,total,size):
        z=part(m,p,source,start,min(total,start+size))
        visited+=z['visited']
        for _,_,pos,recs,E,A,B in z['rows']:
            n,e,a,b=rows.get(pos,(0,0,999,999))
            rows[pos]=(n+recs,max(E,e),min(A,a),min(B,b))
    for pos,row in sorted(rows.items()):
        print(m,p,pos,*row,flush=True)
    print('tested',m,p,total,visited,file=sys.stderr,flush=True)


if __name__=='__main__':
    lo,hi=map(int,sys.argv[1:3])
    print("m p positive records max_E min_pairs min_blocks",flush=True)
    for m in range(lo,hi+1):
        for p in range(3,m-5):
            if len(sys.argv)>3 and p not in list(map(int,sys.argv[3:])):continue
            check(m,p)
