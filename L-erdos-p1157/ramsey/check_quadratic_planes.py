"""Exact checks for quadratic-planes.md on symmetric binary matrix spaces."""

from collections import defaultdict, Counter
from fractions import Fraction as R
from itertools import combinations
from random import Random


def bit(x):
    return bin(x).count("1") & 1


def sign(x):
    return 1-2*bit(x)


def constants():
    assert R(37, 24)/(1-R(1, 9)) == R(111, 64) < 3*R(125, 216)
    for p in (R(7, 25), R(1, 3)):
        a = 1/p - R(54, 125)
        l = p + p*p/(2*(1-p/3)) + R(125, 216)
        j = R(125, 216)*p*(5*p-1)
        assert 4*a*j-l*l > R(1, 2500)
        assert R(625, 54)+1-10*p > 8
        assert l < 1 and 1+p/(1-p/3)+p*p/(6*(1-p/3)**2) < R(3, 2)
        print("p, margin", p, 4*a*j-l*l)


def planes(m):
    n = 2**m
    lin = [sum(bit(i & j) << j for j in range(n)) for i in range(n)]
    planes = {lin[i] | lin[j]: frozenset([i, j, i ^ j])
              for i, j in combinations(range(1, n), 2)}
    assert len(planes) == (n-1)*(n-2)//6
    mcount = Counter()
    seen = {}
    for a, b in combinations(planes, 2):
        l = planes[a] & planes[b]
        t = a ^ b
        assert n-2*bin(t).count("1") == n//(2 if l else 4)
        assert seen.setdefault(t, l) == l
        mcount[t] += 1
    assert all(c == (n//4-1 if seen[t] else 1) for t, c in mcount.items())
    print("dimension, planes, unordered multiplicities", m, len(planes),
          dict(Counter(mcount.values())))


def walsh(f):
    a = list(f)
    h = 1
    while h < len(a):
        for i in range(0, len(a), 2*h):
            for j in range(i, i+h):
                a[j], a[j+h] = a[j]+a[j+h], a[j]-a[j+h]
        h *= 2
    return a


def families(m, count):
    rng = Random(11571018+m)
    n = 2**m
    terms = [2**i | 2**j for i in range(m) for j in range(i, m)]
    N = 2**len(terms)
    steps = [sum((int(t & k == k) << j) for j, k in enumerate(terms))
             for t in range(n)]
    eigen = walsh([int(x in steps) for x in range(N)])
    ll = range(1, n)
    diag = [sum(bit(x & t) << i for i, t in enumerate(terms) if not t & (t-1))
            for x in range(n)]
    form = {}
    for i, j in combinations(ll, 2):
        # Recover multilinear coefficients from the values on singletons and pairs.
        fn = lambda x: bit(x & i) | bit(x & j)
        q = sum((fn(t) ^ (bit(t & diag0(i, j, m)) if t & (t-1) else 0)) << k
                for k, t in enumerate(terms))
        form[q] = {i, j, i ^ j}
    assert set(form) == {i for i in range(N) if 2*eigen[i] == -n}
    groups = {}
    for l in ll:
        fibres = defaultdict(list)
        for x in range(N):
            # diag X + X l
            key = 0
            for j, t in enumerate(terms):
                if x >> j & 1:
                    if not t & (t-1):
                        key ^= t & ~l
                    else:
                        for k in (t & -t, t ^ (t & -t)):
                            if l & k:
                                key ^= t ^ k
            fibres[key].append(x)
        assert len(fibres) == n//2
        groups[l] = fibres

    order = list(range(N))
    for _ in range(count):
        rng.shuffle(order)
        f = [0]*N
        for x in order:
            f[x] = int(all(not f[x ^ y] for y in steps[1:]))
        h = walsh(f)
        u, w, b = [sum(a*a for a, e in zip(h, eigen) if 4*e == k*n)
                   for k in (-2, 2, 1)]
        assert 3*w+2*b <= u-h[0]*(5*h[0]-N)+4*h[0]*N//n
        F = walsh([a if i in form else 0 for i, a in enumerate(h)])
        B = [0]*N
        variance = 0
        for l in ll:
            part = [a if i in form and l in form[i] else 0 for i, a in enumerate(h)]
            ul = sum(a*a for a in part)
            Fl = walsh(part)
            for cell in groups[l].values():
                r = N*sum(f[x] for x in cell)//len(cell)
                c = N*sum(f[x]*sign(x & diag[l]) for x in cell)//len(cell)
                assert abs(c) <= r <= N//2
                variance += len(cell)*(r-h[0])**2
                for x in cell:
                    assert Fl[x] == sign(x & diag[l])*(c-h[diag[l]])
                    B[x] += Fl[x]**2-ul
        assert variance <= N*w
        C = [F[x]**2-u-B[x] for x in range(N)]
        assert sum(a*a for a in C) <= 2*N*u*u
        assert all(not a or 2*e == n for a, e in zip(walsh(B), eigen))
        assert all(not a or 4*e == n for a, e in zip(walsh(C), eigen))
    print("dimension, families, line-point checks", m, count, count*N*(n-1))


def diag0(i, j, m):
    return sum((bit(i & (1 << k)) | bit(j & (1 << k))) << k for k in range(m))


if __name__ == "__main__":
    constants()
    for m in range(2, 7):
        planes(m)
    for m, count in [(2, 8), (3, 32), (4, 32), (5, 1)]:
        families(m, count)
