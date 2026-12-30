# Direct (7,4) search in S = {cells (x,y) of twisted-field loop table on F_q^* : log((x*y)/(xy)) satisfies rule}
import numpy as np, sys, itertools
sys.path.insert(0,'.')
from tf import build
p,k,i,j,m=map(int,sys.argv[1:6]); rule=sys.argv[6]  # rule "a,b": cond on t=x^{p^i-1}y^{p^j-1}:  a*log(t)+b*log(1-c t) = 0 mod m
a_,b_=map(int,rule.split(','))
q,exp,log,add,sub=build(p,k); Q1=q-1
dig=np.array([[(x//p**t)%p for t in range(k)] for x in range(q)]); pw=p**np.arange(k)
c=int(exp[1])
lx=np.arange(Q1)
LX,LY=np.meshgrid(lx,lx,indexing='ij')
lt=((p**i-1)*LX+(p**j-1)*LY)%Q1
ct=exp[(1+lt)%Q1]
om=((dig[np.ones_like(ct)]-dig[ct])%p)@pw          # 1 - c t
assert (om>0).all()
lom=log[om]
Z=(LX+LY+lom)%Q1               # log(x*y)
# Latin check
assert all(len(set(Z[r]))==Q1 for r in range(0,Q1,max(1,Q1//7)))
S=((a_*lt+b_*lom)%m==0)
print("q",q,"n",Q1,"density",S.mean(),flush=True)
# vertices: rows 0..Q1-1, cols Q1..2Q1-1, syms 2Q1..3Q1-1
n=Q1
cellc={}  # lookups
rc=np.full((n,n),-1); rc[S]=Z[S]         # row,col -> sym
rs=np.full((n,n),-1); cs=np.full((n,n),-1)
R,C=np.nonzero(S); Zs=Z[R,C]
rs[R,Zs]=C; cs[C,Zs]=R
def third(u,v):
    # u,v vertices in different classes; return third vertex or None
    (cu,iu),(cv,iv)=divmod(u,n),divmod(v,n)
    if cu>cv: cu,iu,cv,iv=cv,iv,cu,iu
    if cu==cv: return None
    if (cu,cv)==(0,1): w=rc[iu,iv]; return None if w<0 else 2*n+w
    if (cu,cv)==(0,2): w=rs[iu,iv]; return None if w<0 else n+w
    w=cs[iu,iv]; return None if w<0 else w
# incidence: triples through vertex
edges=[(int(r),n+int(cc),2*n+int(z)) for r,cc,z in zip(R,C,Zs)]
inc={}
for e in edges:
    for v in e: inc.setdefault(v,[]).append(e)
# orbit representatives: autotopism group contains (lambda,mu) scalings acting transitively-ish on rows; take e1 with row 0
reps=[e for e in edges if e[0]==0]
print("reps",len(reps),"deg",len(inc[0]),flush=True)
found=0
def check(V,E):
    # look for e4 not in E with |e4 ∪ V| <= 7
    global found
    Vl=list(V); need=7-len(V)
    for u,v in itertools.combinations(Vl,2):
        w=third(u,v)
        if w is None: continue
        e4=tuple(sorted((u,v,w)))
        if e4 in E: continue
        if len(V|{w})<=7:
            return e4
    return None
for e1 in reps:
    for v in e1:
        for e2 in inc[v]:
            if e2==e1: continue
            V2=set(e1)|set(e2)
            for v2 in V2:
                for e3 in inc[v2]:
                    if e3 in (e1,e2): continue
                    V3=V2|set(e3)
                    if len(V3)>7: continue
                    E={tuple(sorted(e1)),tuple(sorted(e2)),tuple(sorted(e3))}
                    r=check(V3,E)
                    if r:
                        print("FOUND (7,4):",e1,e2,e3,r,"|V|",len(V3|set(r))); found+=1
                        if found>=3: sys.exit(0)
print("no (7,4) through row-0 edges; found",found)
