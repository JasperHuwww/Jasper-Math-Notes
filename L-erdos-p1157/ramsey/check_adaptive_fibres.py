"""Finite checks for primitive-steps and adaptive-fibres. Python 3.9+."""

from collections import Counter
from itertools import product
from random import Random

rng = Random(11571009)


def check_faces():
    slots = list(product(range(2), repeat=2))
    triples = cells = 0
    for n in (1, 2, 3, 4, 5, 6, 8, 9):
        faces = {}
        for point in product(range(n), repeat=4):
            w, x, y, z = point
            a, c, h = (-y-z) % n, (-x-z) % n, sum(point) % n
            key = a, c, h
            sample = faces.setdefault(key, [set() for _ in slots])
            for i, (r, s) in enumerate(slots):
                sample[i].add(point[:i] + point[i+1:])
        assert len(faces) == n**3
        by_cell = {}
        for (a, c, h), sample in faces.items():
            for i, (r, s) in enumerate(slots):
                key = i, (a+r*h) % n, (c+s*h) % n
                assert len(sample[i]) == n
                assert by_cell.setdefault(key, sample[i]) == sample[i]
            triples += 1
        assert len(by_cell) == 4*n*n
        cells += len(by_cell)
    print("full lifts", triples, "slot cells", cells)


def unitriangular(p, d):
    coords = [(i, j) for i in range(d) for j in range(i+1, d)]
    keys = list(product(range(p), repeat=len(coords)))
    idx = {key: k for k, key in enumerate(keys)}
    pos = {pair: k for k, pair in enumerate(coords)}
    def mul(a, b):
        return idx[tuple((a[k]+b[k]+sum(
            a[pos[i, t]]*b[pos[t, j]] for t in range(i+1, j))) % p
                         for k, (i, j) in enumerate(coords))]
    return [[mul(a, b) for b in keys] for a in keys]


def check_group(p, d, exhaustive):
    m = unitriangular(p, d)
    g = range(len(m))
    inv = [row.index(0) for row in m]
    diff = [[m[inv[a]][b] for b in g] for a in g]
    comm = [[m[m[m[a][b]][inv[a]]][inv[b]] for b in g] for a in g]
    der = {q for row in comm for q in row}
    while True:
        enlarged = der | {m[a][b] for a in der for b in der}
        if len(der) == len(enlarged):
            break
        der = enlarged
    center = [a for a in g if all(comm[a][b] == 0 for b in der)]
    assert all(comm[a][b] in center for a, b in product(center, repeat=2))
    rep = [min(m[a][b] for b in center) for a in g]
    reduced = [diff[rep[a]][a] for a in g]
    def quadruples():
        if exhaustive:
            yield from product(g, repeat=4)
        else:
            for _ in range(60000):
                a, b = rng.choice(g), rng.choice(g)
                yield a, m[a][rng.choice(center)], b, m[b][rng.choice(center)]
    counts = Counter()
    for a0, a1, b0, b1 in quadruples():
        if rep[a0] != rep[a1] or rep[b0] != rep[b1]:
            continue
        a, x, b, y = map(reduced.__getitem__, (a0, a1, b0, b1))
        table = comm[a][b], comm[a][y], comm[x][b], comm[x][y]
        observed = comm[diff[a0][a1]][diff[b0][b1]]
        predicted = m[m[table[0]][inv[table[1]]]][m[inv[table[2]]][table[3]]]
        assert observed == predicted
        counts["quadruples"] += 1
        if len(set(table)) == 1:
            assert observed == 0
            counts["four_equal"] += 1
        elif table[0] == table[-1] and observed:
            counts["two_fail"] += 1
    assert counts["four_equal"]
    if d == 3:
        assert counts["two_fail"]
    print("UT", p, d, "derived", len(der), "centralizer", len(center), dict(counts))


def check_binary():
    def parity(x):
        return bin(x).count("1") % 2
    checks = 0
    for n in range(1, 6):
        points = list(range(2**n))
        for a, b in product(points, repeat=2):
            c = sum((-1)**(parity(z & w)^parity(z & a)^parity(w & b))
                    for z, w in product(points, repeat=2))
            assert c == (-1)**parity(a & b) * 2**n
            checks += 1
    print("flat transform", checks)


if __name__ == "__main__":
    check_faces()
    check_group(2, 3, True)
    check_group(3, 3, True)
    check_group(2, 4, False)
    check_binary()
