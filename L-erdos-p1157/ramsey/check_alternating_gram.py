"""Integer checks for alternating-gram.md. No imported research code."""
from collections import Counter
from itertools import product, permutations
from random import Random

counts = Counter()
rng = Random(13760101)


def inputs():
    for mask in range(512):
        yield 3, [(i, j, (i+j) % 3) for i, j in product(range(3), repeat=2)
                  if mask >> (3*i+j) & 1]
    group = list(permutations(range(3)))
    for n in (4, 5, 6, 8):
        latin = [(i, j, (i+j) % n) for i, j in product(range(n), repeat=2)]
        if n == 6:
            latin = [(i, j, group.index(tuple(group[i][a] for a in group[j])))
                     for i, j in product(range(n), repeat=2)]
        for p in (4, 5, 6, 7, 9, 10):
            yield n, [e for e in latin if rng.randrange(10) < p]
        for _ in range(5):
            triples = list(product(range(n), repeat=3))
            rng.shuffle(triples)
            table = []
            for e in triples:
                if all(sum(a == b for a, b in zip(e, f)) < 2 for f in table):
                    table.append(e)
            yield n, table


def mat(n, entry):
    return [[entry(i, j) for j in range(n)] for i in range(n)]


def kernel(n, table):
    by_pair = {(y, z): x for x, y, z in table}
    assert len(by_pair) == len(table)
    pages = Counter()
    for (p, w), (l, v) in product(by_pair, repeat=2):
        if (p, v) in by_pair and (l, w) in by_pair:
            pages[by_pair[p, v], by_pair[l, v], by_pair[l, w], by_pair[p, w]] += 1
    J = mat(n, lambda i, j: 0)
    for (a, b, c, x), t in pages.items():
        for s in range(n):
            J[x][s] += t*pages[a, b, c, s]
    assert all(sum(row) <= n**4 for row in J)
    return J


def tr(A):
    return sum(row[i] for i, row in enumerate(A))


def mul(A, B):
    cols = list(zip(*B))
    return [[sum(a*b for a, b in zip(row, col)) for col in cols] for row in A]


def dot(A, B):
    return sum(a*b for row, col in zip(A, B) for a, b in zip(row, col))


def sub(A, ids):
    return [[A[i][j] for j in ids] for i in ids]


def returns(A, B, W, d, S):
    # A,B,W are multiplied by S. D has scale S^2.
    D = mul(A, B)
    BAB = mul(B, D)
    ret = tr(mul(D, D))
    assert dot(D, W)**4 <= tr(W)**2 * dot(W, W) * ret * S**4
    assert tr(BAB)**2 <= dot(B, B)*ret
    bad = sum(D[i][j] for i, j in product(range(len(D)), repeat=2) if d[i][j] < 0)
    positive = sum(d[i][j] == d[j][i] == 1 for i, j in product(range(len(D)), repeat=2))
    counts["noncommuting"] += D != list(map(list, zip(*D)))
    L = max((row[i] for i, row in enumerate(A)), default=0)
    for threshold in {0} | {row[i] for i, row in enumerate(BAB)}:
        ids = [i for i in range(len(D)) if BAB[i][i] <= threshold]
        assert (len(D)-len(ids))*threshold <= tr(BAB)
        U = mul(sub(A, ids), sub(B, ids))
        M = max((max(row) for row in U), default=0)
        assert M*M <= L*threshold
        assert tr(mul(U, U)) <= 2*M*bad + M*M*positive
        assert abs(dot(D, W)-dot(U, sub(W, ids))) <= 3*(len(D)-len(ids))*S**3
        counts["cutoffs"] += 1
    counts["restrictions"] += 1
    return D, bad


def box(n, f, P, Q):
    return sum(P[i][j]*Q[k][l] for i, j, k, l in product(range(n), repeat=4)
               if f[i][k]*f[i][l]*f[j][k]*f[j][l] < 0)


def test(n, table, P, Q, C):
    S = n**4
    R = range(n)
    xy = {(x, y): z for x, y, z in table}
    xz = {(x, z) for x, y, z in table}
    yz = {(y, z) for x, y, z in table}
    f = mat(n, lambda x, y: 1 if (x, y) in xy else -1)
    g = mat(n, lambda x, z: 1 if (x, z) in xz else -1)
    h = mat(n, lambda y, z: 1 if (y, z) in yz else -1)
    row_pos = sum(P[x][s] for x, y, z in table for s in R
                  if f[s][y] == g[s][z] == 1)
    col_pos = sum(Q[y][t] for x, y, z in table for t in R
                  if f[x][t] == h[t][z] == 1)
    opposite = sum(C[z][a] for x, y, z in table for a in R if g[x][a] == h[y][a])
    bad = energy = weight = middle = cov = 0
    witnesses = Counter()
    for z in R:
        ends = [(x, y) for x, y, u in table if z == u]
        if not ends:
            continue
        x, y = zip(*ends)
        m = len(x)
        A, B = sub(P, x), sub(Q, y)
        W = mat(m, lambda i, k: sum(C[z][a]*g[x[i]][a]*g[x[k]][a] for a in R))
        d = mat(m, lambda i, k: f[x[i]][y[k]])
        D, lost = returns(A, B, W, d, S)
        for drop in range(m):
            ids = [j for j in range(m) if j != drop]
            returns(*(sub(X, ids) for X in (A, B, W, d)), S)
        bad += lost
        cov += dot(W, W)
        weight += dot(D, W)
        middle += sum(C[z])*sum(sum(a)*sum(b) for a, b in zip(A, B))
        for i, k in product(range(m), repeat=2):
            energy += 2*D[i][k]*(sum(C[z])-W[i][k])
            if i != k and d[i][k] == d[k][i] == 1:
                edges = frozenset((x[a], y[b], xy[x[a], y[b]]) for a, b in product((i, k), repeat=2))
                assert len(edges) == 4 and sum(len({t[j] for t in edges}) for j in range(3)) <= 7
                witnesses[edges] += 1
            counts["end pairs"] += 1
    assert max(witnesses.values(), default=0) <= 12
    assert bad <= S*(row_pos+col_pos) + box(n, f, P, Q)
    assert 2*(middle-weight) == energy
    # Four vector differences w_i-w_j, w_j-w'_j, w'_j-w'_k, w'_k-w_k.
    assert energy <= 16*(S*(box(n, g, P, C)+box(n, h, Q, C)) + 2*S*S*opposite)
    assert cov <= S*sum(C[a][b]*g[x][a]*g[s][a]*g[x][b]*g[s][b]
                        for x, s, a, b in product(R, repeat=4))
    counts["ordered successes"] += sum(witnesses.values())
    counts["orientations"] += 1


for n, T in inputs():
    tabs = [[e[k:]+e[:k] for e in T] for k in range(3)]
    data = [kernel(n, t) for t in tabs]
    assert len(set(map(tr, data))) == 1
    for k in range(3):
        test(n, tabs[k], *(data[k:]+data[:k]))
    counts["tables"] += 1
print(sorted(counts.items()))
