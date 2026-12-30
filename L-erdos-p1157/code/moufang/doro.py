# Doro group G = < (P_m, L_m, R_m) > <= Sym(Q)^3, rho = cyclic shift. Test V = <A^S> abelian & normal.
import numpy as np, itertools, pickle, sys
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(1)
S=found[int(sys.argv[1]) if len(sys.argv)>1 else 0]
T=build(S); n=len(T)
li=np.zeros((n,n),dtype=np.int32)
for x in range(n): li[x,T[x]]=np.arange(n)
e=0
inv=li[:,e]                         # x^-1 : x\1
def hat(m):
    mi=inv[m]
    P=T[T[mi][np.arange(n)],mi]     # x -> (m^-1 x) m^-1
    L=T[m]; R=T[:,m]
    return (P.astype(np.int32),L.astype(np.int32),R.astype(np.int32))
def shift(g): return (g[1],g[2],g[0])            # g -> g^rho
def mul(g,h): return tuple(h[i][g[i]] for i in range(3))   # first g then h
def ginv(g): return tuple(np.argsort(c).astype(np.int32) for c in g)
I=tuple(np.arange(n,dtype=np.int32) for _ in range(3))
eqg=lambda g,h: all((g[i]==h[i]).all() for i in range(3))
pts=rng.integers(0,n,40)
key=lambda g: b''.join(c[pts].tobytes() for c in g)
# sanity: m m^rho m^rho2 = 1
m=int(rng.integers(n)); mh=hat(m); print("triality m m^r m^r2=1:",eqg(mul(mul(mh,shift(mh)),shift(shift(mh))),I))
for r in (2,3):
    for zeros in itertools.combinations(range(d),d-r):
        msk=np.ones(n,bool)
        for c in zeros: msk&=(els[:,c]==0)
        A=np.flatnonzero(msk); sub=T[np.ix_(A,A)]
        if not set(sub.ravel().tolist())<=set(A.tolist()) or not (sub==sub.T).all(): continue
        if not all(set(T[x,A].tolist())==set(T[A,x].tolist()) for x in range(0,n,7)): continue
        # basis of A: coordinate generators
        nz=[c for c in range(d) if c not in zeros]
        gens=[]
        for c in nz:
            v=np.zeros(d,dtype=np.int64); v[c]=1; a=int(v@pw); h=hat(a); gens+= [h,shift(h),shift(shift(h))]
        # abelian?
        ab=all(eqg(mul(x,y),mul(y,x)) for x in gens for y in gens)
        # enumerate V (abelian, gens of order p)
        V={key(I):I}; frontier=[I]
        for g in gens:
            cur=list(V.values()); 
            for v in cur:
                w=v
                for _ in range(p-1):
                    w=mul(w,g); V.setdefault(key(w),w)
        # normal? conj of each generator by random m-hats (and shifts)
        bad=0; tot=0
        for _ in range(12):
            mh=hat(int(rng.integers(n)))
            for g in (mh,shift(mh),shift(shift(mh))):
                gi=ginv(g)
                for v in gens:
                    c=mul(mul(gi,v),g); tot+=1
                    if key(c) not in V: bad+=1
        print(f"|A|={len(A)} V abelian:{ab} |V|={len(V)} conj-outside-V: {bad}/{tot}",flush=True)
