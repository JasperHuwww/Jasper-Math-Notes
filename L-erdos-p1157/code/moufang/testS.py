import numpy as np, itertools, pickle
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(7)
res={}
for S in found[::8]:
    T=build(S)
    inv_l=np.zeros((n,n),dtype=np.int32)
    for x in range(n): inv_l[x,T[x]]=np.arange(n)
    for r in (1,2,3):
        for zeros in itertools.combinations(range(d),d-r):
            m=np.ones(n,bool)
            for c in zeros: m&=(els[:,c]==0)
            L=np.flatnonzero(m); Aset=set(L.tolist()); sub=T[np.ix_(L,L)]
            if not set(sub.ravel().tolist())<=Aset or not (sub==sub.T).all(): continue
            if not all(set(T[x,L].tolist())==set(T[L,x].tolist()) for x in range(0,n,5)): continue
            pos=np.full(n,-1); pos[L]=np.arange(len(L))
            rho=pos[inv_l[np.arange(n)[:,None],T[L][:,np.arange(n)].T]]
            ok1=ok2=okh=0; N=2000
            for _ in range(N):
                u,v=map(int,rng.integers(0,n,2))
                w=T[T[u,v],u]   # (uv)u = u(vu) in Moufang
                a=rho[u][rho[v][rho[u]]]   # rho(u) after rho(v) after rho(u): apply rho(u) first, then rho(v), then rho(u)
                ok1+= (rho[w]==a).all()
                okh+= (rho[T[u,v]]==rho[v][rho[u]]).all() or (rho[T[u,v]]==rho[u][rho[v]]).all()
            key=f"dim{r}"
            res.setdefault(key,[]).append((ok1/N,okh/N))
for k,v in res.items(): print(k,"semi-hom rate min",min(x[0] for x in v),"hom rate min",min(x[1] for x in v),"cases",len(v))
