"""Small exact checks for conflict-packs.md."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def audit_board(n, E):
    XY = {(x, b): z for x, b, z in E}
    XZ = {(x, z): b for x, b, z in E}
    YZ = {(b, z): x for x, b, z in E}
    assert len(XY) == len(XZ) == len(YZ) == len(E)
    costs = [defaultdict(int) for _ in range(3)]
    witnesses = [defaultdict(int) for _ in range(3)]
    for x, b, z in E:
        for i, j, t in E:
            if x == i and b == j:
                continue
            if b == j and (x, t) in XZ and (i, z) in XZ:
                W = frozenset(((x, b, z), (i, j, t), (x, XZ[x, t], t),
                               (i, XZ[i, z], z)))
                costs[0][x, i] += 1
                costs[1][z, t] += 1
                witnesses[0][W] += 1
                witnesses[1][W] += 1
            if x == i and (b, t) in YZ and (j, z) in YZ:
                W = frozenset(((x, b, z), (i, j, t), (YZ[b, t], b, t),
                               (YZ[j, z], j, z)))
                costs[2][b, j] += 1
                witnesses[2][W] += 1
    assert sum(costs[0].values()) == sum(costs[1].values())
    for ledger in witnesses:
        for W, count in ledger.items():
            assert len(W) == 4 and count <= 12
            assert sum(len(set(col)) for col in zip(*W)) <= 7
    # Test all sets of sizes up to four.
    checks = 0
    for axis, layer in enumerate(costs):
        for size in range(2, min(5, n+1)):
            for points in combinations(range(n), size):
                penalty = sum(layer[i, j] for i, j in product(points, repeat=2))
                assert penalty <= 12*len(witnesses[axis])
                checks += 1
    return checks, sum(map(len, witnesses))


def audit_sampling(w, pi, d):
    n = len(pi)
    mass = sum(pi)
    expectation = sum(pi[i]*pi[j]*w[i][j]
                      for i, j in product(range(n), repeat=2))
    full = dropped = count = 0
    for a in product(range(n), repeat=d):
        p = 1
        for i in a:
            p *= pi[i]
        full += p*sum(w[i][j] for i, j in product(a, repeat=2))
        left = set(a)
        dropped += p*sum(w[i][j] for i, j in product(left, repeat=2))
        count += 1
    assert full == d*(d-1)*expectation*mass**(d-2)
    assert full-dropped <= d*d*(d-1)*max(pi)*mass**(d-1)
    return count


rng = Random(53431)
checks = witnesses = laws = 0
for n in range(3, 10):
    for k in range(14):
        E = [(x, y, (x+y) % n) for x in range(n) for y in range(n)
             if rng.random() <= (k+4)/17]
        a, b = audit_board(n, E)
        checks += a
        witnesses += b
    if n <= 6:
        for d in (2, 3, 4):
            for _ in range(7):
                pi = [rng.randint(1, 7) for _ in range(n)]
                w = [[0]*n for _ in range(n)]
                for i, j in combinations(range(n), 2):
                    w[i][j] = w[j][i] = Q(rng.randrange(9), 8)
                laws += audit_sampling(w, pi, d)
print("Set counts, witness ledgers, sampling tuples", checks, witnesses, laws)

