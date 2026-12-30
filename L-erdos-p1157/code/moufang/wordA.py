import numpy as np, sys, itertools
exec(open('hxh.py').read().split('ok=0; tot=0')[0])
def rdiv(Zt,X):
    Y=(Zt-X)%p
    for _ in range(2*K): Y=(Y+Zt-mul(Y,X))%p
    return Y
def lmat(x,w):
    X=np.repeat(x[None],m,0); W=np.repeat(w[None],m,0)
    return coords(ldiv(mul(X,W),mul(X,mul(W,B)))).T
def rmat(x,w):
    X=np.repeat(x[None],m,0); W=np.repeat(w[None],m,0)
    return coords(rdiv(mul(mul(B,X),W),mul(X,W))).T
u,v=[rng.integers(0,p,(D,7)) for _ in range(2)]
I=np.eye(m,dtype=np.int64)
gens={'Ru':rho(u),'Rv':rho(v),'l':lmat(u,v)}
for k in list(gens): gens[k+'-']=minv(gens[k])
print("global-ish checks on A: r(v,u)==l:",(rmat(v,u)==gens['l']).all(), " l(v,u)==l^-1:",(lmat(v,u)==gens['l-']).all())
targets={'rho(uv)':rho(M1(u,v)),'rho(vu)':rho(M1(v,u))}
for tn,tg in targets.items():
    found=[]
    for L in range(1,6):
        for w in itertools.product(gens,repeat=L):
            if any(w[i]==w[i+1]+'-' or w[i+1]==w[i]+'-' for i in range(L-1)): continue
            if (mm(*[gens[x] for x in w])==tg).all(): found.append(w)
        if found: break
    print(tn,"=",found[:6])
