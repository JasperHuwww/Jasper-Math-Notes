"""Exact tests of the two truncations in alternating-gram §§6-7."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(13780101)
stats = Counter()


def transpose(A):
    return [list(r) for r in zip(*A)]


def inner(a, b):
    return sum(i*j for i, j in zip(a, b))


def dot(A, B):
    return sum(inner(a, b) for a, b in zip(A, B))


def mm(A, B):
    b = transpose(B)
    return [[inner(x, y) for y in b] for x in A]


def gram(cols):
    return mm(transpose(cols), cols)


def total(A):
    return sum(map(sum, A))


def trace(A):
    return sum(row[i] for i, row in enumerate(A))


def priced(D, d, sign):
    return sum(t for row, marks in zip(D, d) for t, f in zip(row, marks) if f == sign)


def checks(U, V, d, W, S):
    # Store columns as rows. Each of A and B has denominator S.
    A, B = gram(U), gram(V)
    assert max(map(sum, A+B)) <= S
    m = len(A)
    D = mm(A, B)
    e, s = priced(D, d, -1), S*priced(B, d, 1)
    cuts = sorted({Q(a, sum(v)) for v in V for a in v if a})
    for L in sorted({cuts[0], cuts[len(cuts)//2], Q(1)}):
        keep = []
        for v in V:
            z = [a if a <= L*sum(v) else 0 for a in v]
            if 2*sum(z) >= sum(v):
                keep.append(z)
            stats["partial columns"] += 0 < sum(z) < sum(v)
            stats["dropped columns"] += 2*sum(z) < sum(v)
        if not keep:
            assert total(B)*L <= 2*trace(B)
            continue
        H = gram(keep)
        assert 0 <= total(B)-total(H) <= 2*trace(B)/L
        D0 = mm(A, H)
        assert total(D)-total(D0) <= S*(total(B)-total(H))
        overlap = 0
        for v in keep:
            Av = [inner(row, v) for row in A]
            assert max(Av+[S*a for a in v]) <= 2*L*sum(v)*S
            overlap += sum(v)*sum(min(S*x, y) for x, y in zip(v, Av))
        assert overlap <= e+s
        assert trace(D0) <= 2*L*overlap
        Z = mm(U, transpose(keep))
        assert dot(Z, Z) == trace(D0)
        assert D0 == mm(mm(transpose(U), Z), keep)
        thresholds = sorted({Q(Z[i][j], sum(u)*sum(v)) for i, u in enumerate(U)
                             for j, v in enumerate(keep) if Z[i][j]})
        if not thresholds:
            continue
        for M in sorted({thresholds[0], thresholds[len(thresholds)//2], Q(1)}):
            Y = [[a if a <= M*sum(u)*sum(v) else 0 for a, v in zip(row, keep)]
                 for u, row in zip(U, Z)]
            E = mm(mm(transpose(U), Y), keep)
            assert all(x <= y for a, b in zip(E, D0) for x, y in zip(a, b))
            assert (total(D0)-total(E))*M <= dot(Z, Z)
            assert max(map(max, E)) <= M*S**2
            assert abs(dot(W, D)-dot(W, E)) <= max(map(abs, sum(W, [])))*(total(D)-total(E))
            # Use the smaller of the two letter dimensions.
            Y0 = gram(Y if len(Y[0]) < len(Y) else transpose(Y))
            fourth = dot(Y0, Y0)
            assert dot(E, W)**4 <= trace(W)**2*dot(W, W)*fourth*S**4
            ret = trace(mm(E, E))
            assert fourth <= ret
            hits = sum(d[i][j] == d[j][i] == 1 for i, j in product(range(m), repeat=2))
            assert ret <= 2*M*S**2*e + M*M*S**4*hits
            stats["pair cuts"] += 1
            stats["strict thinning"] += 0 < total(E) < total(D0)
            stats["strict return comparison"] += fourth < ret
        stats["coordinate cuts"] += 1


def columns(table, n):
    board = {(y, z): x for x, y, z in table}
    cols = {}
    for (p, w), (l, v) in product(board, repeat=2):
        if (p, v) in board and (l, w) in board:
            D = board[p, v], board[l, v], board[l, w]
            cols.setdefault(D, [0]*n)[board[p, w]] += 1
    return list(cols.values())


def page_examples():
    for mask in range(512):
        table = [(i, j, (i+j) % 3) for i, j in product(range(3), repeat=2)
                 if mask >> (3*i+j) & 1]
        xy = {(i, j) for i, j, z in table}
        xz = {(i, z) for i, j, z in table}
        X, Y, Z = [columns([e[k:]+e[:k] for e in table], 3) for k in range(3)]
        if not Z:
            continue
        C = gram(Z)
        for z in range(3):
            block = [(i, j) for i, j, a in table if z == a]
            if not block:
                continue
            U = [[col[i] for i, j in block] for col in X]
            V = [[col[j] for i, j in block] for col in Y]
            d = [[1 if (x, t) in xy else -1 for s, t in block] for x, y in block]
            W = [[sum(C[z][a]*(1 if ((x, a) in xz) == ((s, a) in xz) else -1)
                      for a in range(3)) for s, t in block] for x, y in block]
            checks(list(filter(any, U)), list(filter(any, V)), d, W, 81)
            stats["page blocks"] += 1


def generic_examples():
    for m in range(2, 9):
        for _ in range(100):
            U, V = [[[rng.choice((0, 0, 0, 1, 2, 4)) for i in range(m)]
                     for j in range(6)] for k in range(2)]
            U, V = [list(filter(any, Qs)) or [[1]*m] for Qs in (U, V)]
            S = max(map(sum, gram(U)+gram(V)))
            d = [[1 if i == k or rng.random() < 0.4 else -1 for k in range(m)] for i in range(m)]
            W = gram([[rng.choice((-1, 1)) for i in range(m)] for _ in range(3)])
            checks(U, V, d, W, S)
            stats["generic blocks"] += 1


if __name__ == "__main__":
    page_examples()
    generic_examples()
    print(sorted(stats.items()))
