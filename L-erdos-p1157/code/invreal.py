"""Free realization of sun-encoding patterns, assuming an invariant I: C x S -> W
with I(c,.) and I(.,s) injective and I(sigma_x(p)) = I(p) for every row x (sigma_x(c1,s2)=(c2,s1) for cells (x,c1,s1),(x,c2,s2))."""
import itertools, sys
ROLES='rcsybaw'; CLS={'r':'R','y':'R','c':'C','b':'C','s':'S','a':'S','w':'W'}
SUNCELLS=[('r','c','a'),('r','b','s'),('y','c','s')]
SUNINV=[('c','s','w')]
def closure_roles(T):
    K=set(T); ch=True
    while ch:
        ch=False
        for e in SUNCELLS:
            if len(K&set(e))>=2 and not set(e)<=K: K|=set(e); ch=True
        for (c,s,w) in [('c','s','w'),('b','a','w')]:
            e={c,s,w}
            if len(K&e)>=2 and not e<=K: K|=e; ch=True
    return K==set(ROLES)
DET=[T for T in itertools.combinations(ROLES,3) if closure_roles(T)]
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
def realize(F, maxiter=200):
    uf=UF(); cls={}; cells=[]; inv=[]; suns=[]
    for gi,T in enumerate(F):
        pts={}
        for role in ROLES:
            pts[role]=('v',role) if role in T else ('w',gi,role)
            cls[pts[role]]=CLS[role]
        suns.append(pts)
        for e in SUNCELLS: cells.append(tuple(pts[x] for x in e))
        for e in SUNINV: inv.append(tuple(pts[x] for x in e))
    for it in range(maxiter):
        ch=False
        C=list(set(tuple(uf.f(x) for x in e) for e in cells))
        I=list(set(tuple(uf.f(x) for x in e) for e in inv))
        for e in C:
            if len(set(cls[x] for x in e))<3: return None
        # linearity
        for i in range(len(C)):
            for j in range(i+1,len(C)):
                ei,ej=C[i],C[j]
                if ei!=ej and sum(ei[k]==ej[k] for k in range(3))>=2:
                    for k in range(3):
                        if ei[k]!=ej[k]: uf.u(ei[k],ej[k]); ch=True
        # function + injectivity of I
        for i in range(len(I)):
            for j in range(i+1,len(I)):
                ei,ej=I[i],I[j]
                if ei!=ej and sum(ei[k]==ej[k] for k in range(3))>=2:
                    for k in range(3):
                        if ei[k]!=ej[k]: uf.u(ei[k],ej[k]); ch=True
        if ch: continue
        # reflection invariance
        rows={}
        for (r,c,s) in C: rows.setdefault(r,[]).append((c,s))
        Imap={(c,s):w for (c,s,w) in I}
        new=[]
        for r,L in rows.items():
            for (c1,s1),(c2,s2) in itertools.permutations(L,2):
                if (c1,s2) in Imap and (c2,s1) not in Imap: new.append((c2,s1,Imap[(c1,s2)]))
                if (c1,s2) in Imap and (c2,s1) in Imap and Imap[(c1,s2)]!=Imap[(c2,s1)]:
                    uf.u(Imap[(c1,s2)],Imap[(c2,s1)]); ch=True
        if new: inv+=new; ch=True
        if not ch: break
    C=sorted(set(tuple(uf.f(x) for x in e) for e in cells))
    ns=len(set(frozenset(uf.f(pts[x]) for x in ROLES) for pts in suns))
    return C, ns
def has74(C):
    for S in itertools.combinations(C,4):
        if len(set().union(*map(set,S)))<=7: return S
    return None
if __name__=="__main__":
    print(len(DET),"determining triples:",DET)
    allsets=[Q for Q in itertools.combinations(ROLES,4) if all(T in DET for T in itertools.combinations(Q,3))]
    print("all-determining 4-sets:",allsets)
    tests=[(''.join(Q),[T for T in DET if set(T)<=set(Q)]) for Q in allsets]+[("full",DET)]
    for name,F in tests:
        res=realize(F)
        if res is None: print(name,"unrealizable"); continue
        C,ns=res; S=has74(C)
        print(name,"edges",len(F),"cells",len(C),"pts",len(set().union(*map(set,C))),"suns",ns,"(7,4):",S)
