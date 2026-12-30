import numpy as np, itertools, sys
exec(open('doro.py').read().split("for r in (2,3):")[0])
def randG(k=4):
    g=I
    for _ in range(k):
        mh=hat(int(rng.integers(n)))
        g=mul(g,[mh,shift(mh),shift(shift(mh))][rng.integers(3)])
    return g
pts2=rng.integers(0,n,60)
def run(gens_full,cands):
    elems={}; I_img=np.tile(pts2,(3,1)).astype(np.int32)
    elems[I_img.tobytes()]=I_img; rank=0
    for g in cands:
        gk=np.array([g[i][pts2] for i in range(3)])
        if gk.tobytes() in elems: continue
        cur=list(elems.values()); new=[]
        for e in cur:
            w=e
            for _ in range(p-1):
                w=np.array([g[i][w[i]] for i in range(3)]); new.append(w)
        for w in new: elems[w.tobytes()]=w
        rank+=1
        if len(elems)>2_000_000: return rank,">cap"
    return rank,len(elems)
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
        cands=list(gens)
        for _ in range(60):
            g=randG(5); gi=ginv(g); cands.append(mul(mul(gi,gens[rng.integers(len(gens))]),g))
        rk,sz=run(gens,cands)
        print(f"|A|={len(A)} (rank {len(nz)}): rank of normal closure N = {rk}, |N|={sz}",flush=True)
