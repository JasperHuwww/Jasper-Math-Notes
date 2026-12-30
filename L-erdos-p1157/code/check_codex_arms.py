"""Exact finite checks for arm-symmetry.md with explicit angle errors."""
from collections import Counter
from itertools import product
from random import Random
from check_codex_pivots import partial_latin


def trial(n, edges, counts):
    xy = {(i, b): z for i, b, z in edges}
    xz = {(i, z): b for i, b, z in edges}
    yz = {(b, z): i for i, b, z in edges}
    assert len(xy) == len(xz) == len(yz) == len(edges)
    for i in range(n):
        labels = [b for b in range(n) if (i, b) in xy]
        uses = Counter()
        for d in labels:
            t = xy[i, d]
            arms = [(yz[b, t], b) for b in labels if (b, t) in yz]
            rows = {x for x, b in arms}
            for x in range(n):
                if (x, t) in xz:
                    assert (x in rows) == ((i, xz[x, t]) in xy)
                    assert ((x in rows) != ((x, d) not in xy)) == (
                        ((x, d) in xy) == ((i, xz[x, t]) in xy))
                else:
                    assert x not in rows
            uses.update(arms)
            for (x, b), (y, c) in product(arms, repeat=2):
                f1, f2 = (x, c) in xy, (y, b) in xy
                g1, g2 = (x, xy[i, c]) in xz, (y, xy[i, b]) in xz
                same = (f1 == g1) == (f2 == g2)
                assert same == ((f1 != f2) == (g1 != g2))
                counts['double arms'] += 1
                counts['both skew'] += (f1 != f2 and g1 != g2)
                counts['asymmetric products'] += not same
        for x, b in product(range(n), labels):
            present = (x, b) in xy and (i, xy[x, b]) in xz
            assert uses[x, b] == int(present)
            if (x, b) in xy:
                assert (present != ((x, xy[i, b]) not in xz)) == (
                    ((x, xy[i, b]) in xz) == ((i, xy[x, b]) in xz))
            counts['single tests'] += 1
    counts['systems'] += 1


def model(v, counts):
    # Values represented in half units, measure numerators in units of 1/(2n).
    n = len(v)
    a = [2 - s for s in v]
    L = sum(s*s for s in v)
    assert sum(v) == 0
    m = [sum(a[b]*v[b ^ x] for b in range(n)) for x in range(n)]
    assert min(m) == -L
    joint = Counter()
    # Undo the arm weights on the visible part and check (14) exactly.
    active = [b for b in range(n) if a[b]]
    for power in (1, 3, 5):
        lhs = 0
        for b, d in product(active, repeat=2):
            gram = sum(v[p ^ b]*v[p ^ d] for p in range(n))
            lhs += gram**power
        rhs = -sum(m[x]**power for x in range(n) for d in active if a[x ^ d])
        assert lhs == rhs and lhs >= 0
        counts['odd tensor identities'] += 1
    for b, d in product(range(n), repeat=2):
        x = b ^ d
        joint[x, b] += a[b]*a[d]
        assert v[x ^ d] == v[b]
        assert m[x] == -sum(v[p ^ b]*v[p ^ d] for p in range(n))
        for c in range(n):
            assert v[x ^ c] == v[c ^ d ^ b]
        counts['translated pairs'] += 1
    for x in range(n):
        w = [v[x ^ b] for b in range(n)]
        for b in range(n):
            assert joint[x, b] == a[b]*(2-w[b])
        for z in set(v):
            assert sum(a[b]*(2-w[b])*((w[b] == z)-(v[b] == z))
                       for b in range(n)) == 0
        assert sum(a[b]*w[b]**2 for b in range(n)) == (
            2*L + 2*m[x] + sum(a[b]*w[b]*v[b] for b in range(n)))
        if max(m) == L:
            assert sum(a[b]*w[b]**2 for b in range(n)) == 2*L
    counts['models'] += 1


if __name__ == '__main__':
    rng = Random(1157177)
    stats = Counter()
    for E in partial_latin(3):
        trial(3, E, stats)
    for n in (6, 9, 14, 21):
        for k in range(12):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            density = rng.uniform(.38, .72)
            trial(n, [(p[i], q[j], r[(i+j) % n])
                      for i, j in product(range(n), repeat=2)
                      if rng.random() < density], stats)
    for n in (1, 2, 4, 8):
        for v in product(range(-2, 3, 2 if n == 8 else 1), repeat=n):
            if sum(v) == 0:
                model(v, stats)
    print(dict(stats))

