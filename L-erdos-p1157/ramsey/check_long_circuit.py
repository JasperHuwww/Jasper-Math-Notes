"""Integer audit of the loop terms in long-circuit.md. Seed 11571032."""
from collections import Counter
from itertools import product, combinations
from random import Random
from check_third_cycle import vertices

rng = Random(11571032)
stats = Counter()
masks = [13, 3, 7, 15, 4, 9, 14, 6, 11, 10, 1, 12, 8, 5, 2]
bits = vertices([23, 15, 25, 28, 26])
n = 31*15


def vec(x, k):
    return [x >> i & 1 for i in range(k)]


def det(A):
    if not A:
        return 1
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in A[1:]])
               for i, x in enumerate(A[0]) if x)


def diff(v):
    return [y-x for x, y in zip(v, v[1:])]


def sums(v):
    return [y+x for x, y in zip(v, v[1:])]


def prefix(v):
    out = [0]
    for a in v:
        out.append(out[-1]+a)
    return out


def draw():
    w = rng.choices(range(-7, 8), k=20)
    return [sum(c*a*b for c, (a, b) in zip(w, product(vec(i, 4), vec(j, 5))))
            for i in masks for j in bits]+[0]


def basic():
    assert sorted(masks) == list(range(1, 16))
    for block in (masks[:4], masks[-4:]):
        assert abs(det([vec(x, 4) for x in block])) == 1
    assert abs(det([[a-b for a, b in zip(vec(bits[j+1], 5), vec(bits[j-1], 5))]
                    for j in range(1, 6)])) == 1
    for i, j, k in product(range(4), repeat=3):
        assert sum((-1)**h*(x >> i & 1)*(x >> j & 1)*(x >> k & 1)
                   for h, x in enumerate(masks)) == 0
    z = [sum((a*b) << q for q, (a, b) in enumerate(product(vec(i, 4), vec(j, 5))))
         for i in masks for j in bits]+[0]
    assert len({x ^ y for x, y in zip(z, z[1:])} | {0}) == n+1
    for i, j in combinations(range(len(masks)), 2):
        left = set(masks)-{masks[i], masks[j]}
        for k in range(4):
            assert 1 << k in left or any(x ^ (1 << k) in left for x in left)
    stats["projected edges"] += n


class Pair:
    def __init__(self, a, b):
        self.a = a
        self.b = b
        self.l = sums(a)
        self.d = diff(b)
        self.S = prefix(x*y for x, y in zip(self.l, self.d))
        self.Alt = prefix((-1)**i*x for i, x in enumerate(self.l))
        assert not self.S[-1]

    def h(self, v, s, t):
        return self.S[v]-(self.a[s]+self.a[t])*self.b[v]

    def J(self, i, s):
        # Direct integral coefficients expanding the prefix and suffix
        # of the alternating moment in columns l[i]-l[i-1].
        if i == s:
            return 0
        low, high = min(i, s), max(i, s)
        sign = (-1)**s if i < s else (-1)**(s+1)
        return sign*((self.Alt[high]-self.Alt[low])*self.b[i] -
                     (high-low)%2*(-1)**low*self.S[i])

    def full(self, s):
        return [self.J(i, s) for i in range(n+1)]

    def P(self, c):
        lc = sums(c)
        c0 = prefix(x*y for x, y in zip(lc, self.d))
        c1 = prefix(x*y*z for x, y, z in zip(lc, self.d, self.l))
        assert not c0[-1] and not c1[-1]
        P = [0]
        for j in range(n):
            M = c1[j]-self.l[j]*c0[j]-lc[j]*self.S[j]+self.l[j]*lc[j]*self.b[j]
            P.append(-M-P[-1])
        assert P[-1] == 0
        return P


def check_pins(a, b, c):
    z, rev = Pair(a, b), Pair(a[::-1], b[::-1])
    K = [0]+diff(sums(c))+[0]
    P = z.P(c)
    assert P == rev.P(c[::-1])[::-1]
    for s in range(n+1):
        S = z.full(s)
        assert not S[0] and not S[-1] and not S[s]
        for t in [i for i in (s-1,s+1) if 0 <= i <= n]:
            assert S[t] == z.h(t, s, t), (s,t,S[t],z.h(t,s,t),z.h(s,s,t))
        assert all(S[j] == rev.J(n-j, n-s) for j in range(n+1))
        assert sum(x*y for x, y in zip(K[:s], S[:s])) == P[s]
        assert sum(x*y for x, y in zip(K, S)) == 0
        stats["pinned motions"] += 1


def triples(a, b, c):
    da, db, dc = diff(a), diff(b), diff(c)
    la, lc = sums(a), sums(c)
    za, zc = Pair(a, b), Pair(c, b)
    P = za.P(c)
    assert P == zc.P(a)
    for v in range(1, n//2+1):
        for de, df in product((-1, 1), repeat=2):
            # e leaves v for v+de. f enters v from v+df.
            te, sf = v+de, v+df
            e, f = a[v]+a[te], c[v]+c[sf]
            Je = [za.J(i, v) for i in range(v+1)]
            Jf = [zc.J(i, sf) for i in range(v+1)]
            L = [(c[i]-c[sf])*b[i]-Jf[i] for i in range(v+1)]
            H = prefix((x-e)*y for x, y in zip(la[:v], db[:v]))
            mid = sum((la[i]-e)*(L[i+1]-L[i]) +
                      (Je[i+1]+Je[i]-H[i]-(la[i]-e)*b[i+1])*dc[i]
                      for i in range(v))
            assert mid == 0
            G = prefix((x-e)*y for x, y in zip(la[:v], dc[:v]))
            G = [x-G[-1] for x in G]
            Z = rng.choices(range(-5, 6), k=v+1)
            Z[v] = 0
            if te < v:
                Z[te] = G[te]
            if sf < v:
                Z[sf] = 0
            def last(U):
                return sum((la[i]-e)*(Jf[i+1]-Jf[i]) +
                           (U[i+1]+U[i]-G[i]-(la[i]-e)*(c[i+1]-c[sf]))*db[i]
                           for i in range(v))

            # Expand P_sf into its individual coefficients of the loop increments.
            dcoef = [0]*(v+1)
            y0, y1, y2, y3 = 0, 0, 0, 0
            for i in range(sf-1, -1, -1):
                dcoef[i] = y0*la[i]*lc[i]-y1*lc[i]-y2*la[i]+y3
                sign = (-1)**(sf-i)
                y0 += sign
                y1 += sign*la[i]
                y2 += sign*lc[i]
                y3 += sign*la[i]*lc[i]
            assert sum(x*y for x, y in zip(dcoef, db)) == P[sf]
            coeff = [Z[i+1]+Z[i]-G[i]-(la[i]-e)*(c[i+1]-c[sf])+
                     (a[v]+a[sf]-e)*(lc[i]-f)-dcoef[i] for i in range(v)]
            assert sum(x*y for x, y in zip(coeff, db)) == last(Z)
            if te < v or sf < v:
                assert coeff[-1] == 0
            q = [0]*(v+1)
            for i in range(v-1, -1, -1):
                q[i] = -coeff[i]-q[i+1]
            assert all(q[j] == 0 for j in (te, sf, v) if j <= v)
            assert last([x+y for x, y in zip(Z, q)]) == 0
            stats["triples"] += 1


if __name__ == "__main__":
    basic()
    for _ in range(2):
        a, b, c = draw(), draw(), draw()
        check_pins(a, b, c)
        triples(a, b, c)
        triples(a[::-1], b[::-1], c[::-1])
    print(dict(stats))
