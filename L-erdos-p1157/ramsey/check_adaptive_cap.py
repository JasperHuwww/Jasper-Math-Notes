"""Independent finite tests for adaptive-cap and majority-interchange."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

G = [(a, 0, 0, b) for a, b in product((1, -1), repeat=2)]
G += [(0, a, b, 0) for a, b in product((1, -1), repeat=2)]


def mul(x, y):
    return tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2))
                 for i, j in product(range(2), repeat=2))


def inv(x):
    return x[0], x[2], x[1], x[3]


def sign(x, y):
    return x[0]*(y[1]+y[3])-x[1]*(y[0]+y[2])


def single_factor():
    counts = Counter()
    for x, y in product(G, repeat=2):
        assert sum(sign(mul(x, t), mul(y, inv(t))) for t in G) == -4*sign(x, y)
        for t in G:
            counts[(sign(x, y), sign(mul(x, t), y),
                    sign(x, mul(y, t)), sign(mul(x, t), mul(y, t)))] += 1
    for exps in product(range(2), repeat=4):
        moment = 0
        for atom, count in counts.items():
            term = count
            for x, k in zip(atom, exps):
                term *= x**k
            moment += term
        expected = {(0, 0, 0, 0): 512, (0, 1, 1, 0): -256,
                    (1, 1, 1, 1): 256}.get(exps, 0)
        assert moment == expected
    return counts


def stats(counts):
    sums = Counter({(0, 0, 0, 0): 1})
    for n in range(1, 14):
        new = Counter()
        for x, k in sums.items():
            for y, l in counts.items():
                new[tuple(a+b for a, b in zip(x, y))] += k*l
        sums = new
        if n % 2 == 0:
            continue
        evens = mono = 0
        for x, k in sums.items():
            pos = sum(a > 0 for a in x)
            evens += k*(pos % 2 == 0)
            mono += k*(pos in (0, 4))
        gamma = Fraction(comb(n-1, n//2), 2**(n-1))
        four = Fraction(2*evens, 512**n)-1
        assert Fraction(1, 2) <= n*gamma**2 <= 1
        assert 0 <= four <= gamma**2
        assert mono*16 >= 512**n
        print(n, "W2", n*gamma**2, "fourfold", four, "mono", Fraction(mono, 512**n))


def cap_tests():
    r = Fraction(2, 3) - Fraction(1, 40000)
    assert (Fraction(205, 10000) - Fraction(3, 20000))**2 > Fraction(33, 80000)
    assert 31*Fraction(205, 10000) < r
    for k, l in product(range(3), repeat=2):
        if k == l == 2:
            continue
        loss = 2*k-2*(k == 2)-k*l
        assert loss >= 0
        assert (k+l not in (0, 3)) <= 2*loss+l-2*(k == 1)-(k == 2)

    # Coefficients of a formal cell in each identity, so arbitrary coincidences
    # of entries are allowed. Indices run from zero.
    def square(i, j):
        return sum(f[x, y] for x in (i, j) for y in (i, j))

    def diff(a, b, c, d):
        return f[a, c]-f[a, d]-f[b, c]+f[b, d]

    for cell in product(range(4), repeat=2):
        f = Counter({cell: 1})
        assert (diff(0, 1, 0, 2)+diff(0, 2, 0, 1)-4*f[0, 0]
                == square(1, 2)-square(0, 1)-square(0, 2))
        assert (diff(0, 1, 2, 3)+diff(2, 3, 0, 1)
                == square(0, 2)-square(0, 3)-square(1, 2)+square(1, 3))

    def reduced(word):
        stack = []
        for v in word:
            if stack and stack[-1] == -v:
                stack.pop()
            else:
                stack.append(v)
        return stack

    h = [3, 2, 1]
    t = [[1]+h, [-1, -2, -3, 2], [3]+h, [-1, -2, -3], [-3], [-2], [-1]]
    assert not reduced(sum(t, [])) and not reduced(sum(t[::-1], []))
    steps = [[4], [5], [-4, 5]]
    for i, w in enumerate(t):
        a, b = (4, 5) if i % 2 == 0 else (5, 4)
        steps.extend([w, w+[b], [-a]+w, [-a]+w+[b]])
    assert len(steps) == 31
    for w in steps:
        assert 1 in Counter(map(abs, reduced(w))).values()
    print("cap: 8 local tests, 32 coefficient tests, 31 private steps, exact constants")


if __name__ == "__main__":
    cap_tests()
    stats(single_factor())
