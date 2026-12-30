import numpy as np, sys
sys.argv=['x']
from loops import *
rng=np.random.default_rng(7)
def chk(T,label,N=300):
    T=np.array(T); n=len(T)
    li=np.zeros((n,n),dtype=np.int64); ri=np.zeros((n,n),dtype=np.int64)
    for x in range(n): li[x,T[x]]=np.arange(n); ri[x,T[:,x]]=np.arange(n)
    Y=np.arange(n)
    Tm=lambda u: li[u][T[Y,u]]
    Lm=lambda x,y: li[T[x,y]][T[x][T[y][Y]]]
    c={}
    for _ in range(N):
        u,v=map(int,rng.integers(0,n,2)); l=Lm(u,v); l3=l[l[l]]
        uv=T[u,v]
        c['L(uv,u)=L(v,u)']=c.get('L(uv,u)=L(v,u)',0)+(Lm(uv,u)==Lm(v,u)).all()
        c['T_uv=T_vT_uL^3']=c.get('T_uv=T_vT_uL^3',0)+(Tm(uv)==Tm(v)[Tm(u)[l3]]).all()
        c['T_uv=L^3T_vT_u']=c.get('T_uv=L^3T_vT_u',0)+(Tm(uv)==l3[Tm(v)[Tm(u)]]).all()
        c['[L,T_u]=1']=c.get('[L,T_u]=1',0)+(l[Tm(u)]==Tm(u)[l]).all()
    print(label,n,{k:round(v/N,3) for k,v in c.items()})
for name,gens in [("S3",[[1,0,2],[1,2,0]]),("A4",[(1,2,0,3),(0,2,3,1)]),("S5",[[1,0,2,3,4],[1,2,3,4,0]])]:
    Tg,inv,_=group_table(perm_group(gens)); chk(chein(Tg,inv),"M("+name+",2)")
chk(cml81(),"CML81")
