import numpy as np, itertools, sys
exec(open('doro.py').read().split("for r in (2,3):")[0])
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
        Qp=[m for m in range(n) if all(eqg(mul(hat(m),g),mul(g,hat(m))) for g in gens)]
        C=[u for u in range(n) if (T[u,A]==T[A,u]).all()]
        print(f"|A|={len(A)} |Q'|={len(Qp)} |C|={len(C)} A<=Q':{set(A.tolist())<=set(Qp)}  index |Q|/|Q'|={n//len(Qp)}",flush=True)
