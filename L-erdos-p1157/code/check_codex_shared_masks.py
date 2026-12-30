"""Finite accounting checks for shared-masks.md, no asymptotic claims."""
from fractions import Fraction as F
from itertools import product
from random import Random


def verify_constants():
    q = F(631, 1000)
    beta = (1-q)/2
    assert (1-beta)/beta == F(1631, 369)
    assert 4*q-2 == F(524, 1000)
    assert 1-1/((1-beta)/beta-1) == 1-F(369, 1262) < F(708, 1000)
    assert (3-4*q-(2*q-1)**2)/2 > F(18, 100)
    assert F(1, 117) < F(51, 551)**2


def check_overlaps():
    count = 0
    for marks in product(range(8), repeat=5):
        d = sum(1 if i & 1 else -1 for i in marks)
        e = sum(1 if i & 2 else -1 for i in marks)
        isect = [i for i in marks if i & 3 == 0]
        good = sum(int(bool(i & 4)) for i in isect)
        error = abs(2*good-len(isect))
        corr = sum((1 if i & 1 else -1)*(1 if i & 2 else -1)
                   for i in marks)
        assert corr == 4*len(isect)-len(marks)+d+e
        assert corr >= 8*good-len(marks)+d+e-4*error
        count += 1
    return count


def check_gram():
    # Atom types (l,u) are (+1,+1) on B. Else l takes two possible
    # values and u has weighted mean zero within each group of l.
    total = 0
    for a, b, c in product(range(1, 18), repeat=3):
        if a > b:
            continue
        for ell in (F(-1), F(-1, 4), F(0), F(1, 2)):
            m = a+b+c
            beta = F(a, m)
            rows = [(a, F(1), F(1)), (b, F(1), -F(a, b)),
                    (c, ell, F(0))]
            d = -sum(w*l for w, l, u in rows)/m
            H = sum(w*l*l for w, l, u in rows)/m
            G = sum(w*u*u for w, l, u in rows)/m
            val = beta*(1+(1+d)**2/(H-d*d)+1/G)
            assert val == 1
            total += 1
    return total


def check_projection():
    # Numerical Bessel test with random orthonormal sign systems,
    # including a root-specific coordinate mask and repeated targets.
    rng = Random(13471)
    tests = 0
    for d in range(2, 7):
        n = 1 << d
        signs = [[(-1)**(bin(i & j).count("1") % 2)
                  for i in range(n)] for j in range(n)]
        for trial in range(120):
            v = [rng.uniform(-1, 1) for _ in range(n)]
            cols = rng.sample(signs, rng.randint(1, n))
            space = rng.sample(signs, rng.randint(1, n))
            squared = [sum((sum(s*t*x for s, t, x in zip(col, vec, v))/n)**2
                           for vec in space) for col in cols]
            assert sum(squared) <= len(space)+1e-8
            tests += 1
    return tests


if __name__ == "__main__":
    verify_constants()
    print("Overlap, Gram equality and projection checks",
          check_overlaps(), check_gram(), check_projection())

