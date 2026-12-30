import numpy as np, pickle
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(3)
T=build(found[0])
inv_l=np.zeros((n,n),dtype=np.int32)
for x in range(n): inv_l[x,T[x]]=np.arange(n)
Tm=lambda u: inv_l[u][T[:,u]]   # T_u(x)=u\(xu)
ok=0;okA=0
for _ in range(200):
    u,v=map(int,rng.integers(0,n,2)); w=T[T[u,v],u]
    ok+=(Tm(w)==Tm(u)[Tm(v)[Tm(u)]]).all()
print("global T_{uvu}=T_uT_vT_u rate",ok/200)
