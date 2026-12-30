# CRT-model eigenvalue n*Lambda_K(A,chi) = n * sum_{e<=K} wt_e prod_{p in A\e} a_p prod_{p notin A∪e}(1-1/(p^2-1)), a_p=-chi_p/(p^2-1)
import sys, itertools, numpy as np
N=int(sys.argv[1]); c=float(sys.argv[2]); n=int(sys.argv[3]); K=N**(1/3)
P=[p for p in range(3,400) if all(p%q for q in range(2,int(p**.5)+1))]
def fac(e):
    out=[]; x=e
    for p in P:
        if x%p==0:
            x//=p
            if x%p==0: return None
            out.append(p)
        if x==1: break
    return out if x==1 else None
es=[(e,fac(e)) for e in range(1,int(K)+1,2)]; es=[(e,f) for e,f in es if f is not None]
base=np.prod([1-1/(p*p-1) for p in P])
def Lam(A,chi):
    tot=0.0
    for e,f in es:
        fs=set(f); t=c**len(f)
        for p in f: t/=(p*p-1)
        for p,ch in zip(A,chi):
            if p not in fs: t*=-ch/(p*p-1)
        corr=base
        for p in set(A)|fs: corr/=(1-1/(p*p-1))
        tot+=t*corr
    return tot
best=[]
small=P[:12]
for r in range(1,5):
    for A in itertools.combinations(small,r):
        d=int(np.prod(A))
        if d>40*K: continue
        for chi in itertools.product([1,-1],repeat=r):
            best.append((n*Lam(A,chi),A,chi))
best.sort()
print(f"N={N} K={K:.1f} c={c}: most negative CRT-model types:")
for v,A,chi in best[:6]: print(f"   {v:9.2f}  A={A} chi={chi}")
