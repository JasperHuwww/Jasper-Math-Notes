import numpy as np, itertools, pickle
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(5)
bad=0; tot=0
for S in found[::7]:
    T=build(S)
    inv_l=np.zeros((n,n),dtype=np.int32)
    for x in range(n): inv_l[x,T[x]]=np.arange(n)
    inv_r=np.zeros((n,n),dtype=np.int32)
    for x in range(n): inv_r[x,T[:,x]]=np.arange(n)
    for r in (1,2):
        for zeros in itertools.combinations(range(d),d-r):
            m=np.ones(n,bool)
            for c in zeros: m&=(els[:,c]==0)
            L=np.flatnonzero(m); Aset=set(L.tolist()); sub=T[np.ix_(L,L)]
            if not set(sub.ravel().tolist())<=Aset or not (sub==sub.T).all(): continue
            if not all(set(T[x,L].tolist())==set(T[L,x].tolist()) for x in range(n)): continue
            C=[u for u in range(n) if all(T[u,a]==T[a,u] for a in L)]; Cs=set(C); Ca=np.array(C)
            ok=True
            for _ in range(300):   # invariance under T_x, L_{x,y}, R_{x,y}
                x,y=map(int,rng.integers(0,n,2))
                for img in (inv_r[x][T[x,Ca]], inv_l[T[x,y]][T[x][T[y][Ca]]], inv_r[T[x,y]][T[T[Ca,x],y]]):
                    if set(img.tolist())!=Cs: ok=False
            tot+=1; bad+= (not ok)
print("C normal checks:",tot,"failures",bad)
