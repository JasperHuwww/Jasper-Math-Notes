"""Masked fibre checks and finite spectral estimates for local-descent.md."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_descent import dot, gram, sorted_eig
from check_codex_fibre import test


def probe(n, edges, C, D, rng, stats):
    arcs, xy, xz, yz = triangles(n, edges)
    v = range(n)
    masks = {b: {p for p in C if (p,b) in xy and xy[p,b] in D and rng.randrange(3)}
             for b in v}
    test(n, edges, stats, masks)
    # Rows of a are the columns of the restricted sign, divided by n.
    a = [[(2*((p,t) in xz)-1)/n if t in D and p in C else 0 for p in v] for t in v]
    spec = sorted_eig(gram(a))
    mult = Counter(rec[:3] for rec in arcs.values())
    M = sum(m*m for m in mult.values()) / n**3
    for k in sorted({1, 2, n//2, n-1}):
        if k >= n:
            continue
        lead = sum(w for w,_ in spec[:k])
        lam2 = max(0, spec[k][0])
        assert k*lam2 <= lead+1e-8
        residual = [[a[t][p]-sum(vv[t]*sum(vv[i]*a[i][p] for i in v)
                                    for w,vv in spec[:k]) for p in v] for t in v]
        rlead = sorted_eig(gram(residual))[0][0]
        assert abs(rlead-lam2) < 1e-8
        cost = sum(m*abs(sum(residual[c][p]*(2*((x,xy[p,b]) in xz)-1)
                               for p in v if (p,b) in xy))
                   for (x,b,c),m in mult.items()) / n**3
        assert cost*cost <= M*lam2+1e-8
        stats["comparison bounds"] += 1
        # The multiplier is a fixed diagonal contraction for each b,s.
        for b in v:
            s = rng.randrange(n)
            u = [[residual[t][p]*(((s,xy[p,b]) in yz)-((p,s) in xy))
                  if p in masks[b] else 0 for p in v] for t in v]
            eigs = sorted_eig(gram(u))
            for d in (1, max(1,n//3)):
                assert sum(w for w,_ in eigs[:d]) <= d*lam2+1e-8
                stats["masked projection bounds"] += 1


def main():
    stats = Counter()
    rng = Random(501892)
    for n in range(3, 12):
        v = range(n)
        for j in range(10):
            x, y = (rng.sample(v, n) for _ in range(2))
            edges = [(p,s,(x[p]+y[s]) % n) for p,s in product(v, repeat=2)
                     if rng.randrange(5) <= j%4]
            if j == 0:
                edges = [(0,i,i) for i in range(1,n)]+[(i,0,i) for i in range(1,n)]
                edges += [(i,i,0) for i in range(1,n)]
            C, D = ({i for i in v if rng.randrange(4)} for _ in range(2))
            probe(n, edges, C, D, rng, stats)
    assert stats['off diagonal'] > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
