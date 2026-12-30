"""Fano-plane tests of the selected-data obstruction, with actual completions."""
from itertools import permutations, product, combinations
from functools import reduce
from operator import xor
from random import Random

rng = Random(11571063)
V = tuple(range(1, 8))
lines = sorted({tuple(sorted((p, q, p ^ q))) for p, q in combinations(V, 2)})
# Bit 0 comes first in the ambient order.
orders = {}
for D in lines:
    x, y = next((p, q) for p, q in permutations(D, 2)
                if (p & -p) < (q & -q) and not p & (q & -q))
    orders[D] = (x, y, x ^ y)


def sign(x, y):
    order = orders[tuple(sorted((x, y, x ^ y)))]
    return int(order[(order.index(x)+1) % 3] != y)


def data(C, p, q):
    e = sign(p, q)
    return (C[0] if not e else 0, C[1+e])


def parity(iterator):
    return reduce(xor, iterator, 0)


def solve(rows):
    # XOR systems over F_2 with one- or two-bit right sides.
    pivots = {}
    for terms, rhs in rows:
        mask = sum(1 << i for i in terms)
        while mask:
            i = mask.bit_length()-1
            if i not in pivots:
                pivots[i] = mask, rhs
                break
            mask ^= pivots[i][0]
            rhs ^= pivots[i][1]
        else:
            assert not rhs
    result = {}
    for i, (mask, rhs) in sorted(pivots.items()):
        result[i] = rhs ^ parity(y for j, y in result.items() if mask >> j & 1)
    return result


def check(edges, labels, free):
    # "edges" has actual point IDs, possibly two over h on the two crosses.
    # Functionals and padding vanish on this three-space.
    vertices = sorted(set(p for edge, _ in edges for p in edge))
    assert 6 <= len(vertices) <= 7
    base = {i: i & 7 for i in vertices}
    assert len(set(base.values())) == (6 if max(vertices) > 7 else 7)
    def key(i, u):
        return 8*i+u
    rows = ([], [])
    for edge, C in edges:
        D = tuple(sorted(base[i] for i in edge))
        for i, j in permutations(edge, 2):
            for r, v in enumerate(data(C, base[i], base[j])):
                rows[r].append(([key(i, base[j])], v))
        for w in V:
            if w not in D:
                rows[0].append(([key(i, base[i] ^ w) for i in edge], labels[w][D]))
                rows[1].append(([key(i, w) for i in edge],
                                1 ^ parity(C[1+sign(p, w)] for p in D)))
    solved = [solve(eqs) for eqs in rows]
    def get(i, u):
        return tuple(v.get(key(i, u), 0) for v in solved)
    assert len({parity(p for j, p in enumerate(free) if mask >> j & 1)
                for mask in range(8)}) == 8
    # Forward verification of the traces and of unique decoding from two rows.
    known = set(free)
    for edge, C in edges:
        i, j = [i for i in edge if i in known]
        k, = [i for i in edge if i not in known]
        x, y, z = base[i], base[j], base[k]
        a, s = get(i, y)
        b, t = get(j, x)
        assert C == (a ^ b, *((t, s) if sign(x, y) else (s, t)))
        for p, q in permutations(edge, 2):
            assert get(p, base[q]) == data(C, base[p], base[q])
        D = tuple(sorted((x, y, z)))
        for u in V:
            if u not in D:
                h = u ^ z
                a = labels[h][D] ^ get(i, x ^ h)[0] ^ get(j, y ^ h)[0]
                c = 1 ^ parity(C[1+sign(p, u)] for p in D) ^ get(i, u)[1] ^ get(j, u)[1]
                assert get(k, u) == (a, c)
        known.add(k)
    assert set(vertices) == known


def main():
    prof = list(product(range(4), range(2), range(2)))
    lifts = {h: [D for D in lines if h not in D] for h in V}
    count = [0, 0, 0]
    for P, Q in permutations(prof, 2):
        bits = [i for i in range(2) if P[i+1] != Q[i+1]]
        for h in ([4 if e == 0 else 1 for e in bits] if bits else V):
            for order in permutations(range(4)):
                labels = {w: dict(zip(lifts[w], rng.sample(range(4), 4))) for w in V}
                labels[h] = dict(zip(lifts[h], order))
                if bits:
                    def target(B):
                        return parity(data(Q, p, p ^ h)[0] for p in B)
                    assert len({target(B) for B in lifts[h]}) == 1
                    B, = [B for B in lifts[h] if labels[h][B] == target(B)]
                    edges = [(B, P)]+[((p, h, p ^ h), Q) for p in B]
                    check(edges, labels, [h, B[0], B[1]])
                    count[int(h == 1)] += 1
                else:
                    for B, D in combinations(lifts[h], 2):
                        if labels[h][B] ^ labels[h][D] != P[0] ^ Q[0]:
                            continue
                        z, = set(B) & set(D)
                        x, y = sorted(set(B)-{z})
                        u, v = x ^ h, y ^ h
                        edges = [(B, P), (D, P), ((x, u, h), P), ((y, v, h+8), Q)]
                        check(edges, labels, [z, x, u])
                        count[2] += 1
    print('positive sails, negative sails, crossed completions', *count)


if __name__ == '__main__':
    main()

