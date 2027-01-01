"""Exact local checks of clock-stars.md. No parameter extrapolation."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(13920101)
stats = Counter()
axes = range(3)


def bit(v, i):
    return (v >> i) & 1


def gf(a, b, q, poly):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        if a & q:
            a ^= poly
        b >>= 1
    return r


class Table:
    def __init__(self, q):
        self.q = q
        self.one = (1 << q) - 1
        poly = {2: 3, 4: 7, 8: 11, 16: 19, 32: 37, 64: 67}[q]
        m = [[gf(a, b, q, poly) for b in range(q)] for a in range(q)]
        assert all(len(set(t)) == q for t in m[1:])
        self.f = [m[m[m[y][y]][y]] for y in range(q)]

    def vertex(self):
        return (rng.randrange(self.q), rng.randrange(self.q),
                *(rng.getrandbits(self.q) for _ in axes))

    def scalar(self, D, u):
        p, w = (u+1) % 3, (u+2) % 3
        h = [None if t is None else t[0] for t in D]
        h[u] = h[p] ^ h[w]
        s = D[p][1] ^ D[w][1] ^ self.f[h[1]][h[2]]
        return h[u], s

    def colour(self, D, u):
        # Use the given pair only.
        p, w = (u+1) % 3, (u+2) % 3
        x, y = D[p], D[w]
        i, j = x[1] ^ y[0], y[1] ^ x[0] ^ y[0]
        return bit(x[2+w], j) ^ bit(y[2+p], i) ^ bit(x[2+p], i)

    def complete(self, D, u):
        p, w = (u+1) % 3, (u+2) % 3
        h, s = self.scalar(D, u)
        t = self.colour(D, u)
        i = [None]*3
        i[u], i[p], i[w] = s ^ D[p][0], D[p][1] ^ D[w][0], D[w][1] ^ h
        a = [None]*3
        a[u] = bit(D[p][2+p], i[p]) ^ bit(D[w][2+w], i[w])
        a[p] = t ^ a[u] ^ bit(D[p][2+u], i[u])
        a[w] = t ^ bit(D[w][2+w], i[w]) ^ bit(D[w][2+u], i[u])
        vec = []
        for j in axes:
            z = D[p][2+j] ^ D[w][2+j] ^ (1 << i[j])
            vec.append(z if bit(z, i[j]) == a[j] else z ^ self.one)
        r = list(D)
        r[u] = (h, s, *vec)
        return r

    def verify(self, D):
        x, y, z = D
        assert x[0] ^ y[0] ^ z[0] == 0
        assert x[1] ^ y[1] ^ z[1] == self.f[y[0]][z[0]]
        i = [D[u][1] ^ D[(u+1) % 3][0] for u in axes]
        a = [[bit(d[2+j], i[j]) for j in axes] for d in D]
        assert a[0][0] ^ a[1][1] ^ a[2][2] == 0
        c = [self.colour(D, u) for u in axes]
        assert len(set(c)) == 1
        constants = []
        for u in axes:
            p, w = (u+1) % 3, (u+2) % 3
            d = 1 ^ a[u][p] ^ a[u][w] ^ a[w][w]
            constants.append(d)
            assert x[2+u] ^ y[2+u] ^ z[2+u] == (d*self.one) ^ (1 << i[u])
        assert sum(constants) % 2 == 1 ^ c[0]
        return c[0], constants, i

    def exhaustive(self):
        V = list(product(range(self.q), range(self.q), *([range(1 << self.q)]*3)))
        degrees = [[0 for _ in V] for _ in axes]
        index = {x: j for j, x in enumerate(V)}
        for x, y in product(V, repeat=2):
            D = self.complete([x, y, None], 2)
            t, _, _ = self.verify(D)
            for u in axes:
                assert self.complete(D, u) == D
                degrees[u][index[D[u]]] += t
            stats["full principal cells"] += 1
        assert all(set(row) == {len(V)//2} for row in degrees)

    def dispersion(self):
        q = self.q
        for u in axes:
            r, l = (u+1) % 3, (u+2) % 3
            for key in product(range(q), repeat=3):
                x, y, z = key
                if x == y or y == z or (u == 1 and x == z):
                    continue
                cnt = Counter()
                for h in range(q):
                    D = [None]*3
                    D[r] = (h, 0)
                    for k, out in zip(key, (l, r, l)):
                        D[u] = (k, 0)
                        D[out] = self.scalar(D, out)
                    D[r] = (h, 0)
                    clk, s = self.scalar(D, u)
                    assert clk == x ^ y ^ z
                    cnt[s] += 1
                assert max(cnt.values()) <= (1 if u == 1 else 2)
                stats["generic clock keys"] += 1

    def pages(self, u, key, initial):
        p, w = (u+1) % 3, (u+2) % 3
        D = [None]*3
        D[p] = initial
        records = []
        for k, out in zip(key, (w, p, w)):
            D[u] = k
            D = self.complete(D, out)
            records.append(D[:])
        D[p] = initial
        D = self.complete(D, u)
        records.append(D)
        return D[u], records

    def parameters(self, records):
        d, e = [0]*3, [0]*3
        for slot in records:
            _, a, idx = self.verify(slot)
            for j in axes:
                d[j] ^= a[j]
                e[j] ^= 1 << idx[j]
        return d, e

    def pair(self, u):
        # Rejection sampling on the full law with the two colours treated symmetrically.
        for _ in range(10000):
            key = [self.vertex() for _ in axes]
            x, first = self.pages(u, key, self.vertex())
            t = self.colour(first[0], 0)
            if any(self.colour(r, 0) != t for r in first):
                continue
            y, second = self.pages(u, key, self.vertex())
            if any(self.colour(r, 0) != t for r in second):
                continue
            d, e = self.parameters(first+second)
            assert all(bin(a).count("1") <= 8 for a in e)
            stats["same-colour page pairs"] += 1
            return x, y, t, d, e
        raise AssertionError("bounded sampler exhausted")

    def moves(self, u, a, b, t, d, e, depth):
        w = (u+2) % 3
        assert a[0] == b[0] and sum(d) % 2 == 0
        for l in axes:
            assert a[2+l] ^ b[2+l] == d[l]*self.one ^ e[l]
        for j in range(12):
            p = (u+1+j % 2) % 3
            v = 3-p-u
            D = [None]*3
            D[u], D[p] = a, self.vertex()
            D = self.complete(D, v)
            c, _, i = self.verify(D)
            E = D[:]
            E[u] = b
            s, r = self.colour(E, v), self.colour(E, p)
            query = i[:]
            query[u] ^= a[1] ^ b[1]
            errors = [bit(e[l], query[l]) for l in axes]
            assert s ^ r == (a[1] != b[1]) ^ (sum(errors) % 2)
            stats["shift identities"] += 1
            if a[1] == b[1] and not any(errors):
                assert s == r == c ^ d[w]
                stats["clean equal slots"] += 1
            if a[1] != b[1] and j == 0:
                seen = set()
                for x, y in product(range(2), repeat=2):
                    V = list(D[p])
                    V[2+u] ^= (x << i[u]) ^ (y << query[u])
                    A, B = D[:], E[:]
                    A[p] = B[p] = tuple(V)
                    seen.add((self.colour(A, v), self.colour(B, v)))
                assert len(seen) == 4
                stats["independent readings"] += 1
            if s != c or c != t or not depth:
                continue
            E = self.complete(E, v)
            assert self.verify(E)[0] == c
            f, g = self.parameters([D, E])
            dd = [i ^ j for i, j in zip(d, f)]
            ee = [i ^ j for i, j in zip(e, g)]
            assert D[v][1] ^ E[v][1] == a[1] ^ b[1]
            if a[1] == b[1]:
                assert ee == e
                if not any(errors):
                    assert dd[(v+2) % 3] == 0
                    stats["good constant transfers"] += 1
            stats["transports"] += 1
            self.moves(v, D[v], E[v], t, dd, ee, depth-1)
            break


if __name__ == "__main__":
    Table(2).exhaustive()
    for q in (4, 8, 16):
        Table(q).dispersion()
    T = Table(32)
    for i in range(300):
        u = i % 3
        T.moves(u, *T.pair(u), 5)
    print(sorted(stats.items()))
