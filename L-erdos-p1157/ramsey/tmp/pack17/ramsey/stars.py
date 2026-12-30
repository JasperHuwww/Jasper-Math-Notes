"""Deterministic, resumable census of components by size and number of internal blocks."""
from pathlib import Path
import subprocess
import sys
import json

root=Path(__file__).resolve().parent
folder=root/'tmp'/'stars_v1'
folder.mkdir(exist_ok=True,parents=True)


def run(m,p):
    source=root/'tmp'/'cores_v1'/f'{p}.txt'
    total=len(source.read_text().splitlines())
    work=folder/f'{m}-{p}'
    work.mkdir(exist_ok=True)
    stats=[]
    for start in range(0,total,500):
        stop=min(start+500,total)
        out=work/f'{start}-{stop}.txt'
        meta=out.with_suffix('.json')
        if not (out.exists() and meta.exists()):
            tmp=out.with_suffix('.new')
            with tmp.open('w') as f:
                result=subprocess.run([str(root/'tmp'/'starcheck'),str(m),
                     str(source),str(start),str(stop)],check=True,stdout=f,
                     stderr=subprocess.PIPE,text=True)
            data=[int(v) for v in result.stderr.split()[-4:]]
            assert data[:2]==[start,stop]
            tmp.replace(out)
            tmp.write_text(json.dumps(data))
            tmp.replace(meta)
        stats.append(json.loads(meta.read_text())[2:])
    print(m,p,*map(sum,zip(*stats)),flush=True)


if __name__=='__main__':
    m=int(sys.argv[1])
    for p in range(3,m-5):
        run(m,p)
