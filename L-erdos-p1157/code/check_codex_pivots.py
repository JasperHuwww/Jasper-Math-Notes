"""Finite accounting checks for active-gap.md. No asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, permutations, combinations
from random import Random


def partial_latin(n):
    rows = [r for r in product(range(-1, n), repeat=n)
            if len(set(r)-{-1}) == sum(x >= 0 for x in r)]
    for table in product(rows, repeat=n):
        if all(len(set(c)-{-1}) == sum(x >= 0 for x in c) for c in zip(*table)):
            yield [(x, y, t) for x, row in enumerate(table) for y, t in enumerate(row) if t >= 0]


def check(n, E, rng, cnt):
    V = range(n)
    q = rng.randrange(1, 4)
    xy = {(x, b): t for x, b, t in E}
    T = {(b, t): x for x, b, t in E}
    G = {(x, t) for x, b, t in E}
    assert len(E) == len(xy) == len(T) == len(G)
    col = {(b, t): rng.randrange(q) for b, t in T}
    # Arbitrary row functions allow repeated outputs at holes.
    opt = {(i, l, x): xy.get((x, i), rng.randrange(n))
           for i, l, x in product(V, range(q), V)}

    def W(i, t, x, p):
        return ((x, i) in xy) == ((p, opt[i, col[i, t], x]) in G)

    for c, d in combinations(V, 2):
        bad = {y for y in V if (y, c) in T and (y, d) in T and
               (T[y, c], d) in G and (T[y, d], c) in G}
        for b in V:
            A = {x for x in V if (x, b) in xy}
            diff = {x for x in A if ((x, c) in G) != ((x, d) in G)}
            Y = {y for y in V if T.get((y, c)) in A and T.get((y, d)) in A}
            assert len(Y) <= len(bad) + 2*len(diff)
            cnt['intersection bounds'] += 1

    first = Counter()
    direct = 0
    for x in V:
        incident = {b for b in V if (x, b) in xy}
        symbols = {xy[x, b] for b in incident}
        direct += sum((i, t) in T for i, t in product(incident, symbols))
        for i, j in product(incident, repeat=2):
            t = xy[x, j]
            if (i, t) in T:
                first[i, j, col[j, t]] += 1
    assert sum(first.values()) == direct
    total = sum(v*v for v in first.values())
    assert total*n*n*q >= direct*direct
    fibers = [Counter() for _ in range(3)]
    skew = [Counter() for _ in range(3)]
    matched = defaultdict(set)
    rectangles = 0
    failures = 0
    B = Counter()
    for t, u in product(V, repeat=2):
        K = [k for k in V if (k, t) in T and (k, u) in T]
        J = [j for j in K if col[j, t] == col[j, u]]
        for j in J:
            x, p = T[j, t], T[j, u]
            for i in V:
                if (x, i) not in xy or (p, i) not in xy:
                    continue
                if i not in K:
                    cnt['missing second support'] += 1
                    continue
                rectangles += 1
                v, w = xy[x, i], xy[p, i]
                assert i not in matched[t, u, v, 'i'] and j not in matched[t, u, v, 'j']
                matched[t, u, v, 'i'].add(i)
                matched[t, u, v, 'j'].add(j)
                if ((p, v) in G) == ((x, w) in G):
                    continue
                cnt['opposite actual signs'] += 1
                B[t, u, v, w] += 1
                a = T[i, t]
                for k in J:
                    cnt['five-variable tests'] += 1
                    r, s = T[k, t], T[k, u]
                    fibers[0][t, i, j, s] += 1
                    fibers[1][u, j, k, a] += 1
                    fibers[2][t, k, i, p] += 1
                    skew[0][j, col[j, t], a, s] += 1
                    skew[1][k, col[k, u], p, a] += 1
                    skew[2][i, col[i, t], r, p] += 1
                    chain = [W(i, t, x, s), W(j, t, a, s), W(j, u, s, a),
                             W(k, u, p, a), W(k, t, a, p), W(i, t, r, p), W(i, u, p, r)]
                    assert chain[0] == ((s, v) in G) and chain[-1] == ((r, w) in G)
                    assert W(i, u, p, r) == W(i, t, p, r)
                    if all(b != c for b, c in zip(chain, chain[1:])):
                        assert chain[0] == chain[-1] and j != k
                        cnt['unbroken chains'] += 1
                    if chain[0] != chain[-1]:
                        failures += 1
                    if j == k:
                        assert chain[0] != chain[-1]
    assert sum(v*v for v in B.values()) <= failures
    assert rectangles == total
    for c in fibers:
        assert max(c.values(), default=0) <= n
    for c in skew:
        assert max(c.values(), default=0) <= n*n
    cnt['supported rectangles'] += total
    cnt['systems'] += 1


if __name__ == '__main__':
    rng = Random(1157161)
    cnt = Counter()
    for E in partial_latin(3):
        check(3, E, rng, cnt)
    assert cnt['systems'] == 11776
    for n in (4, 5, 6, 8, 11, 13):
        for _ in range(16):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            rho = rng.uniform(.38, .92)
            E = [(p[i], q[j], r[(i+j) % n]) for i, j in product(range(n), repeat=2)
                 if rng.random() < rho]
            check(n, E, rng, cnt)
    assert Fraction(5, 12)**2 > Fraction(1, 6)+Fraction(1, 300)
    assert 3*Fraction(2, 3)**8 < Fraction(1, 6)
    assert Fraction(3, 4)*Fraction(2, 3)**6 < Fraction(1, 12)
    print(dict(cnt))

