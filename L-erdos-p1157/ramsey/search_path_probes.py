"""Explore schedules only. A successful certificate must be checked separately."""
from functools import lru_cache
import subprocess
import itertools
from pathlib import Path
import sys
exe = str(Path(__file__).parent.resolve() / "tmp" / "path_probes")
body = "xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV KkV"
mandatory = "eu Yj rl iV ku ye Rd dU ak ci jQ".split()
cells = {"rl":"rlQ","iV":"aiV","ku":"cku","ci":"ciP","jQ":"IjQ"}
bias = "oe je jl jo jk il io ik kd ld".split()
options = ["oe re ev","je Je ev","jl Jl lv","jo oQ Io lv","jk kQ Ik","il cl lP",
           "io co oP yk","ik yk kz","kd Kd dV","ld Yd dZ"]
modes = {0:"jo oe",1:"io jo",2:"jo",3:"jo oe io",4:"io",5:"oe",6:"io oe"}
q = bias + list(dict.fromkeys(mandatory+[k for opts in options for k in opts.split() if k not in bias]))
bit = {w:1<<i for i,w in enumerate(q)}
def enc(words):
    return sum(bit[w] for w in set(words))
def names(m):
    return [w for w in q if m&bit[w]]
@lru_cache(None)
def tables(state,base):
    out=subprocess.check_output([exe,body+" "+" ".join(cells[w] for w in state),base,
                                 " ".join(bias)," ".join(q[len(bias):])],text=True)
    byname={w:[] for w in q}
    for l in out.splitlines():
        p,m,*cert=l.split()
        byname[q[int(p)]].append((int(m),cert))
    return byname
def search(mode):
    base="dt et jv "+modes[mode]
    start=enc(modes[mode].split())
    @lru_cache(None)
    def back(m):
        if not m:return ()
        state=tuple(w for w in cells if m&bit[w] and (w not in ("ci","jQ") or
                    (w=="ci" and m&enc(["lP","oP"])) or (w=="jQ" and m&enc(["Io","Ik"]))))
        for w in reversed(names(m)):
            if w in state and ((w=="ku" and m&bit["ci"]) or (w=="rl" and m&bit["jQ"]) or
                         (w=="ci" and m&enc(["lP","oP"])) or (w=="jQ" and m&enc(["Io","Ik"]))):continue
            prev=m-bit[w]
            curr=tuple(u for u in state if u!=w)
            for allow,cert in tables(curr,base)[w]:
                if prev&~allow:continue
                route=back(prev)
                if route is not None:return route+(" ".join([w]+cert),)
                break
        return None
    std="oe je jl jo kQ il io ik Kd dZ".split()
    variants=[[w for w in v.split() if w not in ('Ik','Jl','Je')] for v in options]
    for j,w in enumerate(bias):
        if bit[w]&start:variants[j]=[w]
        elif std[j] in variants[j]:variants[j].remove(std[j]);variants[j].insert(0,std[j])
    routes=sorted(itertools.product(*variants),key=lambda r:sum(a!=b for a,b in zip(r,std)))
    for r in routes:
        if len(set(r))<len(r):continue
        plan=enc(mandatory+list(r))&~start
        result=back(plan)
        if result is not None:
            print(mode,base,' '.join(r),'\n'+'\n'.join(result),flush=True)
            return
    print('none',mode,len(routes),tables.cache_info(),back.cache_info(),flush=True)
if __name__=="__main__":
    for m in sys.argv[1:]:
        search(int(m))
