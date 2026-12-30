"""Finite checks for arm-caps.md.  No package dependencies."""
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(1157668)
counts = {}


def tick(key):
    counts[key] = counts.get(key, 0) + 1


def mean(values):
    seq = tuple(values)
    return sum(seq, F(0)) / len(seq)


def perspective(s, u):
    x = min(s, u)
    return x * (4*s-x) / (4*s+x) if s else F(0)


def test_refinement():
    """Common column laws and marked signs on binary translations."""
    for n in (2, 4, 8, 16):
        for _ in range(75):
            a = [F(rng.randrange(9), 8) for _ in range(n//2)]
            a += [-v for v in a]
            rng.shuffle(a)
            mu = [1-v for v in a]
            cap = mean(map(abs, a))
            second = mean(x*x for x in a)
            d = [mean(mu[b]*a[i ^ b] for b in range(n)) for i in range(n)]
            assert mean(d) == 0 and max(map(abs, d)) <= second <= cap
            for b in range(n):
                assert mean(abs(a[i ^ b]) for i in range(n)) == cap
            mark = [F(rng.randrange(7), 6)*v for v in mu]
            mass = mean(mark)
            best = F(0)
            for width in (1, 2, n):
                total = F(0)
                for j in range(width):
                    weights = [x if b % width == j else 0 for b, x in enumerate(mark)]
                    r = mean(weights)
                    w = [mean(weights[b]*a[i ^ b] for b in range(n)) for i in range(n)]
                    total += mean(map(abs, w))
                    for x, u in zip(d, w):
                        assert (r+u)*abs(x)+(1+x)*abs(u) >= abs(u)+r*x
                        tick("two_tilts")
                assert best <= total <= cap*mass
                best = total
                tick("refinements")
            assert best == cap*mass
            tick("common_laws")


def test_perspective():
    for _ in range(500):
        pairs = [(F(rng.randrange(11), 10), F(rng.randrange(11), 10)) for _ in range(8)]
        s, u = (mean(vals) for vals in zip(*pairs))
        assert mean(perspective(*p) for p in pairs) <= perspective(s, u)
        tick("perspective")
        c = sorted([F(rng.randrange(19), 10) for _ in range(10)], reverse=True)
        v = [10*(perspective(1, F(i+1, 10))-perspective(1, F(i, 10))) for i in range(10)]
        cost = mean(z*t for z, t in zip(c, v))
        for i in range(21):
            cap = F(i, 10)
            assert cost <= perspective(cap, mean(c)) + mean(max(z-cap, 0) for z in c)
            tick("clipping")
    for a, b in product(range(101), repeat=2):
        s, u = F(a, 100), F(b, 100)
        t = max(s, 2*u)
        price = F(3, 5)*s + perspective(s, u)
        assert price <= F(89, 90)*t
        if t and s == 2*u:
            assert price == F(89, 90)*t
            tick("equality")
        tick("comparison")
    assert 2500000 > 540**2 * F(2867, 1000)**2


def test_caps():
    for _ in range(400):
        mask = [(F(rng.randrange(7), 6), F(rng.randrange(7), 6),
                 F(rng.randrange(7), 6)) for _ in range(16)]
        t = rng.randrange(1, 10)
        m1, m2 = (
            sum(x for x, _, _ in mask), sum(y for _, y, _ in mask))
        m = (m1 + m2) / 2
        v = min(1, t/m) if m else 1
        assert max(m1*v, m2*v) <= 2*t
        lost = sum((x+y)*d/2 for x, y, d in mask)
        rem = sum(1-d for _, _, d in mask)
        assert max(m-t, 0) <= lost + max(rem-t, 0)
        tick("fibre")


if __name__ == "__main__":
    test_refinement()
    test_perspective()
    test_caps()
    print(counts)
