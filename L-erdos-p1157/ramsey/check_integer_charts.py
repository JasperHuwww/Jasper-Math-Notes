"""Finite algebra tests for integer-charts.md. No asymptotic claims."""
from collections import Counter
from itertools import product
from random import Random


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def det(x, y):
    return x[0]*y[1]-x[1]*y[0]


def mul(c, x):
    return tuple(c*t for t in x)


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def sub(x, y):
    return add(x, mul(-1, y))


def mod(x, n):
    return tuple(t % n for t in x)


def apply_matrix(rows, x):
    return tuple(dot(row, x) for row in rows)


def test_uniformity():
    cases = failures = 0
    for p, power in [(3, 2), (3, 3), (5, 2), (7, 2)]:
        n = p**power
        for a, b in product(range(-4, 5), repeat=2):
            law = Counter((a*u+b*v) % n for u, v in product(range(n), repeat=2))
            if a % p or b % p:
                assert len(law) == n and set(law.values()) == {n}
                cases += 1
            else:
                assert len(law) <= n//p
                failures += 1
    print("uniform primitive laws", cases, "nonuniform excluded", failures)


def graph(p):
    # A cycle with closing wedge sum zero and independent adjacent differences.
    r = [(0, 0), (1, 0), (0, 1), (0, 2), ((p+1)//2, 1)]
    b = [0]
    for i in range(5):
        b.append((b[-1]+det(r[i], r[(i+1) % 5])) % p)
    assert b.pop() == 0
    return r, b


def axes(i):
    return [(i-1) % 5, i, (i+1) % 5]


def copy_pair(x, c):
    return tuple(c[:2])+tuple(x)+tuple(c[2:])+tuple(x)


def functional(points, i):
    # Interpolate on the first repeated block using an integer determinant.
    x, y = [z[2:4] for j, z in enumerate(points) if j != i]
    a, b = sub(y, x)
    ell = (0, 0, -b, a, 0, 0, 0, 0)
    d = -dot((-b, a), x)
    vals = [d+dot(ell, z) for z in points]
    assert all(v == 0 for j, v in enumerate(vals) if j != i)
    return vals[i], d, ell


def test_freezing():
    tests = nonunits_over_z = 0
    for p in (3, 5, 7, 11):
        r, _ = graph(p)
        R = [copy_pair(x, (1, 2, -1, 0)) for x in r]
        C = [copy_pair(mul(-1, x), (2, 1, 2, -1)) for x in r]
        for i in range(5):
            for j in axes(i):
                for I, J in product(range(-2, 3), repeat=2):
                    for row in (True, False):
                        idx, var = (axes(i), J) if row else (axes(j), I)
                        pts = [C[z] for z in idx] if row else [R[z] for z in idx]
                        c, d, ell = functional(pts, idx.index(j if row else i))
                        assert c % p
                        nonunits_over_z += abs(c) > 1
                        dl = mul(var, ell)
                        da = c*I-dot(dl, R[i]) if row else d*I
                        db = d*J if row else c*J-dot(dl, C[j])
                        for z in idx:
                            u, v = (i, z) if row else (z, j)
                            got = (da+dot(dl, R[u]), db+dot(dl, C[v]))
                            assert got == (c*I*(u == i), c*J*(v == j))
                            tests += 1
                    if i == j:
                        continue
                    v = sub(R[j], R[i])
                    assert v == sub(C[i], C[j])
                    k = next(k for k, z in enumerate(v) if z % p)
                    c = v[k]
                    dl = tuple(-J*(i0 == k) for i0 in range(len(v)))
                    da, db = c*I-dot(dl, R[i]), c*J-dot(dl, C[j])
                    assert (da+dot(dl, R[i]), db+dot(dl, C[j])) == (c*I, c*J)
                    assert (da+dot(dl, R[j]), db+dot(dl, C[i])) == (c*(I-J), 0)
                    tests += 2
    assert nonunits_over_z > 0
    print("partner identities", tests, "uses of |c| > 1", nonunits_over_z)


def test_covers(rng):
    tests = edges = wrong = carries = 0
    for p, power in [(3, 2), (3, 5), (5, 3), (7, 2)]:
        n = p**power
        def random_vector():
            return (rng.randrange(n), rng.randrange(n))

        # In the quotient, the derived group lies inside the additive pV.
        def image(x):
            return mod(add(x[0], ((n//p)*x[1], 0)), n)

        def ambient(u, v):
            return mod(add(u, v, ((n//p)*det(u, v), 0)), n)

        def times(x, y):
            return (mod(add(x[0], y[0]), n), (x[1]+y[1]+det(x[0], y[0])) % p)

        def inverse(x):
            return (mod(mul(-1, x[0]), n), -x[1] % p)

        r, b = graph(p)
        for _ in range(1200):
            x = (random_vector(), rng.randrange(p))
            y = (random_vector(), rng.randrange(p))
            g = (random_vector(), rng.randrange(p))
            assert times(times(x, y), g) == times(x, times(y, g))
            assert ambient(image(x), image(y)) == image(times(x, y))
            tests += 1
            L = [random_vector(), random_vector()]
            if det(*L) % p == 0:
                continue
            d = [mod(apply_matrix(L, v), n) for v in r]
            e = [det(*L)*t % p for t in b]
            t = [rng.randrange(p) for _ in r]
            rows = [times(x, (d[i], t[i])) for i in range(5)]
            cols = [times(y, (mod(mul(-1, d[i]), n), -t[i]+2*e[i])) for i in range(5)]
            bad = [times(y, (mod(mul(-1, d[i]), n), -t[i]-2*e[i])) for i in range(5)]
            for i in range(5):
                j = (i+1) % 5
                step = times(inverse(rows[i]), rows[j])
                assert step == times(inverse(cols[j]), cols[i])
                assert mod(step[0], p) != (0, 0)
                assert times(rows[i], inverse(cols[j])) == times(rows[j], inverse(cols[i]))
                assert ambient(image(cols[j]), image(step)) == image(cols[i])
                wrong += step != times(inverse(bad[j]), bad[i])
                carries += step[0] != mod(apply_matrix(L, mod(sub(r[j], r[i]), p)), n)
                edges += 1
    assert wrong and carries
    print("cover checks", tests, "matched steps", edges, "wrong sign failures", wrong,
          "premature reduction failures", carries)


def test_toggles(rng):
    tests = 0
    for p in (3, 5, 7, 11):
        for _ in range(320):
            directions = [[rng.randrange(p) for _ in range(4)] for _ in range(4)]
            h = [rng.randrange(p) for _ in range(4)]
            def poly(z):
                return (z[0]*z[1]*z[2]*z[3]+z[0]**3*z[2]+z[1]**2+z[0]) % p
            diff = 0
            for bits in product(range(2), repeat=4):
                z = add(*(mul(a, v) for a, v in zip(bits, directions)))
                diff += (-1)**sum(bits)*(poly(add(z, h))-poly(z))
            assert diff % p == 0
            tests += 1
    print("four-toggle differences", tests)


if __name__ == "__main__":
    rng = Random(11571145)
    test_uniformity()
    test_freezing()
    test_covers(rng)
    test_toggles(rng)
