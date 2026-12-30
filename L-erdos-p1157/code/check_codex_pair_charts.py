"""Find candidate schedules for the two paths with extra label pair filters."""
from functools import lru_cache
import subprocess
from collections import Counter
import sys
exe = sys.argv[1]
body = "xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV"
marks = "xo dt et jv kV"
bias = "oe je jl jo jk il io ik kd ld".split()
first = "ot Yj iV ku rl eu Rd dU ye ak ci jQ".split()
third = {"iV":"aiV","ku":"cku","rl":"rlQ"}
opts = ["re ev","Je ev","Jl lv","oQ","kQ","cl","co","yk kz","Kd dV","Yd dZ"]
extra = sorted({q for opt in opts for q in opt.split() if q not in ("Je","Jl","Kd")})
allnames=bias+first+extra
bits={v:1<<i for i,v in enumerate(allnames)}
def encode(S):
    x=0
    for v in S:
        x |= bits[v]
    return x
def names(mask):
    return [v for v in allnames if bits[v]&mask]

@lru_cache(None)
def tables(state):
    cells=body+" "+" ".join(third[v] for v in state)
    out=subprocess.check_output([exe,cells,marks," ".join(bias)," ".join(first+extra)],text=True)
    byname={v:[] for v in allnames}
    for l in out.splitlines()[1:]:
        v,m,*cert=l.split()
        byname[v].append((int(m),cert))
    return byname

@lru_cache(None)
def order(mask):
    if not mask or mask==bits["jo"]:
        return names(mask)
    for v in list(reversed(first+extra))+bias:
        if not (bits[v]&mask):
            continue
        prev=mask-bits[v]
        state=tuple(p for p in third if prev&bits[p])
        for allow,cert in tables(state)[v]:
            if (prev&~allow)==0:
                before=order(prev)
                if before is not None:
                    return before+[(v,*cert)]
                break
    return None

if __name__=="__main__":
    initial=encode(first)
    print("base",order(initial),flush=True)
    good={}
    for mask in range(1<<len(bias)):
        route=order(mask|initial)
        if route is not None:
            good[mask]=route
    best=max((len(names(t)) for t in good),default=-1)
    print("bias alone",best, len(good),flush=True)
    for t in good:
        if len(names(t))==best:
            print("omitted",[v for v in bias if v not in names(t)],flush=True)
    print("tables",tables.cache_info(),order.cache_info())
    if not good:
        sys.exit()
    bests={}
    @lru_cache(None)
    def back(m):
        global best
        if order(m|initial) is None:
            return
        score_set={i for i,t in enumerate(bias) if bits[t]&m or encode(v for v in opts[i].split() if v in bits)&m}
        score=len(score_set)
        if score>best:
            best=score
            bests.clear()
        if score==best:
            bests[m]=score_set
        for i in range(len(bias)):
            if i in score_set:
                continue
            for v in opts[i].split():
                if v in bits:
                    back(m|bits[v])
    for m in good:
        back(m)
    print("joint",best,len(bests))
    for m,S in list(bests.items())[:8]:
        print("omitted", [v for i,v in enumerate(bias) if i not in S],names(m))
    if bests:
        print(order(next(iter(bests))|initial))
