import numpy as np, sys, itertools
exec(open('testH.py').read().split('def run(')[0])
from collections import Counter
def run(M,name):
    n=len(M); rng=np.random.default_rng(3)
    cands=set(frozenset(subloop(M,[x])) for x in range(n))
    for _ in range(3000):
        x,y=map(int,rng.integers(0,n,2)); cands.add(frozenset(subloop(M,[x,y])))
    for A in cands:
        L=sorted(A); m=len(L)
        if m<2 or m==n: continue
        if not all(M[a,b]==M[b,a] for a in L for b in L) or not is_group(M,A) or not normal(M,A): continue
        idx={a:i for i,a in enumerate(L)}; I=np.arange(m)
        rho={u:np.array([idx[ldiv(M,u,M[a,u])] for a in L]) for u in range(n)}
        def lm(x,y): return np.array([idx[ldiv(M,M[x,y],M[x,M[y,a]])] for a in L])   # L(x,y): a -> (xy)\(x(ya))
        C=lambda *fs: __import__('functools').reduce(lambda f,g: f[g], fs)   # C(f,g)= f o g
        cnt=Counter()
        for _ in range(400):
            u,v=map(int,rng.integers(0,n,2)); l=lm(u,v); l3=C(l,l,l); uv=int(M[u,v])
            cnt['rho_uv = rho_v rho_u l^3']+= (rho[uv]==C(rho[v],rho[u],l3)).all()
            cnt['rho_uv = rho_v rho_u']+= (rho[uv]==C(rho[v],rho[u])).all()
            cnt['rho_uv = rho_v rho_u l^-1']+= (rho[uv]==C(rho[v],rho[u],np.argsort(l))).all()
            cnt['rho_uv = rho_v rho_u l']+= (rho[uv]==C(rho[v],rho[u],l)).all()
            cnt['rho_uv = rho_u rho_v l^k some k']+= any((rho[uv]==C(rho[u],rho[v],*( [l]*k if k else [I]))).all() for k in range(6))
            cnt['l(v,u)=l^-1']+=(lm(v,u)==np.argsort(l)).all()
            cnt['l(uv,u)=l(v,u)']+=(lm(uv,u)==lm(v,u)).all()
            cnt['[l,rho_u]=1']+=(C(l,rho[u])==C(rho[u],l)).all()
        print(name,"|A|",m,{k:v/400 for k,v in cnt.items()})
for gens,name in [([(1,0,2,3),(1,2,3,0)],"S4"),([(1,2,3,4,0),(4,3,2,1,0)],"D5")]:
    G=perm_group(gens); T,inv,e=group_table(G); run(chein(T,inv),f"M({name},2)")
