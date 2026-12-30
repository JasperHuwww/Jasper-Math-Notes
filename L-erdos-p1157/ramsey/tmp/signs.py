from itertools import product
from eliminate import find,peel,Counter,valid,forest
E0='xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV'.split()
# left chars case conventions X x, R r, Y y, A=a, Q=T_k u
Extra='AiV Qku rlL'.split()
P0='dt et jv kV Yj iV ju? Ri?'.split()
v={k:1<<p for p,k in enumerate('xtojikl')}
for a,b,c in E0:
    if c not in v and a in v and b in v:v[c]=v[a]^v[b]
    if b not in v and a in v and c in v:v[b]=v[a]^v[c]
    if a not in v and b in v and c in v:v[a]=v[b]^v[c]
for e in E0+Extra:
    a,b,c=e
    if c not in v:v[c]=v[a]^v[b]
    if b not in v:v[b]=v[a]^v[c]
    if a not in v:v[a]=v[b]^v[c]
    assert v[a]^v[b]==v[c]
def possible(E,P):
    live={x for e in E+P for x in e}
    opens={x for p in P for x in p}
    supports={frozenset(x for x in live if bin(v[x]&i).count("1")%2) for i in range(1,128)}
    small=sorted((s for s in supports if s&opens and valid(E,s)),key=len)
    ret={}
    for T in small:
        crossing=[(x,y) if x in T else (y,x) for x,y in P if (x in T)!=(y in T)]
        if not crossing:continue
        pos=sorted({s-T for s in small if not T&s},key=len)
        used=Counter(y for x,y in crossing)
        for U in pos:
            if sum(used[x] for x in U)==1:
                if not forest([e for e in E if not (T|U).intersection(e)]): continue
                x,y=next((x,y) for x,y in crossing if y in U)
                ret.setdefault(x+y if x+y in P else y+x,[T,U,U])
        for i,U in enumerate(pos):
            for W in pos[:i]:
                if sum(used[x] for x in W&U)!=1:continue
                if not valid(E,U|W):continue
                if not forest([e for e in E if not (T|U|W).intersection(e)]): continue
                x,y=next((x,y) for x,y in crossing if y in U&W)
                ret.setdefault(x+y if x+y in P else y+x,[T,U,W])
    return {k:" ".join("".join(sorted(x)) for x in p) for k,p in ret.items()}

base='dt et jv kV Yj iV jU Ri'.split()
def calc(p,report=False):
    E=E0+Extra
    P=base+'Ak Qi jL'.split()+p.split()
    cols=[]
    while True:
        E,P=peel(E,P)
        E=list(map(''.join,E));P=list(map(''.join,P))
        poss=possible(E,P)
        if report:print(' '.join(P),poss)
        key=next((k for k in poss if k not in base and k not in ['rl','ku']),None)
        if key is None:
            return P,cols
        P.remove(key)
        cols.append((key,poss[key]))
if __name__=='__main__':
    print(v)
    for d1,d2,e1,e2 in product(['Rd','Yd'],['dU','dV'],['re','ye'],['eu','ev']):
        p=' '.join((d1,d2,e1,e2))
        print(p,calc(p))

