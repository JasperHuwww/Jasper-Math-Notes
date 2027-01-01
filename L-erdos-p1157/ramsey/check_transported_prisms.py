"""Exact checks for the weighted prism Cauchy bound."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_shared_pin import tables

rng = Random(14390101)
stats = Counter()


def matrix(n,mode):
    if mode==0:
        return [[Q(1,n)]*n for _ in range(n)],n
    subsets = defaultdict(list)
    for x in range(n):
        subsets[rng.randrange(1+n//2)].append(x)
    U = [None]*n
    for A in subsets.values():
        w = [rng.randrange(4) for _ in range(n)]
        row = [Q(t,sum(w)+1) for t in w]
        for x in A:
            U[x]=row
    return U,min(map(len,subsets.values()))


def test(n,T):
    V = range(n)
    fy = {(x,s):t for x,s,t in T}
    fz = {(x,t):s for x,s,t in T}
    fx = {(s,t):x for x,s,t in T}
    # Count repeated rectangles, allowing all coincidences.
    words = Counter()
    for x,w,s,j in product(V,repeat=4):
        cells = [(x,s),(x,j),(w,s),(w,j)]
        if all(e in fy for e in cells):
            words[tuple(fy[e] for e in cells)] += 1
    octs = sum(t*t for t in words.values())
    # The L,V,W incidences are enumerated by actual pairs of table entries.
    L = defaultdict(set)
    H = defaultdict(dict)
    W = defaultdict(set)
    for (x,s,t),(w,j,u) in product(T,repeat=2):
        if t==u:
            L[s,j].add((x,w))
        if x==w:
            H[s,j][t,u] = x
        if s==j:
            W[x,w].add((t,u))
    hits = defaultdict(list)
    for d,rows in L.items():
        for e in rows:
            for v,a in H[d].items():
                hits[e,v].append(a)
    raw = sum(len(A)**2 for A in hits.values())
    assert raw<=octs
    for mode in [0,1]:
        U,h = matrix(n,mode)
        M = max(max(row) for row in U)
        tips = Counter()
        for x,s,t in product(V,repeat=3):
            a,b,c = fx.get((s,t)),fz.get((x,t)),fy.get((x,s))
            if None not in (a,b,c):
                tips[a,b,c] += U[a][x]
        P = sum(t*t for t in tips.values())
        denom = {(x,w):sum(row[x]*row[w] for row in U)
                 for x,w in product(V,repeat=2)}
        cost = sum(len(W[e])*d for e,d in denom.items())
        actual = energy = Q(0)
        for (e,v),arms in hits.items():
            x,w = e
            terms = [U[a][x]*U[a][w] for a in arms]
            assert h*max(terms)<=denom[e]
            if v in W[e]:
                actual += sum(terms)
            if denom[e]:
                energy += sum(terms)**2/denom[e]
        assert P==actual
        assert P**2<=cost*energy and cost<=n*n
        assert energy<=M**2*raw/h
        assert P**2<=n*n*M**2*octs/h
        stats["weighted cases"]+=1
        stats["positive"]+=int(P>0)
        stats["denominators"]+=len(denom)
        if mode==0 and P>0:
            stats["positive equality"]+=int(P**2==n*n*M**2*octs/h)
    stats["tables"]+=1


if __name__=="__main__":
    for n,T in tables():
        test(n,T)
    for n in [2,4,8]:
        test(n,[(a,b,a^b) for a,b in product(range(n),repeat=2)])
    print(sorted(stats.items()))
