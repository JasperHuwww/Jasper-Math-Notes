"""Exact ranks and independent checks of crossing-rank-removal.md."""
from collections import Counter
from itertools import product, combinations
from functools import lru_cache
from random import Random

tot = Counter()
rng = Random(231230)


def rank(a):
    # Fraction-free elimination on small integer matrices.
    b = {}
    for u in a:
        u = list(u)
        for i in range(len(u)):
            if not u[i]:
                continue
            if i not in b:
                b[i] = u
                break
            v = b[i]
            z, t = v[i], u[i]
            for j in range(i+1, len(u)):
                u[j] = z*u[j]-t*v[j]
    return len(b)


def check(table):
    m = len(table)
    ids = range(m)
    witnesses = {frozenset(c) for c in combinations(ids, 4)
                 if sum(len({table[i][z] for i in c}) for z in range(3)) <= 7}
    moves = []
    actual = set()
    for z in range(3):
        x, y = (z+1) % 3, (z+2) % 3
        loc = {(e[x], e[y]): i for i, e in enumerate(table)}
        assert len(loc) == m
        for s in set(e[z] for e in table):
            where = []
            for i, j in combinations([a for a in ids if table[a][z] == s], 2):
                u = loc.get((table[i][x], table[j][y]))
                v = loc.get((table[j][x], table[i][y]))
                if u is None or v is None:
                    continue
                actual.add(frozenset((i, j, u, v)))
                where.append((u, v))
            if where:
                assert len(set(i for pair in where for i in pair)) == 2*len(where)
                moves.append(where)
    assert witnesses == actual
    tot["tables"] += 1
    tot["unordered witnesses"] += len(actual)
    if not moves:
        return
    adj = [0]*m
    for where in moves:
        for i, j in where:
            adj[i] |= 1 << j
            adj[j] |= 1 << i

    @lru_cache(None)
    def matching(mask):
        if not mask:
            return 0
        i = mask.bit_length()-1
        mask ^= 1 << i
        best = matching(mask)
        for j in range(i):
            if adj[i] & mask & 1 << j:
                best = max(best, 1+matching(mask ^ (1 << j)))
        return best
    k = 2*matching((1 << m)-1)
    tot["nonempty graphs"] += 1

    def from_weights(w):
        a = [[0]*m for _ in ids]
        for c, pairs in zip(w, moves):
            for i, j in pairs:
                a[i][j] += c
                a[j][i] += c
        return rank(a)

    if len(moves) <= 11:
        ranks = [from_weights((1,)+w) for w in product([-1, 1], repeat=len(moves)-1)]
        assert 2*sum(ranks) >= k*len(ranks)
        assert k <= 2*max([max(ranks)]+[from_weights([rng.randrange(1, 50)
                           for _ in moves]) for _ in range(4)])
        tot["sign patterns up to reversal"] += len(ranks)
        if min(ranks) < max(ranks):
            tot["sign dependent"] += 1


if __name__ == "__main__":
    for n in (2, 3):
        a = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        for mask in range(1 << (n*n)):
            check([e for i, e in enumerate(a) if mask >> i & 1])
    for n in (4, 5, 6):
        for _ in range(120):
            a = list(product(range(n), repeat=3))
            rng.shuffle(a)
            t = []
            for e in a:
                if all(sum(x == y for x, y in zip(e, v)) <= 1 for v in t):
                    t.append(e)
                if len(t) == 11:
                    break
            check(t)
    print(dict(tot))
    for k in range(1, 8):
        fan = [(0, 0, 0)]
        for i in range(1, k+1):
            fan.extend([(i, i, 0), (0, i, i), (i, 0, k+i)])
        before = tot["unordered witnesses"]
        check(fan)
        assert tot["unordered witnesses"]-before == k
        check(fan[1:])
        assert tot["unordered witnesses"]-before == k
    print("seven fan sizes and their central deletions passed")
