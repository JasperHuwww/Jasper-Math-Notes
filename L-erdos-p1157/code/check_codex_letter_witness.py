"""Exact integer checks for the two-column sampler and prefix inequality."""
from collections import Counter, defaultdict
from itertools import product
from math import log2
from check_codex_transported import tables, pages

tests = Counter()


def check(n,T):
    if not T:
        return
    _,A,_=pages(n,T)
    laws,B,_=pages(n,[(y,x,z) for x,y,z in T])
    f={(x,y):z for x,y,z in T}
    h={(y,z):x for x,y,z in T}
    g={(x,z):y for x,y,z in T}
    vlist=[]
    first=Counter()
    two=Counter()
    rows=Counter()
    # pi with denominator n^5, Pi n^6
    for a,b,c in product(range(n),repeat=3):
        D=a,b,c
        for s in range(n):
            try:
                z=f[h[b,f[s,a]],c]
            except KeyError:
                continue
            v=Counter({y:w for y,w in laws.get(D,{}).items() if (y,z) in h})
            vlist.append((s,z,v))
            for y,w in v.items():
                x=h[y,z]
                first[x,s]+=w
                for t,u in v.items():
                    two[z,y,t]+=w*u
                    rows[x,y,t]+=w*u
                    tests["ordered pin records"]+=1
    assert first==A
    assert all(r<=B[y,t] for (z,y,t),r in two.items())
    assert all(r<=B[y,t] for (x,y,t),r in rows.items())
    assert sum(two.values())*len(vlist)>=sum(A.values())**2
    # Compare each sampled partition for full and restricted tests.
    bits=defaultdict(int)
    for (y,t),b in B.items():
        w=tuple(int(((x,y) in f)==((x,t) in f)) for x in range(n))
        bits[w]+=b
    sb=sum(B.values())
    agree={(x,s):sum(b for w,b in bits.items() if w[x]==w[s]) for x,s in A}
    parts=Counter({(tuple(range(n)),):1})
    rho_sum=0
    prefix_budget=0
    aa=1/16
    for j in range(4):
        nex=Counter()
        rho=0
        for part,count in parts.items():
            idx={i:c for c in part for i in c}
            good=[x for x in range(n) if 16*len(idx[x])>=n]
            rho+=count*sum(b for (x,s),b in A.items() if idx[x]==idx[s])
            err=0
            for w,b in bits.items():
                pp=[]
                for c in part:
                    x=tuple(i for i in c if w[i])
                    y=tuple(i for i in c if not w[i])
                    pp.extend(z for z in (x,y) if z)
                    if 16*len(c)>=n:
                        err+=b*(2*len(x)*len(y)/len(c))
                nex[tuple(sorted(pp))]+=b*count
            prefix_budget+=count*err/(n*sb**(j+1))
            for restricted in (False,True):
                single=double=0
                support=set()
                for s,z,v in vlist:
                    if s not in good:
                        continue
                    keep=[]
                    for y in v:
                        x=h[y,z]
                        if idx[x]==idx[s] and (not restricted or agree[x,s]*2>=sb):
                            keep.append(y)
                    l=sum(v[y] for y in keep)
                    single+=l
                    double+=l*l
                    for y,t in product(keep,repeat=2):
                        if (h[y,z],t) in f and (h[t,z],y) in f:
                            support.add((z,y,t))
                hit=sum(B[y,t] for z,y,t in support)
                assert single**2<=len(vlist)*double
                assert double <= 2*hit+4*err+1e-8
                tests["word restrictions"]+=1
        assert rho==sum(b*agree[x,s]**j for (x,s),b in A.items())
        rho_sum+=rho**2/sb**(2*j)
        parts=nex
        tests["prefix moments"]+=1
    assert 2*prefix_budget<=log2(1/aa)+4+1e-12
    folded=0.
    for (x,s),b in A.items():
        for (u,r),c in A.items():
            y=agree[x,s]*agree[u,r]/sb**2
            folded+=b*c*(1+y+y*y+y**3)
            tests["kernel pairs"]+=1
    assert abs(rho_sum-folded)<1e-9*max(1,rho_sum)


for n,T in tables():
    for _ in range(3):
        check(n,T)
        T=[(y,z,x) for x,y,z in T]
for n in range(1,151):
    for k in range(n+1):
        p=k/n
        budget=sum(x*min(4,-log2(x)) for x in (p,1-p) if x)
        assert 4*p*(1-p)<=budget+1e-12
        tests["clipped comparisons"]+=1
print(dict(tests))
