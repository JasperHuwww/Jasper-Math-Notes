"""Free realization of a pattern F of determining triples of sun-roles.
Roles: r(row,inner) c(col,inner) s(sym,inner) y(row,outer of cell cs) b(col,outer of cell rs) a(sym,outer of cell rc).
Sun cells: (r,c,a),(r,b,s),(y,c,s)."""
import itertools, sys
ROLES='rcsyba'; CLS={'r':'R','y':'R','c':'C','b':'C','s':'S','a':'S'}
SUNCELLS=[('r','c','a'),('r','b','s'),('y','c','s')]
def closure_det(T):
    K=set(T); ch=True
    while ch:
        ch=False
        for e in SUNCELLS:
            if len(K&set(e))>=2 and not set(e)<=K: K|=set(e); ch=True
    return len(K)==6
DET=[T for T in itertools.combinations(ROLES,3) if closure_det(T)]
class UF:
    def __init__(s): s.p={}
    def f(s,x):
        s.p.setdefault(x,x)
        while s.p[x]!=x: s.p[x]=s.p[s.p[x]]; x=s.p[x]
        return x
    def u(s,a,b):
        a,b=s.f(a),s.f(b)
        if a!=b: s.p[max(a,b)]=min(a,b); return True
        return False
def realize(F, groups=None):
    """groups: partition of F into lists; edges in one group share one witness sun."""
    if groups is None: groups=[[T] for T in F]
    uf=UF(); cls={}
    suns=[]
    for gi,g in enumerate(groups):
        pts={}
        for role in ROLES:
            pts[role]=('v',role) if any(role in T for T in g) else ('w',gi,role)
            cls[pts[role]]=CLS[role]
        suns.append(pts)
    # identify v-points across: v roles are global already
    cells=[]
    for pts in suns:
        for e in SUNCELLS: cells.append(tuple(pts[x] for x in e))
    # linearity closure
    ch=True
    while ch:
        ch=False
        C=[tuple(uf.f(x) for x in e) for e in cells]
        for e in C:
            if len(set(cls[x] for x in e))<3: return None  # two points of same class merged into one cell
        for i in range(len(C)):
            for j in range(i+1,len(C)):
                ei,ej=C[i],C[j]
                # same class positions: cells as (R,C,S) triples
                same=sum(1 for k in range(3) if ei[k]==ej[k])
                if same>=2 and ei!=ej:
                    for k in range(3):
                        if ei[k]!=ej[k]:
                            if cls[ei[k]]!=cls[ej[k]]: return None
                            uf.u(ei[k],ej[k]); ch=True
    C=sorted(set(tuple(uf.f(x) for x in e) for e in cells))
    sunsets=set(frozenset(uf.f(pts[x]) for x in ROLES) for pts in suns)
    return C, len(sunsets)
def has74(C):
    for S in itertools.combinations(C,4):
        if len(set().union(*map(set,S)))<=7: return S
    return None
if __name__=="__main__":
    print("determining triples:",len(DET))
    for name,F in [("K4 csba",[T for T in DET if set(T)<=set('csba')]),("all16",DET)]:
        res=realize(F)
        if res is None: print(name,"unrealizable (good)"); continue
        C,ns=res
        print(name,"edges",len(F),"cells",len(C),"points",len(set().union(*map(set,C))),"distinct suns",ns,"(7,4):",has74(C) is not None)
