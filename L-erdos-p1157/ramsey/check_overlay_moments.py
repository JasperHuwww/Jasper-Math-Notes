"""Exact brackets for overlay-moments.md and finite checks with arbitrary matchings."""
from fractions import Fraction as F
from math import isqrt
from random import Random


def bracket(x, scale=10 ** 9):
    y = isqrt(x.numerator * scale ** 2 // x.denominator)
    lo, hi = F(y, scale), F(y + 1, scale)
    assert lo * lo <= x < hi * hi
    return lo, hi


def certificate():
    (a, aa), (b, bb), (c, cc), (d, dd) = [
        bracket(F(i, 20)) for i in [30, 36, 33, 39]]
    t = F(2016, 10000)
    upper = -2 * a * (b - aa) / (1 + t) + dd * (dd - c)
    lower = (a*t + b*(1-t))**2 / (1+t) + (c*(1-t) + d*t)**2 / 2
    assert b > aa and d > cc and upper < -F(82, 1000)
    assert lower > F(230007, 100000)
    poly = lambda x: x**3+x**2-5*x+1
    assert poly(F("0.210755880959")) > 0 > poly(F("0.21075588096"))
    sep = lambda x: 7*x**2-6*x+1
    assert sep(F("0.22654091966")) > 0 > sep(F("0.22654091967"))
    assert F(3, 4)*(1-2*F("0.2265"))**4 < F("0.2265")/2
    print("derivative upper", upper, "LHS lower", lower)


def check_one_side(maps, weights, rows, cols):
    m = len(maps)
    n = len(weights)
    images = [set(d.values()) for d in maps]
    degrees = [sum(x in d for d in maps) for x in range(n)]
    other = [sum(z in im for im in images) for z in range(n)]
    lhs = sum(weights[x] * (degrees[x] + 2*other[z] - 2*m)
              for d in maps for x, z in d.items())
    err = 0
    for i, d in enumerate(maps):
        for j, e in enumerate(maps):
            for x in d.keys() & e.keys():
                if d[x] in images[j] and e[x] in images[i]:
                    err += weights[x]
    assert lhs <= err
    # (8) with its exact error term. Retain outputs of type one.
    a = [sum(x in d and cols[d[x]] for d in maps) for x in range(n)]
    b = [other[z] for z in range(n) if cols[z]]
    assert sum(a) == sum(b)
    errors = 0
    for i, d in enumerate(maps):
        for j, e in enumerate(maps):
            errors += sum(cols[d[x]] and cols[e[x]] and
                          d[x] in images[j] and e[x] in images[i]
                          for x in d.keys() & e.keys())
    lower = sum(F(sum(a[x] for x in range(n) if rows[x] == k)**2,
                  max(1, rows.count(k))) for k in (0, 1))
    upper = 2*(sum(b)*m-F(sum(b)**2, max(1, len(b))))
    assert lower <= sum(t*t for t in a) <= 2*sum(t*(m-t) for t in b)+errors <= upper+errors
    for label in [0, 1]:
        subset = [x for x in range(n) if rows[x] == label]
        # Coefficients scaled by 20. Compare the square-root bound exactly.
        c0, c1 = (39, 33) if label == 0 else (36, 30)
        counts = [0, 0]
        total = 0
        for x in subset:
            q = [0, 0]
            for d in maps:
                if x in d:
                    q[cols[d[x]]] += 1
            total += sum(q) * (c0*q[0] + c1*q[1])
            counts = [a + b for a, b in zip(counts, q)]
        a, b = counts
        residual = len(subset)*total - c0*a*a - c1*b*b
        assert residual >= 0 and residual**2 >= 4*c0*c1*a*a*b*b
    return m*m


def run():
    certificate()
    rng = Random(2601157)
    cnt = 0
    for _ in range(1500):
        n = rng.randrange(1, 21)
        maps = []
        for j in range(rng.randrange(1, 15)):
            k = rng.randrange(n+1)
            maps.append(dict(zip(rng.sample(range(n), k), rng.sample(range(n), k))))
        rows, cols = [[rng.randrange(2) for _ in range(n)] for _ in range(2)]
        weights = [rng.randrange(100) for _ in range(n)]
        cnt += check_one_side(maps, weights, rows, cols)
        cnt += check_one_side([{z:x for x,z in d.items()} for d in maps],
                              weights, cols, rows)
    print("ordered comparisons including diagonal", cnt)


if __name__ == "__main__":
    run()
