"""Integer audits of the moving mask and the anchored six-walk argument."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
from random import Random
import re


def verify(n, edges, totals, rng):
    X = range(n)
    P = [dict() for _ in X]
    M = [dict() for _ in X]
    Q = [dict() for _ in X]
    for i, b, t in edges:
        assert b not in P[i] and i not in M[t] and b not in Q[t]
        P[i][b] = t
        M[t][i] = b
        Q[t][b] = i

    def sign(z):
        return 2*int(z)-1

    def g(x, t):
        return sign(x in M[t])

    def f(i, b):
        return sign(b in P[i])

    u = {(i, b): [f(x, b)*g(x, t) for x in X] for i, b, t in edges}
    for i, t in product(X, repeat=2):
        s = g(i, t)
        R = P[i].keys() & Q[t].keys()
        mismatch = positive = negative = same_f = 0
        for b in R:
            x = Q[t][b]
            z = sum(u[i, b][Q[t][c]] != u[i, c][x] for c in R)
            mismatch += z
            q = sum(u[i, b][j] != -s*f(i, M[t][j]) for j in M[t])
            B = sum(u[i, b][j] for j in M[t])
            S = sum(u[i, b][Q[t][c]] for c in R)
            W = sum(u[i, c][x] for c in R)
            hsum = sum(sign(c in Q[t])*u[i, c][x] for c in P[i])
            nd = 2*sum(u[i, c][x] for c in P[i])
            assert 2*q == len(M[t])-s*B+2*s*S
            assert 4*q-n-s*nd == (2*len(M[t])-n-2*s*B+4*s*(S-W)+2*s*hsum)
            assert abs(S-W) <= 2*z
            totals['arms+' if s > 0 else 'arms-'] += 1
            for c in R:
                j = Q[t][c]
                same_f += f(x, c) == f(j, b)
                positive += g(x, P[i][c]) == g(j, P[i][b]) == 1
                negative += g(x, P[i][c]) == g(j, P[i][b]) == -1
                errors = sum(u[i, b][k] != u[i, c][k] for k in M[t])
                q2 = sum(u[i, c][k] != -s*f(i, M[t][k]) for k in M[t])
                D = sum(a != b1 for a, b1 in zip(u[i, b], u[i, c]))
                assert errors <= q+q2
                assert 2*errors-D == sum(g(k, t) for k in X if u[i, b][k] != u[i, c][k])
                totals['arm_pairs'] += 1
        assert abs(mismatch-positive-negative) <= same_f
    for i, x, s in product(X, X, (-1, 1)):
        common = P[i].keys() & P[x].keys()
        got = sum(g(i, P[x][b]) == s for b in common)
        assert 2*got == len(common) + s*sum(g(i, P[x][b]) for b in common)

    if n > 8:
        return
    D = [e for e in edges if rng.randrange(5)]
    anchors = {i: rng.choice([u[i, b] for b in P[i]]) for i in X if P[i]}
    err = sum(sum(a != b1 for a, b1 in zip(u[i, b], anchors[i])) for i, b, t in D)

    def wrong(e, e1):
        i, b, t = e
        j, c, z = e1
        return u[i, b][j] == u[j, c][i]

    def approximate(e, e1):
        i, j = e[0], e1[0]
        return anchors[i][j] == anchors[j][i]

    adj = sum(wrong(e, e1) for e, e1 in product(D, repeat=2)
              if e[1] == e1[1] or e[2] == e1[2])
    local = sum(approximate(e, e1) for e, e1 in product(D, repeat=2) if e[1] == e1[1])
    assert local <= adj + 2*err
    assert sum(approximate(e, e1) != wrong(e, e1)
               for e, e1 in product(D, repeat=2)) <= 2*n*err
    covered = walks = 0
    for y in X:
        J = {i for i, b, t in D if b == y}
        F = {(b, t): (i, b, t) for i, b, t in D if i in J}
        covered += sum(wrong(e, e1) for e, e1 in product(F.values(), repeat=2))
        pairs = Counter()
        for b, t in F:
            for c in X:
                if (c, t) in F:
                    pairs[b, c] += 1
        count = sum(pairs[a, b]*pairs[b, c]*pairs[c, a] for a, b, c in product(X, repeat=3))
        assert count*n**6 >= len(F)**6
        walks += count
        if n <= 5:
            direct = 0
            for a, b, c, t, z, v in product(X, repeat=6):
                keys = ((a,t), (b,t), (b,z), (c,z), (c,v), (a,v))
                if all(k in F for k in keys):
                    direct += 1
                    bad = sum(wrong(F[keys[i]], F[keys[j]]) for i in range(6) for j in range(i))
                    assert bad % 2 == 1
            assert direct == count
            totals['parity_walks'] += direct
    assert covered <= local*n*n + 2*n*n*err
    assert walks <= 6*adj*n**4 + 9*covered*n*n
    assert walks*n**17 >= len(D)**12
    totals['walks'] += walks
    totals['anchor_families'] += 1


def main():
    raw = Path(__file__).with_name('tmp').joinpath('wp-board-source.txt').read_text()
    totals = Counter()
    rng = Random(2318)
    for k, line in re.findall(r'^\s*(\d+): "([a-z0-9. ]+)",', raw, re.M):
        n = int(k)
        edges = [(i, j, int(c, 36)) for i, row in enumerate(line.split())
                 for j, c in enumerate(row) if c != '.']
        for perm in permutations(range(3)):
            verify(n, [tuple(e[i] for i in perm) for e in edges], totals, rng)
    for n in range(3, 9):
        for trial in range(1, 11):
            edges = [(i, j, (i+j) % n) for i, j in product(range(n), repeat=2)
                     if rng.randrange(10) < trial]
            verify(n, edges, totals, rng)
    eps = Fraction(1, 2**62)
    assert 108*eps < Fraction(1, 32)**11 and 16/(2-eps)/32 < Fraction(1, 3)
    assert (1-eps)/2+eps/3 < Fraction(1, 2)-Fraction(1, 2**65)
    print(dict(totals))


if __name__ == '__main__':
    main()
