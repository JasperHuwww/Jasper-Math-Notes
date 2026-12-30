"""Exact local checks of pinned-comparison.md and both comparison obstructions."""
from collections import Counter
from itertools import product, permutations
from random import Random
from fractions import Fraction as F
from check_cyclic_subsquares import binary, bose, divisions, rectangles, slots

rng = Random(213512)


def heisenberg():
    def mul(i, j):
        return (i ^ j) ^ (((i >> 2) & (j >> 1)) & 1)
    return [[mul(i, j) for j in range(8)] for i in range(8)]


def compose(p, q):
    return tuple(p[j] for j in q)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def normalized(t):
    # Act on point masses by inverse matching permutations.
    n = len(t)
    D = range(n)
    row = divisions(t)[0]
    perm = [inverse([row[x][s] for x in D]) for s in D]
    a = [[perm[t[u][y]] for y in D] for u in D]
    return a


def gauge(t, symmetric):
    n = len(t)
    A = normalized(t)
    I = tuple(range(n))
    count = 0
    for u0, y0 in product(range(n), repeat=2):
        pins = set(I)
        for u, y in product(range(n), repeat=2):
            R = compose(inverse(A[u0][y]), compose(A[u][y],
                        compose(inverse(A[u][y0]), A[u0][y0])))
            if u == u0 or y == y0:
                assert R == I
            if symmetric:
                assert A[u][y][u] == y and R[u0] == u0
            pins &= {x for x in I if R[x] == x}
            count += 1
        assert bool(pins) == symmetric
    return count


def identities(t, samples):
    n = len(t)
    R = list(rectangles(t, divisions(t)[0], range(n), range(n)))
    A = normalized(t)
    for _ in range(samples):
        f = [[rng.choice((-1, 1)) for y in range(n)] for x in range(n)]
        gap = simple = hard = other = 0
        for rect in R:
            a, b, c, d = (f[x][y] for x, y in slots(rect))
            gap += int(a+b+c+d == 4)-int(a+b+c+d == -4)
            simple += b*c*(a+d)
            hard += a*b*d
            other += a*c*d
        assert hard == other
        assert 8*gap == 4*n*sum(map(sum, f))+simple+2*hard
        assert hard == sum(f[u][y]*f[A[u][y][v]][y]*f[u][v]
                           for u, y, v in product(range(n), repeat=3))
    return len(R)*samples


def local_odd(t):
    def L(x, y):
        return ((x >> 2) & (y >> 1)) & 1
    def signs(x, y):
        a = (-1)**((y & 1)+L(y, x))
        d = (-1)**((x & 1)+L(x, x)+L(x, y))
        return a, d, a*d
    m = Counter()
    for r in rectangles(t, divisions(t)[0], range(8), range(8)):
        a, b, _, d = (signs(x, y) for x, y in slots(r))
        assert a[1]*b[2]*d[0] == 1
        for i, j, k in product(range(3), repeat=3):
            m[i, j, k] += a[i]*b[j]*d[k]
    return Counter(F(v, 512) for v in m.values())


def binary_odd(n):
    def ch(x):
        return (-1)**((x+1) & 1)
    t = binary(n)
    cb = ad = abd = 0
    for r in rectangles(t, divisions(t)[0], range(n), range(n)):
        x, u, y, v = r
        a = ch(x)*ch(y)
        d = ch(u)*ch(v)
        c = ch(u) if u == y else 1
        cb += c
        ad += a*d
        abd += a*c*d
        assert (x == y) == (u == v)
    assert cb == abd == n**3-n*n-n
    assert ad == n**3-2*(n*n-1)
    return n**3


def support(d):
    # On a ternary fibre with pinned zero and group {1,(1 2)}, use the
    # invariant and sign projections in each position, then compare (6).
    V = list(product(range(3), repeat=d))
    F0 = {v: F(rng.choice((-1, 1))) for v in V}
    pieces = {0: F0}
    for i in range(d):
        more = {}
        for S, a in pieces.items():
            flipped = {v: a[v[:i]+((-v[i]) % 3,)+v[i+1:]] for v in V}
            for h in range(2):
                more[S+(h << i)] = {v: (a[v]+(-1)**h*flipped[v])/2 for v in V}
        pieces = more
    norm = {S: sum(x*x for x in a.values())/len(V) for S, a in pieces.items()}
    assert sum(norm.values()) == 1
    for k in range(1, d+1):
        expectation = 0
        for R in range(1 << d):
            m = Counter()
            for S, w in norm.items():
                if bin(S).count("1") >= k:
                    m[S & R] += w
            for L, w in m.items():
                assert w <= F(2, 3)**bin(L).count("1")
            # In this specific group the surviving tensor pairs are fixed.
            expectation += sum(w*w for w in m.values())
        assert expectation/(1 << d) <= F(5, 6)**k


if __name__ == "__main__":
    H = heisenberg()
    tables = [binary(3), binary(7), binary(15), bose(5),
              [[(i+j) % 4 for i in range(4)] for j in range(4)], H]
    print("base and entry checks", sum(gauge(t, t != H) for t in tables))
    print("moment checks", sum(identities(t, 12) for t in tables))
    print("noncommutative moments", local_odd(H))
    print("binary atoms", sum(binary_odd(n) for n in (3, 7, 15, 31, 63)))
    for d in range(1, 6):
        support(d)
    print("support projections through 5 coordinates passed")
