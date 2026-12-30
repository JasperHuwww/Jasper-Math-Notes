"""Exact finite accounting in tip-predictor.md, including all test errors."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles


def run(n, rng, stats):
    I = range(n)
    add = (lambda i,j: (i+j) % n) if rng.getrandbits(1) else (lambda i,j: i ^ j)
    prob = rng.randrange(3, 9)
    E = [(i,j,add(i,j)) for i,j in product(I,repeat=2) if rng.randrange(10)<prob]
    arcs, xy, xz, yz = triangles(n, E)
    g = {(p,c): 2*int((p,c) in xz)-1 for p,c in product(I,repeat=2)}
    orig = [t for t in arcs.values() if rng.randrange(7)]
    m0 = Counter(t[:3] for t in orig)
    den = max(len(orig),1)
    num = 2*sum(j*j for j in m0.values())
    sub = [t for t in orig if m0[t[:3]]*den<=num]
    assert 2*len(sub)>=len(orig)
    stats["hosts"] += 1
    stats["trimmed"] += len(orig)-len(sub)
    m = Counter(t[:3] for t in sub)
    S = defaultdict(dict)
    for a,b,c,r,s,t in sub:
        assert s not in S[b,c] and yz[s,c]==r and xy[r,b]==t and yz[s,t]==a
        S[b,c][s]=a
    J = Counter()
    for (b,c), data in S.items():
        assert sum(m[a,b,c] for a in I)==len(data)
        for p in I:
            if (p,b) not in xy:
                continue
            z=xy[p,b]
            J[b,c,p]=sum(g[a,z] for a in data.values())
            cut = missing = fail = slack = 0
            for s,a in data.items():
                F, H = (p,s) in xy, (s,z) in yz
                W = g[p,c]*g[a,z]
                cut += 2*F-1
                missing += (not F) and H
                fail += (F or H) and W<0
                slack += not(F or H) and W>0
                stats["slots"] += 1
            assert g[p,c]*J[b,c,p]==cut+2*missing-2*fail+2*slack
            stats["charged_errors"] += fail
            stats["positive_slack"] += slack

    # n^2 U, computed both as a sum over labels and as a vector pairing.
    U = {}
    for c in I:
        assert den*sum(m[a,b,c]**2 for a,b in product(I,repeat=2))<=num*n*n
        for p in I:
            U[p,c]=sum(J[b,c,p] for b in I)
            assert abs(U[p,c])<=n*n
            assert U[p,c]==sum(m[a,b,c]*g[a,xy[p,b]] for a,b in product(I,repeat=2)
                               if (p,b) in xy)
    C = {c for c in I if rng.getrandbits(1)}
    # n^3 V and factors, with a separate supported transpose per matching.
    V = Counter()
    for y in I:
        image = set()
        for p,z in product(I,repeat=2):
            if (p,y) not in xy or (y,z) not in yz or xy[p,y] not in C:
                continue
            a,c = yz[y,z],xy[p,y]
            assert (a,c) not in image
            image.add((a,c))
            V[p,z] -= U[a,c]
            stats["entry_flips"] += g[p,z] == -g[a,c]
            stats["transfer_slots"] += 1
    for p,z in product(I,repeat=2):
        pairing = sum(m[r,b,xy[p,y]]*g[r,xy[yz[y,z],b]] for y,r,b in product(I,repeat=3)
                      if (p,y) in xy and xy[p,y] in C and (y,z) in yz and (yz[y,z],b) in xy)
        assert V[p,z]==-pairing and abs(V[p,z])<=n**3
        stats["factorizations"] += 1


if __name__=="__main__":
    rng=Random(12240)
    stats=Counter()
    for n in (4,8,16):
        for _ in range(32):
            run(n,rng,stats)
    assert min(stats.values())>0
    print(dict(stats))
