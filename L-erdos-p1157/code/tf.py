# Twisted field F_{p^k}: x*y = x y - c x^{p^i} y^{p^j}.  Field via primitive poly; elements as ints (base-p digits).
import numpy as np, itertools, sys
def build(p,k):
    # find primitive polynomial by brute force: monic degree k, x is generator
    q=p**k
    for coeffs in itertools.product(range(p),repeat=k):
        if coeffs[0]==0: continue
        # poly x^k = -(c_{k-1}x^{k-1}+...+c0)  ; represent elements as digit vectors
        exp=np.zeros(q-1,dtype=np.int64); v=[1]+[0]*(k-1); seen=set(); ok=True
        for e in range(q-1):
            iv=sum(d*p**t for t,d in enumerate(v))
            if iv in seen: ok=False;break
            seen.add(iv); exp[e]=iv
            top=v[-1]; v=[0]+v[:-1]
            v=[(v[t]-top*coeffs[t])%p for t in range(k)]
        if ok and len(seen)==q-1: break
    log=np.full(q,-1,dtype=np.int64); log[exp]=np.arange(q-1)
    dig=np.array([[ (x//p**t)%p for t in range(k)] for x in range(q)])
    pw=p**np.arange(k)
    add=lambda a,b: (((dig[a]+dig[b])%p)@pw)
    sub=lambda a,b: (((dig[a]-dig[b])%p)@pw)
    return q,exp,log,add,sub
