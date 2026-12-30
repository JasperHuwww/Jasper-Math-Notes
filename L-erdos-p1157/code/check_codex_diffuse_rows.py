"""Exact checks for diffuse-rows.md. All numerical inequalities use integer scaling."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_pivots import partial_latin


def test(n,e,w,stats):
    v = range(n)
    xy = {(x,y): z for x,y,z in e}
    xz = {(x,z) for x,y,z in e}
    f = [[2*((p,y) in xy)-1 for y in v] for p in v]
    g = [[2*((p,z) in xz)-1 for z in v] for p in v]
    m, t = sum(w), max(w)
    # L is f minus a constant row vector. Use ||L||^2 <= max abs Gram row sum.
    d = [int(sum(row)>0) for row in f]
    L = [[a-shift for a in row] for row,shift in zip(f,d)]
    k = max(sum(abs(sum(a*b for a,b in zip(u,u2))) for u2 in L) for u in L)
    theta = [sum(w[p] for p in v if (p,z) in xz) for z in v]
    A = [[sum(w[p]*L[p][y]*g[p][z] for p in v) for z in v] for y in v]
    for z in v:
        assert sum(A[y][z]**2 for y in v) <= k*t*m
    op = sum(w[x]*A[y][z] for x,y,z in e)
    assert op**2 <= (n*t*m)**2*k
    tail = sum(w[x]*sum(w[p]*d[p]*g[p][z] for p in v) for x,y,z in e)
    assert tail**2 <= (n*m)**2*m*sum(w[p]*d[p]**2 for p in v)
    total = sum(w[x]*w[p]*g[p][z] for x,y,z in e for p in v if (p,y) in xy)
    both = sum(w[x]*w[p] for x,y,z in e for p in v if (p,y) in xy
               and (p,z) in xz and (x,xy[p,y]) in xz)
    assert total <= both
    assert 2*total == sum(a*(2*a-m) for a in theta) + op + tail
    stats['weighted overlays'] += 1
    # Retain exactly the top floor(n/2) symbols, including the zero-size case.
    order = sorted(v,key=lambda z:theta[z],reverse=True)
    J = set(order[:n//2])
    r = theta[order[n//2]]
    val = sum(theta[z] for z in J)
    assert val == len(J)*r + sum(max(0,a-r) for a in theta)
    counts = [sum(w[x] for x in v if xy.get((x,y)) in J) for y in v]
    bothJ = sum(w[x]*w[p] for x,y,z in e if z in J for p in v
                if xy.get((p,y)) in J and (p,z) in xz and (x,xy[p,y]) in xz)
    angles = sum(q*q for q in counts)
    assert val**2 <= n*angles
    assert angles <= bothJ + 2*sum(theta[z]*(m-theta[z]) for z in J)
    assert 5*val**2 <= n*bothJ + 2*n*m*val
    stats['top-half tests'] += 1
    stats['positive restricted exceptions'] += int(bothJ>0)


def main():
    stats = Counter()
    rng = Random(501936)
    for n in range(1,4):
        for e in partial_latin(n):
            for w in [[1]*n, [rng.randrange(1,10) for i in range(n)]]:
                test(n,e,w,stats)
    for n in range(4,17):
        for j in range(36):
            x,y = rng.sample(range(n),n),rng.sample(range(n),n)
            e = [(r,s,(x[r]+y[s])%n) for r,s in product(range(n),repeat=2)
                 if rng.randrange(8) <= j%8]
            w = [rng.randrange(8) for i in range(n)]
            w[j%n] += 1
            test(n,e,w,stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
