"""Finite diagnostics of the endpoint case and of the four-profile argument.

No linear algebra package, compactness theorem or implicit graph oracle.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations

stats = Counter()
T = Q(3, 4)
b = Q(9, 8)
z = Q(3, 8)
assert T == 4*(T-T*T) and Q(1, 3)*T+Q(2, 3)*z == Q(1, 2)
assert z+T == b and b+Q(1, 8) == Q(5, 4)
assert (b-z)/(b-T) == 2 and b+z == 2*T
p = T/2 / ((2*T)**2 + 4*T**2)
assert p == Q(1, 12)
assert 4*p == Q(1, 3) and b*b*2*p + 2*T*T*p > b/4
for r in (5, 6):
    for k in range(1, r+1):
        for size in range(1, 37):
            stats['component parameters'] += 1
            if (r-k)*Q(1, 4) < 1-Q(k, 6):
                continue
            c = Q(2*size, k)
            deg = 2*c-4
            if size == 1 or deg.denominator != 1 or deg < 1 or deg >= size:
                continue
            if c-4 < max(0, 2*deg-size) or (c-4).denominator != 1:
                continue
            assert r == 6 and c >= 4
for L in range(3, 300, 3):
    N = 3*L
    fourth = (1 + (Q(N, 6)-1)/4)/N
    if fourth >= Q(1, 16) and Q(L, 3) >= 4:
        assert L == 12 and fourth == Q(1, 16)
    stats['rank six sizes'] += 1
hh = 0
for i, j, k, l in product(range(6), repeat=4):
    h = int(i == j and k == l)+int(i == k and j == l)+int(i == l and j == k)
    hh += h*h
assert Q(hh, 48**2) == Q(1, 16)

# Every even sign flip on a four-set can be made in its own part.
cols = [v for v in product((-1, 0, 1), repeat=6) if sum(a*a for a in v) == 4]
for a, d in product(cols, repeat=2):
    if all(abs(x) == abs(y) for x, y in zip(a, d)):
        continue
    e = sum(x*y for x, y in zip(a, d))
    if e == 0:
        i = next(i for i in range(6) if a[i] and d[i])
        j = next(j for j in range(6) if a[j] and not d[j])
        e -= 2*(a[i]*d[i]+a[j]*d[j])
    assert e
    stats['different four-sets'] += 1

# Test the local flip alternatives in the projected coordinates of a triple.
for m in range(3, 7):
    for h in range(2, m+1):
        if h == 2:
            x = [1, 1]+[0]*(m-2)
            v = [-1, 1, -1]+[1]*(m-3)
            for s in (1, -1):
                assert max(abs(2*i+s*j) for i, j in zip(x, v)) == 3
        else:
            assert h-2 >= 1
        stats['projection cases'] += 1


def add(u, v, s=1):
    return tuple(x+s*y for x, y in zip(u, v))


def rep(u):
    return max(u, tuple(-x for x in u))


def sign(x):
    assert x
    return 1 if x > 0 else -1


def system(mode):
    # The four bare axes have squared length one. Work with
    # Euclidean coordinates except for the last mixed axis of squared length 1/2.
    def dot(u, v):
        return sum(x*y*(Q(1, 2) if mode == 'mixed' and i == len(u)-1 else 1)
                   for i, (x, y) in enumerate(zip(u, v)))

    if mode == 'bare':
        residuals = [()]
        xres = [()]
    if mode == 'quarter':
        residuals = [(Q(s, 2),) for s in (-1, 1)]
        xres = [(0,), (1,), (-1,)]
    if mode == 'mixed':
        residuals = [(0,), (1,), (-1,)]
        xres = residuals
    if mode == 'double':
        residuals = list(product((Q(-1, 2), Q(1, 2)), repeat=2))
        xres = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]
    X, Y, Z = {}, {}, {}
    for i, d in product(range(4), xres):
        x = tuple(int(j == i) for j in range(4))+d
        X[x] = {'bare': 4, 'quarter': 6, 'mixed': 2, 'double': 4}[mode] if not any(d) else 1
    for s, d in product(product((-1, 1), repeat=4), residuals):
        v = tuple(Q(t, 2) for t in s)+d
        side = Y if s[0]*s[1]*s[2]*s[3] == 1 else Z
        side[rep(v)] = 1/(1+2*Q(dot(d, d)))
    for side in (X, Y, Z):
        S = sum(side.values())
        for x in side:
            side[x] = Q(side[x], S)
        for i, j in product(range(len(x)), repeat=2):
            assert sum(side[u]*u[i]*u[j] for u in side) == Q(i == j, 2 if mode == 'mixed' and i == 4 else 4)
    for A, B, C in permutations((X, Y, Z)):
        for u in A:
            assert sum(2*B[v]*abs(dot(u, v)) for v in B) == 1
            for v in B:
                t = abs(dot(u, v))
                if not t:
                    continue
                w = rep(add(u, v, -sign(dot(u, v))))
                assert w in C and t < min(dot(u, u), dot(v, v))
                assert A[u]*(dot(u, u)-t) == B[v]*(dot(v, v)-t)
                stats['finite completions'] += 1
    maxdot = max(abs(dot(u, v)) for A, B in ((X, Y), (Y, Z), (Z, X))
                 for u in A for v in B)
    assert maxdot == (Q(1, 2) if mode == 'bare' else 1)
    profiles = Counter(tuple(abs(dot(u, v)) for v in list(Y)+list(Z)) for u in X)
    assert max(profiles.values()) == 4
    stats['finite systems'] += 1
    # Read the signed answers from unsigned pair arrays and class incidence.
    for A, B, C in ((X, Y, Z), (Y, Z, X), (Z, X, Y)):
        mag = {(i, j): abs(dot(i, j))
               for S, R in ((A, B), (A, C), (B, C)) for i in S for j in R}
        slots = {u: [] for u in A}
        root = {}
        for v, w in product(B, C):
            if not mag[v, w]:
                continue
            u = rep(add(v, w, -sign(dot(v, w))))
            slots[u].append((v, w))
            root[v, w] = u
        direct = {(u, l): max(abs(mag[l, v]-mag[l, w]) for v, w in slots[u])
                  for u, l in product(A, repeat=2) if u != l}
        symmetric = {(u, l): max(direct[u, l], direct[l, u]) for u, l in direct}
        for (u, l), value in symmetric.items():
            assert value == abs(dot(u, l))
            stats['same-part readings'] += 1
        for (v, w), u in root.items():
            for l in A:
                if not mag[l, v] or not mag[l, w]:
                    continue
                predict = l == u or symmetric[u, l] == mag[l, v] + mag[l, w]
                assert predict == (dot(l, v)*dot(v, w)*dot(w, l) < 0)
                stats['triangle answers'] += 1


for mode in ('bare', 'quarter', 'mixed', 'double'):
    system(mode)
# Check the algebra after dropping the signs in two-profile-gap (4).
for ai in range(6, 12):
    A = Q(ai, 12)
    for bi in range(12-ai, ai+1):
        B = Q(bi, 12)
        for D, E in product([Q(i, 12) for i in range(12-bi, 12)], repeat=2):
            for j in range(1, 12-ai):
                delta = Q(j, 12)
                if delta >= min(A, B, D, E):
                    continue
                P1 = B*(A-delta)/(D*(E+delta))
                P2 = B*(A-delta)/(E*(D+delta))
                P3 = A*(B-delta)/(E*(D+delta))
                assert (P1 == P2 == P3) == (A == B and D == E)
                stats['residual comparisons'] += 1
                if P1 == P2 == P3:
                    p = D/(8*A*B)
                    Pminus = p*B*(A+delta)/(D*(E-delta))
                    assert Pminus*2*(D-delta) == (A+delta)/(4*A) > Q(1, 4)
                    stats['nonorthogonal failures'] += 1
print(dict(stats))
