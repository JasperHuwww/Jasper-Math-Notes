"""Exact pointwise check for ternary-five.md. No optimizer or search data needed."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations

V = range(3)
TYPES = [('N', -1, -1, -1)]
for c in V:
    for s in 'LH':
        a, b = [v for v in V if v != c]
        TYPES.append((s, c, a, b))
    for a, b in permutations(v for v in V if v != c):
        for s in 'AB':
            TYPES.append((s, c, a, b))


def data(cells):
    masks = tuple(tuple(divmod(i, 3) for i in range(9) if cells[i] == c) for c in V)
    return tuple((len(mask), len({j for i, j in mask}), len({i for i, j in mask}))
                 for mask in masks)


def price(t):
    m, n, _ = map(tuple, zip(*t))
    p = tuple(min(Q(m[d], 2), n[d]) for d in V)
    w = tuple(n[d]-Q(m[d], 2) for d in V)
    ell = 3*sum(n)-Q(27, 2)-(sum(x*x for x in w)-sum(w)**2/3)/2

    def z(d, beta):
        return beta*(n[d]-Q(3, 2))-(n[d]-Q(3, 2)-Q(m[d]-beta, 2))**2/2

    out = []
    for s, c, a, b in TYPES:
        if s == 'N':
            f = 3*ell
        elif s == 'L':
            f = 37*(p[a]+p[b]-2)+28*(p[c]-Q(9, 5))
        elif s == 'A':
            f = 23*(p[a]-Q(3, 4))+21*(p[c]-Q(9, 5))+7*z(b, 3)
        elif s == 'H':
            f = 24*(p[a]+p[b]-2)+4*(z(a, Q(5, 2))+z(b, Q(5, 2)))
        else:
            assert s == 'B'
            f = 32*(p[a]-Q(3, 4))+9*z(b, 3)
        assert (40*f).denominator == 1
        out.append(int(40*f))
    return out


def check():
    assert len(TYPES) == 19
    assert 2*Q(9, 5) > 5*(Q(5, 2)-Q(9, 5))
    rec = Counter()
    profiles = Counter()
    for cells in product(V, repeat=9):
        counts = tuple(sorted(cells.count(v) for v in V))
        if counts[-1] > 5:
            continue
        profiles[counts] += 1
        t = data(cells)
        rec[t] += 1
        assert sum(d[0] for d in t) == 9
        for c, (m, n, b) in enumerate(t):
            if m == n == b:
                assert sum(t[d][1]+t[d][2] for d in V if d != c) >= 8
    costs = {t: price(t) for t in rec}
    minima = {}
    checks = count = 0
    for t, mult in rec.items():
        rev = tuple((m, b, n) for m, n, b in t)
        assert rec[rev] == mult
        for i, (s, c, _, _) in enumerate(TYPES):
            for j, (u, d, _, _) in enumerate(TYPES):
                high = int(s in 'HB')+int(u in 'HB')
                if high == 2 and c == d:
                    if not (t[c][0] == t[c][1] == t[c][2]):
                        continue
                    K40 = 2470
                elif high == 2:
                    K40 = -560
                elif high == 1:
                    K40 = -300
                else:
                    K40 = 200
                gap = costs[t][i]+costs[rev][j]-K40
                assert gap > 0, (t, TYPES[i], TYPES[j], gap)
                key = ''.join(sorted(s+u))
                minima[key] = min(minima.get(key, 10**6), gap)
                checks += 1
                count += mult
    print("profiles", dict(sorted(profiles.items())))
    print("tables", sum(rec.values()), "records", len(rec), "pairs", checks, "with multiplicity", count)
    print("minima times 40", dict(sorted(minima.items())))
    print("gap", Q(min(minima.values()), 40))


if __name__ == "__main__":
    check()
