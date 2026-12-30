# Direct (7,4) search on the QUOTIENT loop K=F_q^*/F_p^* of a twisted field, S_T = {cells with t=x^a y^b in T}
import numpy as np, sys, itertools
sys.path.insert(0,'.')
from tf import build
p,k,i,j=map(int,sys.argv[1:5]); rules=sys.argv[5:]   # rules "m:a,b"  cond a*lt' + b*lom ≡ 0 mod m, lt'=log t/(p-1)
q,exp,log,add,sub=build(p,k); Q1=q-1; N=Q1//(p-1)
dig=np.array([[(x//p**t)%p for t in range(k)] for x in range(q)]); pw=p**np.arange(k)
c=int(exp[1]); l=np.arange(N)
LX,LY=np.meshgrid(l,l,indexing='ij')
lt=((p**i-1)*LX+(p**j-1)*LY)%Q1
ct=exp[(1+lt)%Q1]
om=((dig[np.ones_like(ct)]-dig[ct])%p)@pw; assert (om>0).all()
lom=log[om]
Z=(LX+LY+lom)%N
assert all(len(set(Z[r]))==N for r in range(N)) and all(len(set(Z[:,r]))==N for r in range(N))
ltq=lt//(p-1)   # lt divisible by p-1
assert (lt%(p-1)==0).all()
n=N
def run(S,label):
    rc=np.full((n,n),-1); rs=np.full((n,n),-1); cs=np.full((n,n),-1)
    R,C=np.nonzero(S); Zs=Z[R,C]; rc[R,C]=Zs; rs[R,Zs]=C; cs[C,Zs]=R
    def third(u,v):
        (cu,iu),(cv,iv)=divmod(u,n),divmod(v,n)
        if cu>cv: cu,iu,cv,iv=cv,iv,cu,iu
        if cu==cv: return None
        if (cu,cv)==(0,1): w=rc[iu,iv]; return None if w<0 else 2*n+w
        if (cu,cv)==(0,2): w=rs[iu,iv]; return None if w<0 else n+w
        w=cs[iu,iv]; return None if w<0 else w
    edges=[(int(r),n+int(cc),2*n+int(z)) for r,cc,z in zip(R,C,Zs)]
    inc={}
    for e in edges:
        for v in e: inc.setdefault(v,[]).append(e)
    # quotient autotopisms: does a cyclic group act transitively on rows? not assumed: use ALL edges as e1 if small, else rows-in-orbit-reps
    reps=edges
    for e1 in reps:
        for v in e1:
            for e2 in inc[v]:
                if e2==e1: continue
                V2=set(e1)|set(e2)
                for v2 in V2:
                    for e3 in inc[v2]:
                        if e3==e1 or e3==e2: continue
                        V3=V2|set(e3)
                        if len(V3)>7: continue
                        E={e1,e2,e3}
                        for u,w in itertools.combinations(V3,2):
                            x=third(u,w)
                            if x is None: continue
                            e4=tuple(sorted((u,w,x)))
                            if e4 in E: continue
                            if len(V3|{x})<=7:
                                print(label,"dens %.4f FOUND"%S.mean(),e1,e2,e3,e4,"|V|",len(V3|{x}),flush=True); return False
    print(label,"dens %.4f (7,4)-FREE"%S.mean(),flush=True); return True
print("q",q,"N",N,flush=True)
for r in rules:
    m,ab=r.split(':'); m=int(m); a,b=map(int,ab.split(','))
    run(((a*ltq+b*lom)%m==0),r)
