"""Exact fold checks and signed digit addition in the cyclic example."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(11571068)


def digits(x, q, d):
    return [(x // q**i) % q for i in range(d)]


def threshold(x, q, d):
    return int(2*sum(digits(x, q, d)) > d*(q-1))


def majority(values):
    while len(values) > 1:
        values = [int(sum(values[j:j+3]) >= 2) for j in range(0, len(values), 3)]
    return values[0]


def check_folds(q, l, k, number):
    n = q**l
    shifts = [0]+[q**i for i in range(l)]
    g = [threshold(x, q, l) for x in range(n)]
    assert all(not g[x] or not g[(e-1-x) % n] for e in shifts for x in range(n))
    count = 0
    best = None
    for _ in range(number):
        v = [rng.randrange(n) for _ in range(3**k)]
        F = [majority([g[(x+(-1-a if x % 2 else a)) % n] for a in v])
             for x in range(2*n)]
        # CRT parameter with coordinates x mod n and x mod 2.
        assert sum(F) <= n
        for e in shifts:
            r = e if e % 2 else e+n
            assert not any(F[x] and F[(r-x) % (2*n)] for x in range(2*n))
            count += 2*n
        # Exact variance averaged over the l sampled directions and the anchor.
        # The difference of two coin lists gives -1,0,+1 with weights 1,2,1.
        total = 0
        for a in shifts[1:]:
            step = Counter()
            for e in shifts[1:]:
                z = (e-a) % n
                z += n*(z % 2)
                step[0] += 2
                step[z] += 1
                step[-z % (2*n)] += 1
            poly = Counter({0: 1})
            for _ in range(l):
                new = Counter()
                for r, mass in poly.items():
                    for x, w in step.items():
                        new[(r+x) % (2*n)] += w*mass
                poly = new
            assert sum(poly.values()) == (4*l)**l
            for z, mass in poly.items():
                total += mass*sum(F[x] != F[(x+z) % (2*n)] for x in range(2*n))
        var = total/(4*n*l*(4*l)**l)
        score = (var, (n-sum(F))/(2*n))
        best = score if best is None else max(best, score)
    return count, best


def check_signed(l, trials):
    q = 16*l+1
    n = q**l
    cases = Counter()
    for _ in range(trials):
        anchor = rng.randrange(l)
        d = [0]*l
        for j in range(l):
            i = rng.randrange(l)
            delta = rng.randrange(2)-rng.randrange(2)
            d[i] += delta
            d[anchor] -= delta
        candidates = [i for i in range(l) if abs(d[i]) == 1]
        if not candidates:
            continue
        i = rng.choice(candidates)
        actual = sum(x*q**j for j, x in enumerate(d))
        increments = d[:]
        if i+1 < l:
            increments[i+1] += d[i]
        bounds = [(max(0, -x), min(q-1, q-1-x)) for x in increments]
        bounds[i] = (q-1, q-1) if d[i] == 1 else (0, 0)
        centre = sum(x+y for x, y in bounds)
        for t in range(1000):
            v = [rng.randint(x, y) for x, y in bounds]
            if abs(2*sum(v)-centre) <= 2*l:
                break
        else:
            raise AssertionError('No central sample')
        x = sum(a*q**j for j, a in enumerate(v))
        y = (x+actual) % n
        vv = [a+s for a, s in zip(v, increments)]
        vv[i] %= q
        assert digits(y, q, l) == vv
        assert (2*sum(v)-l*(q-1))*(2*sum(vv)-l*(q-1)) < 0
        cases[d[i], i == l-1] += 1
    return cases


if __name__ == '__main__':
    counts = Counter()
    for l in (4, 8, 16, 32, 64):
        counts.update(check_signed(l, 1000))
    print('Signed cases (sign, last digit)', dict(counts))
    for case in [(33, 2, 1, 25), (9, 3, 2, 20)]:
        print('CRT tests, best (variance, deficit) at', case, check_folds(*case))

