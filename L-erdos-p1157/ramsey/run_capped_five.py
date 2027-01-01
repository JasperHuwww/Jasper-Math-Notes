"""Bound permutation work per incidence key. Only equal keys can merge.

A partial permutation list may generate more representatives. Sorting the
incidence columns of one actual block permutation still gives an exact
reconstruction of the rooted family whenever two such keys coincide.
"""
from pathlib import Path
from hashlib import sha256
import subprocess
import sys
import time
from tempfile import TemporaryDirectory

base=Path(__file__).resolve().parent
src=base/'check_eighteen_five.cpp'
storage=base/'tmp'
source=src.read_text()
old='''    for(auto &p:groups) parts.push_back(p.second);'''
new='''    int remaining=1024;
    for(auto &p:groups){
        int cost=1;
        for(int i=2;i<=int(p.second.size())&&cost<=remaining;++i)cost*=i;
        if(cost<=remaining){
            parts.push_back(p.second);
            remaining/=cost;
        }else{
            ++caps;
            for(int i:p.second)parts.push_back({i});
        }
    }'''
assert source.count(old)==1
source=source.replace(old,new).replace('Key code(', 'long long caps=0;\nKey code(')
source=source.replace('cout<<"finished "', 'cerr<<"permutation caps "<<caps<<endl;\n    cout<<"finished "')
key=sha256(source.encode()).hexdigest()
cache=storage/('capped-'+key)
cache.mkdir(parents=True,exist_ok=True)


def valid(content,args):
    m,d,p,h,w=args
    lines=content.splitlines()
    assert len(lines)==m+1 and lines[0]=='branch '+' '.join(map(str,args))
    assert lines[-1].startswith('permutation caps ') and int(lines[-1].split()[-1])>=0
    assert lines[-2]==f'finished {m} {d}'
    parents=1
    for i,line in enumerate(lines[1:-2],3):
        items=line.split()
        assert len(items)==12 and items[:5]==[str(m),str(d),'layer',str(i),'attempts']
        assert items[6::2]==['families','expanded','tested']
        tries,children,opened,checked=map(int,items[5::2])
        assert 0<=children<=tries and 0<=opened<=parents<=checked
        assert i==m or checked==parents
        parents=children
    assert parents==0


def run(exe,args):
    f=cache/('-'.join(map(str,args))+'.txt')
    if f.exists():
        content=f.read_text()
        valid(content,args)
        return content
    start=time.monotonic()
    proc=subprocess.run([str(exe),*map(str,args)],text=True,capture_output=True)
    text=proc.stdout+proc.stderr
    if proc.returncode:
        print(text,flush=True)
        raise RuntimeError(args)
    valid(text,args)
    stage=f.with_suffix('.partial')
    stage.write_text(text)
    stage.replace(f)
    print(args,round(time.monotonic()-start,2),proc.stderr.strip(),flush=True)
    return text


def execute(options,path=None):
    print(key,flush=True)
    with TemporaryDirectory(dir=storage) as td:
        folder=Path(td)
        cpp=folder/'test.cpp'
        exe=folder/'test'
        cpp.write_text(source)
        subprocess.run(['clang++','-O3','-Wall','-Wextra','-std=c++17',str(cpp),'-o',str(exe)],check=True)
        results=[run(exe,args) for args in options]
        if path:
            tmp=path.with_suffix('.partial')
            tmp.write_text(''.join(results))
            tmp.replace(path)


if __name__=='__main__':
    if len(sys.argv)==1:
        execute([(m,d,p,b,9) for m,p,b in [(16,2,3),(17,5,2)] for d in range(14,m)],
                base/'eighteen-five-high.txt')
    else:
        vals=list(map(int,sys.argv[1:]))
        assert len(vals)==5
        execute([tuple(vals)])
