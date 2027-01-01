"""Resume the standard branches (all but five high-degree branches) by source identity. Run an already compiled binary."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import time

base=Path(__file__).resolve().parent
program=base/'tmp'/'check_eighteen_five'
source=base/'check_eighteen_five.cpp'
params={11:(1,3,7),12:(1,2,9),13:(1,1,9),14:(1,1,9),15:(2,2,9),16:(2,1,9),17:(5,1,9)}
identity=sha256(source.read_bytes()+program.read_bytes()).hexdigest()
cache=base/'tmp'/('eighteen-'+identity)
cache.mkdir(parents=True,exist_ok=True)


def valid(text,m,d,coeff):
    lines=text.splitlines()
    if len(lines)!=m or lines[0]!='branch '+' '.join(map(str,(m,d,*coeff))) or lines[-1]!=f'finished {m} {d}':
        return False
    last=1
    for level,line in enumerate(lines[1:-1],3):
        a=line.split()
        if len(a)!=12 or a[:5]!=[str(m),str(d),'layer',str(level),'attempts'] or a[6::2]!=['families','expanded','tested']:
            return False
        attempts,count,expanded,tested=map(int,a[5::2])
        if not (0<=count<=attempts and 0<=expanded<=last and tested>=last and (level==m or tested==last)):
            return False
        last=count
    return not last


def run(m,d,coeff):
    f=cache/f"{m}-{d}.txt"
    if f.exists():
        content=f.read_text()
        assert valid(content,m,d,coeff)
        return content
    args=[str(program),*map(str,(m,d,*coeff))]
    start=time.monotonic()
    task=subprocess.run(args,cwd=base,capture_output=True,text=True)
    if task.returncode or not valid(task.stdout,m,d,coeff):
        print(task.stdout,task.stderr,flush=True)
        raise RuntimeError(args)
    tmp=f.with_suffix('.partial')
    tmp.write_text(task.stdout)
    tmp.replace(f)
    print(m,d,'seconds',round(time.monotonic()-start,2),flush=True)
    return task.stdout


if __name__=='__main__':
    sizes=list(map(int,sys.argv[1:])) or [14,15,16,17,11,12,13]
    print(identity,flush=True)
    for m in sizes:
        for d in range(5,(m if m<=15 else 14)):
            run(m,d,params[m])
    if set(sizes)==set(params):
        assert sha256(source.read_bytes()+program.read_bytes()).hexdigest()==identity
        path=base/'eighteen-five-low.txt'
        stage=path.with_suffix('.partial')
        stage.write_text(''.join(run(m,d,params[m]) for m in sorted(params) for d in range(5,(m if m<=15 else 14))))
        stage.replace(path)
        print('complete',sum((m if m<=15 else 14)-5 for m in sizes))
