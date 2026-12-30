# find Phi = T_{uvu}^{-1} T_u T_v T_u as a short word in standard inner maps (class-4 octonion loop)
import numpy as np, sys, itertools
exec(open('oct5.py').read().split('N=3000')[0])
def rdiv(Zt,X):  # solve Y*X=Zt
    Y=(Zt-X)%p
    for _ in range(2*K): Y=(Y+Zt-mul(Y,X))%p
    return Y
N=24
u=rng.integers(0,p,(1,D,7)); v=rng.integers(0,p,(1,D,7))
U=np.repeat(u,N,0); V=np.repeat(v,N,0)
y0=rng.integers(0,p,(N,D,7))
L=lambda x: (lambda y: mul(x,y)); Li=lambda x:(lambda y: ldiv(x,y)); R=lambda x:(lambda y: mul(y,x)); Ri=lambda x:(lambda y: rdiv(y,x))
def comp(*fs):
    def g(y):
        for f in reversed(fs): y=f(y)
        return y
    return g
T=lambda x: comp(Li(x),R(x)); Ti=lambda x: comp(Ri(x),L(x))
uvu=mul(mul(U,V),U); uv=mul(U,V); vu=mul(V,U)
Phi=comp(Ti(uvu),T(U),T(V),T(U))
target=Phi(y0)
gens={
 'Tu':T(U),'Tu-':Ti(U),'Tv':T(V),'Tv-':Ti(V),
 'Luv':comp(Li(uv),L(U),L(V)),'Luv-':comp(Li(V),Li(U),L(uv)),
 'Lvu':comp(Li(vu),L(V),L(U)),'Lvu-':comp(Li(U),Li(V),L(vu)),
 'Ruv':comp(Ri(uv),R(V),R(U)),'Ruv-':comp(Ri(U),Ri(V),R(uv)),
 'Rvu':comp(Ri(vu),R(U),R(V)),'Rvu-':comp(Ri(V),Ri(U),R(vu)),
}
names=list(gens)
# precompute images under words iteratively (BFS on sample points)
level={(): y0}
found=[]
for depth in range(1,4):
    new={}
    for w,img in level.items():
        if len(w)!=depth-1: continue
        for g in names:
            if w and ((w[-1]==g+'-') or (g==w[-1]+'-')): continue
            im=gens[g](img); new[w+(g,)]=im
            if (im==target).all(): found.append(w+(g,))
    level.update(new)
    print("depth",depth,"found",found[:10],flush=True)
    if found: break
print("Phi==id on sample:",(target==y0).all())
