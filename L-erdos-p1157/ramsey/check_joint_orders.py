"""Finite accounting for joint-orders.md. No little-oh errors are discarded."""
from collections import Counter
from itertools import product, permutations
from random import Random

from check_isolated_arcs import systems


def tournament(n, rng):
    sign = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            sign[i][j] = rng.choice((-1, 1))
            sign[j][i] = -sign[i][j]
    return sign


def check_board(n, E, rng, stats):
    F = {(i, b): t for i, b, t in E}
    G = {(i, t): b for i, b, t in E}
    H = {(b, t): i for i, b, t in E}
    M = [dict() for _ in range(n)]
    for i, b, t in E:
        M[t][i] = b
    X, Y = tournament(n, rng), tournament(n, rng)
    counted = set()
    mismatch = 0
    for t, m in enumerate(M):
        for i, b in m.items():
            sx = sy = count = 0
            for j, s in m.items():
                if i == j:
                    continue
                stats['ordered pairs'] += 1
                sx += X[i][j]
                sy += Y[b][s]
                equal = X[i][j] == Y[b][s]
                count += equal
                if (i, s) not in F or (j, b) in F:
                    continue
                c = F[i, s]
                if (j, c) in G or (b, c) in H:
                    continue
                assert (X[j][i] != Y[b][s]) == equal
                assert (X[i][j] != Y[s][b]) == equal
                counted.add((j, b, c, i, s, t))
                mismatch += equal
            assert abs(sx + sy) <= 2*count
            stats['conditional tests'] += 1
    direct = set()
    for (r, s), c in F.items():
        for t in range(n):
            if (r, t) not in G or (s, t) not in H:
                continue
            a, b = H[s, t], G[r, t]
            if (a, b) not in F and (a, c) not in G and (b, c) not in H:
                direct.add((a, b, c, r, s, t))
    assert counted == direct
    total = sumx = sumy = double = different = paid = 0
    for a, b, c, r, s, t in sorted(direct):
        x, y = X[a][r], Y[b][s]
        w = rng.randrange(11)
        total += w
        sumx += x
        sumy += y
        double += x == y == -1
        different += x != y
        paid += w*((x == 1) + (y == 1))
    assert different == mismatch
    assert 4*double == 2*len(direct) - sumx - sumy - 2*different
    assert total <= 10*double + paid
    stats['occurrences'] += len(direct)
    stats['mismatches'] += mismatch
    stats['oriented boards'] += 1


def cyclic(n, stats):
    def sign(i, j):
        assert i != j
        return 1 if (i-j) % n <= n//2 else -1
    for r, s, t in product(range(n), repeat=3):
        a, b, c = (-s-t) % n, (-r-t) % n, (-r-s) % n
        if a == r:
            continue
        assert sign(a, r) == sign(b, s) == sign(c, t)
        stats['cyclic triples'] += 1


if __name__ == '__main__':
    stats = Counter()
    rng = Random(639)
    for n, E in systems():
        for perm in permutations(range(3)):
            check_board(n, [tuple(e[i] for i in perm) for e in E], rng, stats)
    for n in range(3, 26, 2):
        cyclic(n, stats)
    for n in range(1, 101):
        numerator = sum(abs(2*(x+y+1-n)) for x, y in product(range(n), repeat=2))
        assert 3*numerator == 2*(n**3 - n)
        stats['total orders'] += 1
    print(dict(stats))

