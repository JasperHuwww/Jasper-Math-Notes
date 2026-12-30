"""Isomorphisms of the signed factorizations and three diagonal words."""
from check_codex_star_factorization import cores, extend, hadamard, verify

N = range(16)
alpha = [0, 1, 7, 2, 5, 6, 3, 4]


def dot(x, y):
    return bin(x & y).count("1") % 2


def signed_table():
    vertices = [(x, 0) for x in range(8)] + [(alpha.index(w), 1) for w in range(8)]
    def entry(a, b):
        x, i = vertices[a]
        y, j = vertices[b]
        return x ^ y if i == j else 8 + (alpha[x] ^ alpha[y])
    def bit(a, d):
        x, i = vertices[a]
        if d == 0:
            return 0
        if d < 8:
            return dot(alpha[x], d) ^ i
        return dot(x, d-8) ^ (i if d == 8 else 0)
    return (tuple(tuple(entry(i, j) for j in N) for i in N),
            tuple(tuple((-1)**bit(i, d) for d in N) for i in N))


T, H = signed_table()


def transport(t, h, p, source=H):
    vertices = range(len(t))
    if len(p) == len(t):
        return p
    i = next(i for i in vertices if i not in p)
    for j in vertices:
        q = dict(p)
        queue = [(i, j)]
        for x, y in queue:
            if x in q:
                if q[x] != y:
                    break
            elif y in q.values() or any(source[x][z] != h[y][w] for z, w in q.items()):
                break
            else:
                queue.extend((T[x][z], t[y][w]) for z, w in q.items())
                q[x] = y
        else:
            r = transport(t, h, q, source)
            if r is not None:
                return r


def words():
    def apply(i, v):
        return tuple(H[i][d]*v[T[i].index(d)] for d in N)
    for triple, pair in [((1, 11, 15), (3, 4)), ((2, 10, 11), (4, 5)),
                         ((2, 11, 14), (3, 7))]:
        v = tuple(range(1, 17))
        for i in reversed(triple):
            v = apply(i, v)
        print(triple, v)
        for i in reversed(triple*2):
            v = apply(i, v)
        assert v == tuple((x+1)*(-1 if x in pair else 1) for x in N)
    masks = set()
    for a, b in ((3, 4), (4, 5), (3, 7)):
        for y in range(8):
            masks.add((1 << (a ^ y)) | (1 << (b ^ y)))
    masks.update({(1 << T[8][a]) | (1 << T[8][b]) for a in range(8) for b in range(a)
                  if ((1 << a) | (1 << b)) in masks})
    span = {0}
    for v in masks:
        span |= {w ^ v for w in span}
    assert len(span) == 16384 and 65535 in span


if __name__ == "__main__":
    verify(T, H)
    words()
    for n, count in [(2, 1), (4, 1), (8, 2), (16, 19)]:
        accepted = 0
        for core in cores(n):
            h = hadamard(n, core)
            for t in extend(h):
                source = H
                p = transport(t, h, {0: 0})
                if n == 8 and p is None:
                    source = tuple(zip(*H))
                    p = transport(t, h, {0: 0}, source)
                    print("using transposed sign matrix at order eight")
                assert p[0] == 0 and set(p.values()) == set(range(n))
                for x in range(n):
                    for y in range(n):
                        assert p[T[x][y]] == t[p[x]][p[y]]
                        assert source[x][y] == h[p[x]][p[y]]
                accepted += 1
        assert accepted == count
        print("order", n, "verified simultaneous transports", accepted)
    print("projective factor", 2**13)
