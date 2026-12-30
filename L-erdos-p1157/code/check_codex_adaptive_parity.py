"""Exact weighted conflict walks and scalar comparisons for adaptive-parity.md."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import gcd
from random import Random


def trial(rng, stats, size):
    # Joint masses on labelled edges in arbitrary integer units.
    # This allows nonuniform vertex measures and parallel labels.
    n = 2*size
    edges = {}
    for i, j in product(range(size), repeat=2):
        if i != j and rng.randrange(3) == 0:
            continue
        for t in range(rng.randrange(1, 4)):
            edges[i, size+j, t] = rng.randrange(1, 6)
    d = [sum(w for (i, j, _), w in edges.items() if u in (i, j)) for u in range(n)]
    scale = 1
    for v in d:
        scale *= v//gcd(scale, v)

    P = [[0]*n for _ in range(n)]
    steps = []
    for e, w in edges.items():
        i, j, _ = e
        for u, v in ((i, j), (j, i)):
            mass = scale*w//d[u]
            P[u][v] += mass
            steps.append((e, u, v, mass))
    assert all(sum(row) == scale for row in P)
    conflict = {(e, f) for e, f in product(edges, repeat=2) if rng.randrange(10) == 0}
    assert all(P[i][j]*d[i] == P[j][i]*d[j] for i, j in product(range(n), repeat=2))
    kappa = max(sum(w for f, u, v, w in steps if u == a and (e, f) in conflict)
                for e in edges for a in range(n))
    if (kappa == 0):
        return
    pairs = [(i, j, u, v, m*w) for e, i, j, m in steps for f, u, v, w in steps
             if (e, f) in conflict]
    powers = [[[int(i == j) for j in range(n)] for i in range(n)]]
    tr = [n]
    for _ in range(62):
        last = powers[-1]
        powers.append([[sum(x*y for x, y in zip(row, col)) for col in zip(*P)]
                       for row in last])
        tr.append(sum(powers[-1][i][i] for i in range(n)))
    for length in (6, 14, 30, 62):
        prev = length//2-1
        assert tr[prev]*scale**(length-prev) >= tr[length] >= scale**length
        for s in range(1, length//2+1):
            A, B = powers[s-1], powers[length-s-1]
            bad = sum(w*A[j][u]*B[v][i] for i, j, u, v, w in pairs)
            rev = sum(w*B[j][u]*A[v][i] for i, j, u, v, w in pairs)
            assert bad == rev
            assert bad**2*scale <= kappa*(tr[prev]*scale**(length-prev))**2
            stats["nonzero conflicts"] += bool(bad)
            stats["trace bounds"] += 1
        assert length*(length-1)//2 % 2 == 1
    stats["weighted graphs"] += 1


def margins(stats):
    for h in range(1, 19):
        lengths = [2**(j+2)-2 for j in range(h+1)]
        m = 1
        for r, l in zip(lengths, lengths[1:]):
            assert l % 4 == 2 and r == l//2-1
            m *= l
        for a in (Q(1), Q(1, 2), Q(7, 37), Q(1, 10**6)):
            qh = (a/16)**2 / (4**h * m**4)
            assert m**4*qh*(16/a)**2 == Q(1, 4**h)
            stats["selection products"] += 1
        if h == 8:
            assert Q(1, 384)**8 / (m**4*96**2) > Q(1, 2**(38*8))
    # r^2 is rational even when xi is not a square.
    for j in range(1, 101):
        xi = Q(j, 100)
        rho = xi/16
        eta = xi**10/2**416
        r2 = xi**5/2**192
        assert r2 == rho**5/2**172
        G = 26*eta
        assert G <= r2*r2/100**4
        assert G**2 <= r2**3/60**6
        assert Q(1, 24)*r2-G/r2 > r2/25
        assert (8*2**38)**4*r2**2/rho**5 == r2/256
        stats["density checks"] += 1


if __name__ == "__main__":
    rng, stats = Random(1200379), Counter()
    for k in (2, 3, 4):
        for _ in range(12):
            trial(rng, stats, k)
    margins(stats)
    print(dict(stats))
