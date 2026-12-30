"""Exact finite parts of ternary-joint.md. Python 3, no solver."""
from fractions import Fraction as F
from collections import Counter
from itertools import product, combinations_with_replacement
from check_ternary_surjective import V, record


def admissible(t):
    m = tuple(sorted(x[0] for x in t))
    if m == (1, 3, 5):
        d = next(x for x in t if x[0] == 3)
        return min(d[1:3]) >= 2
    return m in [(0, 4, 5), (1, 4, 4), (2, 2, 5), (2, 3, 4), (3, 3, 3)]


def finite():
    counts = Counter()
    bounds = {}
    singles = set()
    partials = 0
    for arr in product(V, repeat=9):
        t = record(arr)
        if not admissible(t):
            continue
        m, n, b, r, s = map(tuple, zip(*t))
        profile = tuple(sorted(m))
        counts[profile] += 1
        z = int(not (profile == (3, 3, 3) and min(sum(n), sum(b)) == 3))
        p = [min(F(m[d], 2), n[d]) for d in V]
        q = [min(F(m[d], 2), b[d]) for d in V]
        assert sum(n)+sum(b) >= 10
        assert (sum(p)+sum(q))/2 >= F(15, 4)+F(z, 2)
        assert sum(sorted(p)[:2]) >= 2
        w = [n[d]-F(m[d], 2) for d in V]
        norm = sum(x*x for x in w)-sum(w)**2/3
        lower = 3*sum(n)-F(27, 2)-norm/2
        test = sum(p)-lower/12
        bounds[profile, z] = max(bounds.get((profile, z), 0), test)
        assert test <= F(27, 8)+F(101, 100)*z
        for c in V:
            a, d = [j for j in V if j != c]
            singles.add((m[c], n[c], r[c] > 0))
            assert p[c] >= 1-z
            assert p[c] <= 1+F(3, 2)*z+(p[a]+p[d]-2)/2
            if r[c] == 0:
                assert p[a]+p[d] >= 4-F(m[c], 2)
                assert n[a]+n[d]+b[a]+b[d] >= 7
                if s[d] == 0:
                    assert n[a]+b[a] >= 4
                if s[c] == 0:
                    partials += 1
                    assert p[a]+p[d] >= F(5, 2)
                    assert n[a]+n[d]+b[a]+b[d] >= 8
                    for j in [a, d]:
                        assert n[j]+b[j] >= 4-F(2*m[c], 3)
                        if not (profile == (1, 3, 5) and m[c] == 3):
                            assert n[j]+b[j] >= 4-int(m[c] >= 2)
    print("counts", sum(counts.values()), dict(sorted(counts.items())))
    print("partial masks", partials, "square-completion maxima", dict(sorted(bounds.items())))
    return sorted(singles)


def test_weights(singles):
    types = set()
    for mix in combinations_with_replacement(singles, 4):
        m, n, r = map(sum, zip(*mix))
        types.add((F(m, 4), F(n, 4), bool(r)))
    def weight(m, n, cap):
        return max(F(-1, 2), (min(n, m/2)-cap)/m) if m else F(-1, 2)
    seen = 0
    for t, repeat in sorted({(x[1], x[2]) for x in types}):
        cap = max(3-t, F(3, 4) if repeat else F(3, 2))
        w = [(n, r, weight(m, n, cap)) for m, n, r in types]
        for (n, r, f), (v, s, g) in product(w, repeat=2):
            if (repeat and n+v > 3) or (r and t+v > 3) or (s and t+n > 3):
                continue
            assert f+g <= 0
            if repeat or t >= 2:
                # The upper envelopes 5/2, n and 3/2 for no repetition.
                def upper(x, rep):
                    return min(F(5, 2), x) if rep else x/2
                assert upper(n, r)+upper(v, s) <= 3
            seen += 1
    print("mixed records", len(types), "weight tests", seen)


def margins():
    # Maxima of x - (4/15)*k*x*(x-3/2), computed even on the full real line.
    for k in [2, 3]:
        a = F(4*k, 15)
        assert (1+3*a/2)**2/(4*a) < F(38, 25)
    for rho in [F(0), F(3, 5), F(1)]:
        cap = F(27, 8)+F(101, 100)*rho if rho <= F(3, 5) else F(101, 25)
        assert cap < F(15, 4)+rho/2
    assert F(101, 25) < F(15, 4)+F(3, 10)
    for S in [F(1, 2), F(13, 20), F(3, 4), F(1)]:
        cap = F(3, 4)+1+S/2+max(F(3, 2), 3-2*S)
        assert cap <= 4
        if S >= F(13, 20):
            assert cap <= F(151, 40) < F(15, 4)+F(1, 8)
    assert 4 < F(15, 4)+F(11, 40)
    assert F(11, 20)+F(3, 2)*F(3, 40) < F(3, 4)
    # Additional deficit budget for permutation masks of type 135.
    eta = F(3, 100)
    for rho in [F(0), F(13, 20)]:
        assert F(27, 8)+F(101, 100)*rho < F(15, 4)+rho/2-eta
    assert F(101, 25) < F(15, 4)+F(13, 40)-eta
    assert 2+F(27, 100)+F(3, 2) < F(15, 4)+F(1, 8)-eta
    for d in [0, eta]:
        emax = (F(1, 8)+3*d/2)*F(4, 5)
        rho_min = F(3, 4)-F(3, 2)*emax-d
        x_min = F(7, 4)+rho_min/2-emax-d
        assert emax <= F(136, 1000)
        assert x_min >= F(1842, 1000)
        assert 2*x_min > 5*(F(5, 2)-x_min)
    assert F(1, 12)**2/(4*F(5, 6)) == F(1, 480)
    assert 3*F(1, 480) < (1-3*F(136, 1000))*eta
    print("all scalar endpoint inequalities passed")


if __name__ == "__main__":
    test_weights(finite())
    margins()
