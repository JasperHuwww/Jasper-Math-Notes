"""Separate UT4 layer-2 coordinates for a binary odd circuit of row/column faces."""

from itertools import permutations, product


def equations(vertices, slots, cases):
    n = len(vertices)
    masks = {}
    def first(i, k, row=True):
        return (vertices[i] ^ vertices[k[0][int(not row)]]) >> k[1] & 1
    def var(a, b, j, side):
        return 1 << masks.setdefault((a, b, j, side), len(masks)+1)
    def delta(i, k):
        return first(i, k) ^ first((i+1) % n, k)
    def label(i, k):
        return first((i+1) % n, k) ^ first(i, k, False)
    cache = {}
    def pair(a, b, side):
        key = (a, b, side)
        if key in cache:
            return cache[key]
        rows = {a[0][0], b[0][0]}
        cols = {a[0][1], b[0][1]}
        h = [0]
        for i in range(n):
            h.append(h[-1] ^ label(i, a)*delta(i, b))
        assert not h.pop()
        pin = rows & cols
        base = h[min(pin)] if pin else var(a, b, -1, side)
        assert all(h[i] == base for i in pin)
        A = [0 if i in rows else base ^ h[i] if i in cols else var(a, b, i, side)
             for i in range(n)]
        B = [x ^ base ^ h[i] for i, x in enumerate(A)]
        cache[key] = A, B
        return A, B

    for a, b, c in cases:
        faces = (a[0], b[0], c[0])
        hits = {i for i, j in faces} & {j for i, j in faces}
        X, Y = pair(a, b, 13)
        U, _ = pair(b, c, 24)
        h = [0]
        for i in range(n):
            j = (i+1) % n
            h.append(h[-1] ^ label(i, a)*(U[j] ^ U[i]) ^
                     delta(i, c)*(X[j] ^ Y[i] ^ label(i, a)*first(j, b)))
        for j in sorted(hits)[1:]:
            yield (a, b, c, min(hits), j), h[min(hits)] ^ h[j]
        yield (a, b, c, 0, n), h[n]


def instances(slots, rank):
    for faces in permutations(slots, 3):
        for bits in product(range(rank), repeat=3):
            yield tuple(zip(faces, bits))


def reduce_system(vertices, slots, rank=3, track=False):
    pivots = {}
    names = []
    for key, row in equations(vertices, slots, instances(slots, rank)):
        if not row:
            continue
        if track:
            names.append(key)
            used = {len(names)-1}
        else:
            used = None
        while row > 1:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = (row, used)
                break
            v, w = pivots[i]
            row ^= v
            if track:
                used ^= w
        if row == 1:
            return False, [names[i] for i in sorted(used)] if track else key
    return True, len(pivots)


def shrink(vertices, slots, rank):
    for f in slots[:]:
        try_slots = [g for g in slots if f != g]
        if not reduce_system(vertices, try_slots, rank)[0]:
            slots = try_slots
    return slots


if __name__ == "__main__":
    v = [0, 2, 1, 5, 3, 6, 7]
    s = [(0, 0)]+[(i, (i+1) % 7) for i in range(7)]+[((i+1) % 7, i) for i in range(7)]
    ok, detail = reduce_system(v, s)
    print(ok, detail, flush=True)
    if not ok:
        small = shrink(v, s, 3)
        print(small, flush=True)
        proof = reduce_system(v, small, track=True)[1]
        print(len(proof))
        for eq in proof:
            print(eq)
