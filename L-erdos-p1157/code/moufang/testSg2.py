import numpy as np, sys
sys.argv=['x']
from loops import *
rng=np.random.default_rng(3)
def chk(T,label):
    T=np.array(T); n=len(T)
    inv_l=np.zeros((n,n),dtype=np.int64)
    for x in range(n): inv_l[x,T[x]]=np.arange(n)
    Tm=lambda u: inv_l[u][T[:,u]]
    ok=0;N=300
    for _ in range(N):
        u,v=map(int,rng.integers(0,n,2)); w=T[T[u,v],u]
        ok+=(Tm(w)==Tm(u)[Tm(v)[Tm(u)]]).all()
    print(label,n,"rate",ok/N)
for name,G in [("S3",perm_group([[1,0,2],[1,2,0]])),("S4",perm_group([[1,0,2,3],[1,2,3,0]])),("S5",perm_group([[1,0,2,3,4],[1,2,3,4,0]]))]:
    Tg,inv,_=group_table(G); chk(chein(Tg,inv),"M("+name+",2)")
chk(cml81(),"CML81")
