"""Cross-block arithmetic and exact matrix checks on signed examples."""
from collections import Counter
from itertools import product
from math import gcd


def cross_test():
    # Build an arbitrary intact cross block by its first row and equation (4).
    totals = Counter()
    for d, e in product(range(2, 19), repeat=2):
        g = gcd(d, e)
        for R, T in product((-1, 1), repeat=2):
            if R**(e//g) != T**(d//g):
                continue
            r = [R]+[1]*(d-1)
            t = [T]+[1]*(e-1)
            # Gauge switches allow all signs except one to be + on each cycle.
            for first in product((-1, 1), repeat=min(g, 5)):
                v = [None]*e
                for a in range(g):
                    j = a
                    v[a] = first[a] if a < len(first) else 1
                    for _ in range(e//g):
                        b = R*v[j]
                        for step in range(d):
                            b *= t[(j+step) % e]
                        j = (j+d) % e
                        assert v[j] is None or v[j] == b
                        v[j] = b
                rows = [v]
                for i in range(d):
                    rows.append([r[i]*t[j]*rows[-1][(j+1) % e] for j in range(e)])
                assert rows[-1] == rows[0]
                for k in range(1, d+1, 2):
                    if d % k:
                        continue
                    q = d//k
                    h = gcd(k, e//gcd(q, e))
                    sums = [0]*e
                    sign = 1
                    for i in range(d):
                        if i % q == 0:
                            for j in range(e):
                                sums[j] += sign * R**(i//q) * rows[i][j]
                        sign *= r[i]
                    assert min(map(abs, sums)) >= k//h
                    totals["odd divisor"] += e
                for i in range(e, d):
                    assert rows[i] == [T * x for x in rows[i-e]] if i > e else rows[i] == [
                        R * T * x for x in rows[0]]
                    totals["segment"] += e
    print("cross block column checks", totals)


def paley(p):
    residues = {i*i % p for i in range(1, p)}
    return [[1 if i == j or i == 0 or (j and (j-i) % p in residues) else -1
             for j in range(p+1)] for i in range(p+1)]


def matches(f):
    n = len(f)
    perm = []

    def step():
        i = len(perm)
        if i == n:
            yield tuple(perm)
            return
        for j in range(n):
            if j == i or j in perm:
                continue
            if all(f[i][j]*f[k][l]*f[i][l]*f[k][j] == -1 for k, l in enumerate(perm)):
                perm.append(j)
                yield from step()
                perm.pop()
    yield from step()


def decompose(perm):
    pool = set(range(len(perm)))
    cycles = []
    while pool:
        x = min(pool)
        c = []
        while x in pool:
            c.append(x)
            pool.remove(x)
            x = perm[x]
        assert c[0] == x
        cycles.append(c)
    return cycles


def check_pencil(f, perm):
    n = len(perm)
    v = [f[i][perm[i]] for i in range(n)]
    for z in (-2, 1, 3):
        K = [[f[i][j]+z*f[i][perm[j]]*v[j]-(1+z)*(i == j)
              for j in range(n)] for i in range(n)]
        for i, j in product(range(n), repeat=2):
            assert K[i][j] == -K[j][i]
            rhs = ((n-1)*(1+z*z)-2*z)*(i == j) + n*z*(
                v[i]*(perm[i] == j)+v[j]*(perm[j] == i))
            assert sum(a*b for a, b in zip(K[i], K[j])) == rhs


def exact_test():
    for prime in (3, 7, 11, 19):
        f = paley(prime)
        n = len(f)
        assert all(sum(a*b for a, b in zip(row, col)) == n*(i == j)
                   for i, row in enumerate(f) for j, col in enumerate(f))
        hist = Counter()
        for perm in matches(f):
            lengths = tuple(sorted(map(len, decompose(perm))))
            if not hist[lengths]:
                check_pencil(f, perm)
            hist[lengths] += 1
            if all(d % 2 == 0 for d in lengths):
                assert all(x % 2 == 0 for x in Counter(lengths).values())
            for d in lengths:
                for k in range(1, d+1, 2):
                    if d % k:
                        continue
                    assert sum(e*(k//gcd(k, e//gcd(e, d//k)))**2
                               for e in lengths) <= n*k
        print("Paley", n, "compatible derangements", hist, flush=True)


if __name__ == "__main__":
    cross_test()
    exact_test()
