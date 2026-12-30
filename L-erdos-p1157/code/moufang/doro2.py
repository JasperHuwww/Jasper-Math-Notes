import numpy as np, itertools, sys
exec(open('doro.py').read().split("for r in (2,3):")[0])
def randG(k=4):
    g=I
    for _ in range(k):
        mh=hat(int(rng.integers(n)))
        g=mul(g,[mh,shift(mh),shift(shift(mh))][rng.integers(3)])
    return g
for r in (2,3):
    for zeros in itertools.combinations(range(d),d-r):
        msk=np.ones(n,bool)
        for c in zeros: msk&=(els[:,c]==0)
        A=np.flatnonzero(msk); sub=T[np.ix_(A,A)]
        if not set(sub.ravel().tolist())<=set(A.tolist()) or not (sub==sub.T).all(): continue
        if not all(set(T[x,A].tolist())==set(T[A,x].tolist()) for x in range(0,n,7)): continue
        nz=[c for c in range(d) if c not in zeros]; gens=[]
        for c in nz:
            v=np.zeros(d,dtype=np.int64); v[c]=1; h=hat(int(v@pw)); gens+=[h,shift(h),shift(shift(h))]
        conjs=[]
        for _ in range(10):
            g=randG(); gi=ginv(g); conjs.append(mul(mul(gi,gens[rng.integers(len(gens))]),g))
        allg=gens+conjs
        ok=sum(eqg(mul(x,y),mul(y,x)) for x in allg for y in allg); tot=len(allg)**2
        print(f"|A|={len(A)}: normal closure commuting pairs {ok}/{tot}",flush=True)
