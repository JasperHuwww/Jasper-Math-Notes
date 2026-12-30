# GF(p^m) with exp/log tables; elements ints 0..q-1 (base-p digit vectors)
def irreducible(p,m):
    import itertools
    for tail in itertools.product(range(p),repeat=m):
        f=list(tail)+[1]
        if f[0]==0: continue
        # check primitive by generating
        q=p**m
        def mulx(v):
            v=[0]+v; top=v.pop()
            return [(a-top*b)%p for a,b in zip(v,f[:m])]
        v=[1]+[0]*(m-1); seen=set(); ok=True
        for i in range(q-1):
            t=tuple(v)
            if t in seen: ok=False;break
            seen.add(t); v=mulx(v)
        if ok and len(seen)==q-1: return f
def build(p,m):
    f=irreducible(p,m); q=p**m
    exp=[0]*(2*q); log=[0]*q
    v=[1]+[0]*(m-1)
    enc=lambda v: sum(c*p**i for i,c in enumerate(v))
    for i in range(q-1):
        e=enc(v); exp[i]=e; log[e]=i
        v=[0]+v; top=v.pop(); v=[(a-top*b)%p for a,b in zip(v,f[:m])]
    for i in range(q-1,2*q): exp[i]=exp[i-(q-1)]
    def add(a,b):
        r=0;pw=1
        while a or b:
            r+=((a%p+b%p)%p)*pw; a//=p;b//=p;pw*=p
        return r
    def neg(a):
        r=0;pw=1
        while a: r+=((-(a%p))%p)*pw; a//=p; pw*=p
        return r
    def mul(a,b):
        if a==0 or b==0: return 0
        return exp[log[a]+log[b]]
    def inv(a): return exp[(q-1-log[a])%(q-1)]
    return q,add,neg,mul,inv
