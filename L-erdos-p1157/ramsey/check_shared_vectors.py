"""Finite component tests for shared-vectors.md on GF(16), both variants."""
from collections import Counter
from itertools import product
from random import Random

q, m = 16, 17
rng = Random(13890101)
stats = Counter()


def gf(a, b):
    v = 0
    while b:
        if b & 1:
            v ^= a
        a <<= 1
        if a & q:
            a ^= {16: 0b10011, 32: 0b100101}[q]
        b >>= 1
    return v


def set_field(size):
    global q, m, times, inverse
    q, m = size, size+1
    times = [[gf(a, b) for b in range(q)] for a in range(q)]
    inverse = next(b for b in range(q) if times[2][b] == 1)
    assert all(len(set(t)) == q for t in times[1:])


set_field(16)


def scale(a, v):
    return times[a][v % q] + q*times[a][v // q]


def other(u):
    return (u+1) % 3, (u+2) % 3


def proj(tag, line):
    x, y = tag % q, tag // q
    return x if line == q else y ^ times[line][x]


def lift(x, line):
    return q*x if line == q else x + q*times[line][x]


def lines_test():
    for line in range(m):
        assert {lift(x, line) for x in range(q)} == {
            z for z in range(q*q) if not proj(z, line)}
    for d in range(1, q*q):
        assert sum(not proj(d, line) for line in range(m)) == 1
        stats["line differences"] += 1


class Table:
    def __init__(self, plane):
        self.plane = plane
        self.alphabet = q*q if plane else q

    def vertex(self):
        return [rng.randrange(m), rng.randrange(q),
                [rng.randrange(self.alphabet) for _ in range(3*m)],
                [rng.randrange(1 << q) for _ in range(3)]]

    def project(self, u, tag, base):
        return proj(tag, base[(u+1) % 3]) if self.plane else tag

    def offset(self, u, slots, base):
        if not self.plane:
            return 0
        v, w = other(u)
        a = self.project(v, slots[v], base) ^ self.project(w, slots[w], base)
        return lift(a, base[v])

    def complete(self, data, out):
        D = list(data)
        u, v = other(out)
        x, y = D[u], D[v]
        tags = [a ^ b for a, b in zip(x[2], y[2])]
        vectors = [a ^ b for a, b in zip(x[3], y[3])]
        D[out] = [(-x[0]-y[0]) % m, x[1] ^ y[1], tags, vectors]
        base = [d[0] for d in D]
        pos = [m*i+base[i] for i in range(3)]
        slots = [D[i][2][pos[i]] for i in range(3)]
        p = pos[out]
        slots[out] = y[2][p] ^ scale(2, x[2][p]) ^ self.offset(out, slots, base)
        tags[p] = slots[out]
        for i in (u, v):
            first, last = other(i)
            val = slots[i] ^ self.offset(i, slots, base)
            if out == first:
                tags[pos[i]] = scale(inverse, val ^ D[last][2][pos[i]])
            else:
                tags[pos[i]] = val ^ scale(2, D[first][2][pos[i]])
        for i in range(3):
            index = self.project(i, slots[i], base) ^ D[(i+1) % 3][1]
            vectors[i] ^= 1 << index
        return D

    def verify(self, D):
        base = [v[0] for v in D]
        assert sum(base) % m == 0 and D[0][1] ^ D[1][1] == D[2][1]
        pos = [m*i+base[i] for i in range(3)]
        tags = [D[i][2][pos[i]] for i in range(3)]
        residual = [x ^ y ^ z for x, y, z in zip(*(d[2] for d in D))]
        indices = []
        colour = 0
        for i in range(3):
            p, w = other(i)
            r, t = D[p][2][pos[i]], D[w][2][pos[i]]
            assert t == tags[i] ^ scale(2, r) ^ self.offset(i, tags, base)
            residual[pos[i]] = 0
            j = self.project(i, tags[i], base) ^ D[p][1]
            assert j == self.project(i, t ^ scale(2, r), base) ^ D[p][1]
            assert j == self.project(i, tags[i], base) ^ D[i][1] ^ D[w][1]
            c, a, b = [D[l][3][i] for l in (i, p, w)]
            assert a ^ b ^ c == 1 << j
            colour ^= (a >> j) & 1
            indices.append(j)
        assert not any(residual)
        return colour, indices

    def page(self, key, u, start):
        p, w = other(u)
        D = [None]*3
        D[p] = start
        for k, out in zip(key, (w, p, w)):
            D[u] = k
            D = self.complete(D, out)
        D[p] = start
        return self.complete(D, u)[u]

    def pair(self, u):
        key = [self.vertex() for _ in range(3)]
        a, b = self.page(key, u, self.vertex()), self.page(key, u, self.vertex())
        assert a[:2] == b[:2]
        for i in range(3):
            assert sum(a[2][j] != b[2][j] for j in range(i*m, (i+1)*m)) <= 4
            assert bin(a[3][i] ^ b[3][i]).count("1") <= 8
        stats["page pairs"] += 1
        if a[0] not in {x[0] for x in key} and stats["generic fibres"] < self.target:
            v = self.vertex()
            ix = u*m+a[0]
            vals = set()
            for h in range(self.alphabet):
                v[2][ix] = h
                vals.add(self.page(key, u, v)[2][ix])
            assert len(vals) == self.alphabet
            stats["generic fibres"] += 1
        return a, b

    def step(self, u, v, a, b):
        p = 3-u-v
        fresh = self.vertex()
        D = [None]*3
        D[u], D[p] = a, fresh
        D = self.complete(D, v)
        colour, idx = self.verify(D)
        base = [x[0] for x in D]
        pos = [i*m+base[i] for i in range(3)]
        d = a[2][pos[u]] ^ b[2][pos[u]]
        h = self.project(u, d, base)
        assert self.complete(D, u)[u] == a and self.complete(D, p)[p] == fresh
        stats["inversions"] += 2
        D[u] = b
        E = self.complete(D, v)
        F = self.complete(D, p)
        c1, i1 = self.verify(E)
        c2, i2 = self.verify(F)
        assert i1[u] == i2[u] == idx[u] ^ h
        if all(a[2][pos[l]] == b[2][pos[l]] for l in (v, p)):
            assert all(i1[l] == i2[l] == idx[l] for l in (v, p))
            assert E[v][2][pos[v]] ^ D[v][2][pos[v]] == (
                lift(h, base[(v+1) % 3]) if self.plane else 0)
            stats["clean steps"] += 1
            if all(not ((a[3][i] ^ b[3][i]) & (1 << i1[i])) for i in range(3)):
                if h:
                    assert c1 != c2
                    stats["opposite"] += 1
                else:
                    assert colour == c1 == c2
                    stats["coincident"] += 1
            if not d:
                assert all(a[3][i] ^ b[3][i] == D[v][3][i] ^ E[v][3][i] for i in range(3))
                assert all(x ^ y == w ^ z for x, y, w, z in zip(a[2], b[2], D[v][2], E[v][2]))
                stats["stationary supports"] += 1
            if h and stats["two-bit orbits"] < self.goal:
                seen = set()
                for r, s in product(range(2), repeat=2):
                    xx = (r << idx[u]) ^ (s << i1[u])
                    fresh[3][u] ^= xx
                    D[u] = a
                    l = self.verify(self.complete(D, v))[0]
                    D[u] = b
                    o = self.verify(self.complete(D, v))[0]
                    seen.add((l, o))
                    fresh[3][u] ^= xx
                assert len(seen) == 4
                stats["two-bit orbits"] += 1
        return D[v], E[v]

    def test(self):
        self.target = stats["generic fibres"] + 20
        self.goal = stats["two-bit orbits"] + 120
        for n in range(600):
            u = n % 3
            a, b = self.pair(u)
            for _ in range(5):
                v = rng.choice(other(u))
                a, b = self.step(u, v, a, b)
                u = v
        assert stats["generic fibres"] == self.target and stats["two-bit orbits"] == self.goal


if __name__ == "__main__":
    lines_test()
    for flag in (False, True):
        Table(flag).test()
    print(sorted(stats.items()))
