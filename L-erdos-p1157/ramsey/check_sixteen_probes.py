"""Independent checks for sixteen-readings sections 7 and 8."""
from itertools import permutations, product, combinations
from check_sixteen_readings import orders, sign, data, check, lines, V, rng, parity
from collections import defaultdict


def role(edge, actual):
    return orders[tuple(sorted(v & 7 for v in edge))].index(actual & 7)+1


def mask_test(edges):
    # A symbolic observation supported at the second role agrees at every hit.
    read = {}
    for edge, P in edges:
        for i in edge:
            value = P if role(edge, i) == 2 else None
            assert read.setdefault(i, value) == value
    # Each edge touches the first leading column.
    assert all(any(i & 1 for i in e) for e, _ in edges)


def all_traces():
    prof = list(product(range(4), range(2), range(2)))
    lifts = {h: [D for D in lines if h not in D] for h in V}
    count = [0, 0, 0]
    for P, Q in permutations(prof, 2):
        bits = [i for i in range(2) if P[i+1] != Q[i+1]]
        for h in ([1 if e == 0 else 7 for e in bits] if bits else [4]):
            labels = {w: dict(zip(lifts[w], rng.sample(range(4), 4))) for w in V}
            if bits:
                B = (2 ^ h, 4, 6 ^ h)
                assert P[1+sign(B[0], h)] != Q[1+sign(B[0], h)]
                edges = [(B, P)]+[((p, h, p ^ h), P if j else Q) for j, p in enumerate(B)]
                free = [h, B[0], B[1]]
                target = parity(data(R, e[0], e[2])[0] for e, R in edges[1:])
                allowed = [(d, int(h == 7)) for d in permutations(range(4))
                           if d[lifts[h].index(tuple(sorted(B)))] == target]
                assert len(allowed) == 6
            else:
                edges = [((1, 2, 3), P), ((5, 2, 7), P), ((1, 5, 4), P), ((3, 7, 12), Q)]
                free = [2, 1, 5]
                allowed = [(d, 2) for d in permutations(range(4))
                           if d[lifts[h].index((1, 2, 3))] ^
                           d[lifts[h].index((2, 5, 7))] == P[0] ^ Q[0]]
                assert len(allowed) == 8
            mask_test(edges)
            for d, j in allowed:
                labels[h] = dict(zip(lifts[h], d))
                check(edges, labels, free)
                count[j] += 1
    print('Second-role tests from actual inputs', *count)


def partitions(word=(0,)):
    if len(word) == 7:
        yield word
        return
    for v in range(max(word)+2):
        yield from partitions(word+(v,))


def list_test():
    for x, y, z in ((1, 2, 4), (1, 3, 7), (4, 6, 7)):
        types = {tuple(role((p, q, p ^ q), a) for a in (p, q))
                 for p, q in combinations([x, y, z], 2)}
        assert len(types) == 1
    hist = defaultdict(int)
    for colors in partitions():
        types = {tuple(colors[p-1] == colors[q-1] for p, q in combinations(row, 2))
                 for row in orders.values()}
        if len(types) == 1:
            hist[colors] += 1
    assert set(hist) == {tuple(range(7)), (0,)*7, (0, 1, 0, 2, 0, 1, 0)}
    print('Homogeneous one-position partitions', len(hist))
    tested = 0
    for signs in product(range(2), repeat=6):
        # The two scalar values on projection 4 in the crossed arrangement
        # must agree for all external direction assignments shared by the lines.
        val = dict(zip((1, 2, 3, 4, 5, 7), signs))
        edges = [(1, 2, 3), (2, 5, 7), (1, 5, 4), (3, 7, 4)]
        for s in product(range(2), repeat=2):
            for inputs in product(range(2), repeat=3):
                given = dict(zip((2, 1, 5), inputs))
                for i, j, k in edges:
                    v = 1 ^ given[i] ^ given[j] ^ parity(s[val[x]] for x in (i, j, k))
                    assert given.setdefault(k, v) == v
                tested += 1
    print('Shared-output checks', tested)


if __name__ == '__main__':
    all_traces()
    list_test()

