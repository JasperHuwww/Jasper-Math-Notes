import numpy as np, sys
sys.argv=['x']
from loops import *
rng=np.random.default_rng(5)
def chk(T,label,N=400):
    T=np.array(T); n=len(T)
    li=np.zeros((n,n),dtype=np.int64); ri=np.zeros((n,n),dtype=np.int64)
    for x in range(n): li[x,T[x]]=np.arange(n); ri[x,T[:,x]]=np.arange(n)   # li[x][y]=x\y ; ri[x][y]=y/x
    Y=np.arange(n)
    Tm=lambda u: li[u][T[Y,u]]
    Lm=lambda x,y: li[T[x,y]][T[x][T[y][Y]]]        # L(x,y): z -> (xy)\(x(yz))
    Rm=lambda x,y: ri[T[x,y]][T[T[Y,x],y]]          # R(x,y): z -> ((zx)y)/(xy)
    ok=ok2=ok3=0
    for _ in range(N):
        u,v=map(int,rng.integers(0,n,2)); w=T[T[u,v],u]
        lhs=Tm(u)[Tm(v)[Tm(u)]]
        rhs=Tm(w)[Rm(v,u)[Lm(v,u)]]
        ok+=(lhs==rhs).all()
        ok2+=(Lm(v,u)[Lm(u,v)]==Y).all()
        ok3+=(Rm(v,u)[Lm(v,u)]==Lm(v,u)[Rm(v,u)]).all()
    print(f"{label} n={n}: T_uT_vT_u = T_uvu R(v,u) L(v,u): {ok/N:.3f} ; L(v,u)L(u,v)=id: {ok2/N:.3f} ; [R,L]=1: {ok3/N:.3f}")
for name,gens in [("S3",[[1,0,2],[1,2,0]]),("S4",[[1,0,2,3],[1,2,3,0]]),("A4",[(1,2,0,3),(0,2,3,1)]),("S5",[[1,0,2,3,4],[1,2,3,4,0]])]:
    Tg,inv,_=group_table(perm_group(gens)); chk(chein(Tg,inv),"M("+name+",2)")
chk(cml81(),"CML81")
import pickle
exec(open('testF.py').read().split('def test(')[0].replace("import numpy as np, itertools, pickle, sys",""))
chk(build(found[0]),"5^5 loop",200)
