import numpy as np, itertools, pickle
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(9)
stats=[]
for S in found[::6]:
    T=build(S)
    for r in (1,2,3):
        for zeros in itertools.combinations(range(d),d-r):
            m=np.ones(n,bool)
            for c in zeros: m&=(els[:,c]==0)
            L=np.flatnonzero(m); Aset=set(L.tolist()); sub=T[np.ix_(L,L)]
            if not set(sub.ravel().tolist())<=Aset or not (sub==sub.T).all(): continue
            if not all(set(T[x,L].tolist())==set(T[L,x].tolist()) for x in range(0,n,5)): continue
            C=np.array([u for u in range(n) if (T[u,L]==T[L,u]).all()])
            if len(C)==len(L): stats.append(("C=A",)); continue
            # (a) A central in C: (u,v,a)=1 for u,v in C ?
            idx=rng.integers(0,len(C),(3000,2)); u=C[idx[:,0]]; v=C[idx[:,1]]; a=L[rng.integers(0,len(L),3000)]
            central=(T[T[u,v],a]==T[u,T[v,a]]).all() and (T[T[u,a],v]==T[u,T[a,v]]).all()
            # (b) exists u in C\A with uA central in P/A: u commutes & associates with all x,y modulo A
            coset=np.zeros(n,dtype=np.int64)   # coset id: coordinates outside A's support
            keep=[c for c in range(d) if c in zeros]
            coset=(els[:,keep]@(p**np.arange(len(keep))))
            found_b=False
            for uu in C:
                if uu in Aset: continue
                xs=rng.integers(0,n,150); ys=rng.integers(0,n,150)
                if (coset[T[uu,xs]]==coset[T[xs,uu]]).all() and (coset[T[T[uu,xs],ys]]==coset[T[uu,T[xs,ys]]]).all() and (coset[T[T[xs,uu],ys]]==coset[T[xs,T[uu,ys]]]).all():
                    found_b=True; break
            stats.append(("C>A",central,found_b,len(L),len(C)))
from collections import Counter
print(Counter(stats))
