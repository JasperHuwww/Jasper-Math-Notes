import numpy as np, sys
exec(open('wordA.py').read().split("u,v=[rng")[0])
c={}
def t(k,b): c[k]=c.get(k,0)+int(b)
T=30
for _ in range(T):
    u,v,w,x,y=[rng.integers(0,p,(D,7)) for _ in range(5)]
    l=lmat(u,v); l2=lmat(x,y); Rw=rho(w)
    t("[l(u,v),rho_w]=1 (w indep)",(mm(l,Rw)==mm(Rw,l)).all())
    t("[l(u,v),l(x,y)]=1",(mm(l,l2)==mm(l2,l)).all())
    t("[rho_u,rho_v] commutes with rho_w",(lambda K:(mm(K,Rw)==mm(Rw,K)).all())(mm(minv(rho(u)),minv(rho(v)),rho(u),rho(v))))
    Kc=mm(minv(rho(u)),minv(rho(v)),rho(u),rho(v)); P=np.eye(m,dtype=np.int64); hit=False
    for k in range(p):
        if (Kc==P).all(): hit=True
        P=mm(P,l)
    t("[rho_u,rho_v]==l^k some k",hit)
for k,v in c.items(): print(f"{k}: {v}/{T}")
