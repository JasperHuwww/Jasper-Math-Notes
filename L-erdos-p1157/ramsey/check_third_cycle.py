"""Independent finite tests for three-face obstruction and the long circuit."""

from itertools import combinations, product
from random import Random
from collections import Counter
from cycle_freebits import reduce, system

stats = Counter()
rng = Random(11571030)


def bit(x):
    return bin(x).count("1") % 2


def vertices(rows):
    x = 1
    v = []
    while x and x ^ 1 not in v:
        v.append(x ^ 1)
        x = sum(bit(x & a) << i for i, a in enumerate(rows))
    assert len(v) == 2**len(rows)-1 and x == 1
    return v


def certificate():
    v = [0, 2, 1, 5, 3, 6, 7]
    s = [((3, 4), 0, 1), ((4, 3), 0, 1), ((0, 0), 1, 2),
         ((4, 3), 2, 6), ((3, 4), 2, 6)]
    for j in range(5):
        assert reduce(v, s[:j]+s[j+1:])[0]
    ok, proof = reduce(v, s)
    assert not ok
    stats["XOR rows"] = len(proof)
    raw = dict(system(v, s))
    c = 0
    for row in proof:
        c ^= raw[row]
    assert c == 1
    for mask, w in zip((1, 2, 6), ("0100111", "1101001", "1110100")):
        assert "".join(str(bit((a ^ b) & mask)) for a, b in zip(v, v[1:]+[0])) == w


def check(rows):
    v = vertices(rows)
    n = len(v)
    e = [x ^ y for x, y in zip(v, v[1:]+[0])]
    assert sorted(e) == list(range(1, n+1))
    u = [sum(bit(x & z) << i for i, x in enumerate(e)) for z in range(n+1)]
    assert not any(bit(x & y) for x in u for y in u)
    assert not any(x | y == (1 << n)-1-(1 << k)
                   for k in range(n) for x in u for y in u)
    shifts = [tuple((x >> i) & 1 for i in range(len(rows))) for x in v]
    pairs = list(zip(shifts, shifts[1:]+shifts[:1]))
    for d in (1, 2, 3):
        for J in combinations(range(2*len(rows)), d):
            left = [tuple((x+y)[i] for i in J) for x, y in pairs]
            right = [tuple((y+x)[i] for i in J) for x, y in pairs]
            assert Counter(left) == Counter(right)
            stats["reversal tests"] += 1
    corners = [(0, 0)]
    for i in range(n):
        corners.extend([(i, (i+1) % n), ((i+1) % n, i)])
    def diff(i, j):
        return tuple(a-b for a, b in zip(shifts[i], shifts[j]))
    for (i, j), (k, l) in combinations(corners, 2):
        a, b = diff(i, k), diff(l, j)
        if i == k or j == l:
            assert any(a) or any(b)
        elif i == l and j == k:
            assert a == b and any(a)
        else:
            assert any(abs(a[s]*b[t]-a[t]*b[s]) == 1
                       for s, t in combinations(range(len(rows)), 2))
        stats["pairs"] += 1
    return v


def matrices(q, v):
    def mul(a, b):
        i, j, k, l, m, n = a
        u, w, x, y, z, t = b
        return ((i+u) % q, (j+w) % q, (k+x) % q, (l+y+i*w) % q,
                (m+z+j*x) % q, (n+t+i*z+l*x) % q)

    def inv(a):
        i, j, k, l, m, n = a
        return (-i % q, -j % q, -k % q, (i*j-l) % q, (j*k-m) % q,
                (i*m+l*k-i*j*k-n) % q)
    unit = (0,)*6
    draw = lambda: tuple(rng.choices(range(q), k=6))
    for _ in range(400):
        g = [draw() for i in range(5)]
        r = []
        for mask in v:
            a = unit
            for j, b in enumerate(g):
                if mask >> j & 1:
                    a = mul(a, b)
            r.append(a)
        c = unit
        for a, b in zip(r, r[1:]+[r[0]]):
            step = mul(inv(a), b)
            next_c = mul(c, inv(step))
            assert mul(a, inv(next_c)) == mul(b, inv(c))
            c = next_c
            stats["matched edges"] += 1
        assert c == unit
        stats["closures"] += 1


if __name__ == "__main__":
    certificate()
    v = check([23, 15, 25, 28, 26])
    for q in (2, 3, 4, 5, 8, 9):
        matrices(q, v)
    print(v)
    print(dict(stats))
