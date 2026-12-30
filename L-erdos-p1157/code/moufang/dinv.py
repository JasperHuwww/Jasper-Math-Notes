import numpy as np, itertools, sys
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(2)
T=build(found[0])
li=np.zeros((n,n),dtype=np.int32)
for x in range(n): li[x,T[x]]=np.arange(n)
for r in (2,3):
    for zeros in itertools.combinations(range(d),d-r):
        msk=np.ones(n,bool)
        for c in zeros: msk&=(els[:,c]==0)
        A=np.flatnonzero(msk); sub=T[np.ix_(A,A)]
        if not set(sub.ravel().tolist())<=set(A.tolist()) or not (sub==sub.T).all(): continue
        if not all(set(T[x,A].tolist())==set(T[A,x].tolist()) for x in range(0,n,7)): continue
        pos=np.full(n,-1); pos[A]=np.arange(len(A))
        rho=lambda u: pos[li[u][T[A,u]]]                 # index map i -> idx of u\(a_i u)
        lm=lambda x,y: pos[li[T[x,y]][T[x][T[y][A]]]]     # L(x,y) on A
        comp=lambda f,g: f[g]                              # f o g
        inv=lambda f: np.argsort(f)
        indep=0; tot=0; inQ=0
        for _ in range(20):
            m=int(rng.integers(n)); Ds=set()
            for y in rng.integers(0,n,15):
                y=int(y); D=comp(inv(rho(T[m,y])),comp(lm(m,y),rho(y))); Ds.add(D.tobytes())
            indep+= (len(Ds)==1); tot+=1
        print(f"|A|={len(A)}: D^L_m(y) independent of y for {indep}/{tot} random m",flush=True)
