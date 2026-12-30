"""Deterministic batch runner. Requires prepared internal-core lists and a C++ build."""
from pathlib import Path
import subprocess
import sys
import json

root=Path(__file__).resolve().parent
folder=root/'tmp'/'fans_v1'
folder.mkdir(exist_ok=True,parents=True)


def run(m,p):
    source=root/'tmp'/'cores_v1'/f'{p}.txt'
    total=len(source.read_text().splitlines())
    final=folder/f'{m}-{p}.txt'
    if final.exists():
        print('available',m,p,flush=True)
        return
    work=folder/f'parts_{m}_{p}'
    work.mkdir(exist_ok=True)
    stats=[]
    step=max(1,min(40,total//20))
    for start in range(0,total,step):
        stop=min(start+step,total)
        out=work/f'{start}-{stop}.txt'
        meta=out.with_suffix('.json')
        if not (out.exists() and meta.exists()):
            tmp=out.with_suffix('.new')
            with tmp.open('w') as f:
                result=subprocess.run([str(root/'tmp'/'fancheck'),str(m),
                     str(source),str(start),str(stop)],check=True,stdout=f,
                     stderr=subprocess.PIPE,text=True)
            data=[int(v) for v in result.stderr.split()[-3:]]
            tmp.replace(out)
            tmp.write_text(json.dumps(data))
            tmp.replace(meta)
        stats.append((out,json.loads(meta.read_text())))
    tmp=final.with_suffix('.next')
    with tmp.open('wb') as f:
        for out,_ in stats:
            f.write(out.read_bytes())
    tmp.replace(final)
    print(m,p,*map(sum,zip(*(t for path,t in stats))),flush=True)


if __name__=='__main__':
    m=int(sys.argv[1])
    for p in range(3,m-5):
        run(m,p)
