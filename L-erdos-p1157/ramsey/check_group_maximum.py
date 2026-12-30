"""Integer budget and incidence tests for group-maximum.md plus tail illustrations."""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from math import isqrt, sqrt, factorial
from random import Random


def powers(limit):
    t = [0]*(limit+1)
    for p in range(2, limit+1):
        if t[p]:
            continue
        a, e = p, 1
        while a <= limit:
            for j in range(a, limit+1, a):
                t[j] = max(t[j], e)
            a *= p
            e += 1
    return t


def budget(k, m):
    # m is the integer subgroup size M here.
    j = 3*m*(m-1)-2*k+3
    delta = max(0, -j)
    s = max(0, j//(3*m-1))
    R = (isqrt(delta)+2+int(isqrt(delta)**2 < delta)+2)//3
    assert (3*R-2)**2 >= delta and (R == 1 or (3*R-5)**2 < delta)
    v = 3*m-s+3*R
    e = m*(m-s)+3*R**2
    i = (k+3-v)//3
    assert 3*e-v >= 2*k-3 and k-i <= e
    assert v+3*i <= k+3 < v+3*i+3
    if m > 250 and s+R**2 <= m:
        assert i >= 0 and k-i >= m
    return s, R, i


def incidence(M, s, R):
    # Z/(2M) covers the index-two combinatorics even for composite M.
    inside = list(range(0, 2*M, 2))
    outside = list(range(1, 2*R, 2))
    P = {(x, y, (x+y)%(2*M)) for x, y in product(outside, repeat=2)}
    Q = {(x, (z-x)%(2*M), z) for x, z in product(outside, repeat=2)}
    T = {((z-y)%(2*M), y, z) for y, z in product(outside, repeat=2)}
    ext = P | Q | T
    assert len(ext) == 3*R**2
    assert all(sum(x % 2 for x in edge) == 2 for edge in ext)
    banned = {x for x, _, _ in T}
    omit = set(x for x in inside if x not in banned)
    assert len(omit) >= s
    omit = set(sorted(omit)[:s])
    kept = set(inside)-omit
    assert not omit & {x for x, _, _ in ext}
    edges = ext | {(x, y, (x+y)%(2*M)) for x in kept for y in inside}
    assert len(edges) == M*(M-s)+3*R**2
    assert len({(i, x) for row in edges for i, x in enumerate(row)}) == 3*M-s+3*R


def priority(a, d):
    # Equivalent product integral by beta recursion.
    return sum(Fraction(factorial(d)*factorial(i)*factorial(d+a),
                        factorial(i)*factorial(d-i)*factorial(d+a+i+1))
               for i in range(d+1))


def fringe():
    rng = Random(1157851)
    assert priority(0, 1) == Fraction(2, 3) and priority(0, 2) == Fraction(8, 15)
    assert (1-Fraction(3, 2)*priority(0, 12))**2 >= Fraction(1, 3)
    ws = {(a, d): 1-Fraction(3, 2)*priority(a, d)
          for a in range(20) for d in range(12) if a+d}
    for size in range(1, 10):
        parts = [list(range(i*size, (i+1)*size)) for i in range(3)]
        pool = [p for A, B in combinations(parts, 2) for p in product(A, B)]
        pool += list(product(*parts))
        for _ in range(32):
            rng.shuffle(pool)
            used, kept = set(), []
            for edge in pool:
                pairs = set(combinations(edge, 2))
                if not pairs & used and rng.randrange(3):
                    used.update(pairs)
                    kept.append(edge)
            a = Counter(v for e in kept if len(e)==2 for v in e)
            d = Counter(v for e in kept if len(e)==3 for v in e)
            w = {v: ws[a[v], d[v]] for v in a+d}
            assert all(0 <= z <= 1 for z in w.values())
            assert 3*len(kept) <= sum(w.values())**2 + Fraction(81, 2)*len(w)
    print("288 random outside systems and exact seed integrals OK")


def cosets():
    from check_prism_chart import symmetric, quaternion, direct
    hits = 0
    nonnormal = 0
    for g in (symmetric(3), quaternion(), direct(symmetric(3), symmetric(2))):
        n = len(g)
        inv = [row.index(0) for row in g]

        def mul(x, y):
            return frozenset(g[i][j] for i in x for j in y)

        for mask in range(1, 1 << n):
            x = frozenset(i for i in range(n) if (mask >> i) & 1)
            s = mul([inv[i] for i in x], x)
            h = mul(s, s)
            if 2*len(s) <= len(mul(h, s)):
                continue
            hits += 1
            assert 0 in h and mul(h, h) == h and {inv[i] for i in h} == h
            a = min(x)
            left = mul([a], h)
            assert x <= left
            for b in range(n):
                right = mul(h, [b])
                if right != mul([b], h):
                    nonnormal += 1
                symbols = mul(left, [b])
                for i, j in product(range(n), repeat=2):
                    assert sum((i in left, j in right, g[i][j] in symbols)) != 2
    assert nonnormal
    print("small triple products", hits, "nonnormal coset tests", nonnormal)


def run():
    cosets()
    t = powers(10000)
    assert t[72] == 3 and t[144] == 4 and t[81] == 4
    trials = 0
    for M in range(2, 3001):
        threshold = (3*M*(M-1)+3)//2
        for offset in range(-31, 32):
            k = threshold+offset
            if k < 4:
                continue
            s, R, i = budget(k, M)
            trials += 1
            if 12 <= M <= 50 and s+R**2 < M and offset in (-29, 0, 1, 20):
                incidence(M, s, R)
    print("integer windows", trials)
    # Floating estimates only, with a window wider than needed here.
    exceed = Counter()
    for k in range(10000, 110000):
        x = sqrt(2*k/3)
        best = -1e10
        for M in range(int(x)-16, int(x)+20):
            delta = max(0, 2*k-3-3*M*(M-1))
            val = t[M] - (abs(M-x)+sqrt(delta))*2/3
            if val > best:
                best = val
                opt = M
        s, R, i = budget(k, opt)
        if opt >= 250:
            assert s+R*R < opt
        for level in range(2, 10):
            exceed[level] += int(best >= level)
    print("illustrative B(k) exceedances at levels 2..9", sorted(exceed.items()))
    fringe()


if __name__ == "__main__":
    run()
