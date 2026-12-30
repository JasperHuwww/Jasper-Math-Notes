"""Exact finite checks for permuted tables, varying column models and block means."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from random import Random

rng = Random(7494238)
counts = Counter()


def transpose(a):
    return list(zip(*a))


def times(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in transpose(b)] for row in a]


def add(a, b, weight=1):
    return [[x+weight*y for x, y in zip(row, col)] for row, col in zip(a, b)]


def zero(d):
    return [[0]*d for _ in range(d)]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def moments(m, d):
    # m*H has integer entries. Sum conditional drift over all ordered transpositions.
    a = {}
    center = zero(d)
    for i, j in product(range(m), repeat=2):
        p = list(range(d))
        x, y = rng.sample(p, 2)
        p[x], p[y] = p[y], p[x]
        a[i, j] = [[int(v == u) for u in range(d)] for v in p]
        center = add(center, a[i, j])
    powers = {}
    for pi in permutations(range(m)):
        h = [[-x for x in row] for row in center]
        for i, j in enumerate(pi):
            h = add(h, a[i, j], m)
        powers[pi] = [h]
        for _ in range(5):
            powers[pi].append(times(powers[pi][-1], h))
    for k in (1, 2, 3):
        drift_sum = tr_sum = 0
        for pi, seq in powers.items():
            h = seq[0]
            tr_sum += trace(seq[2*k-1])
            drift = zero(d)
            for i, j in product(range(m), repeat=2):
                swap = list(pi)
                swap[i], swap[j] = swap[j], swap[i]
                seq2 = powers[tuple(swap)]
                diff = add(h, seq2[0], -1)
                drift = add(drift, diff)
                term = trace(times(diff, add(seq[2*k-2], seq2[2*k-2], -1)))
                prev = 2*d if k == 1 else trace(seq[2*k-3])+trace(seq2[2*k-3])
                assert 0 <= 2*term <= (2*k-1)*16*m*m*prev
                drift_sum += term
                counts["exchangeable terms"] += 1
            assert drift == [[2*m*x for x in row] for row in h]
        assert drift_sum == 4*m*tr_sum
        assert tr_sum <= len(powers)*d*(8*k*m**3)**k
        counts["moment sums"] += 1


def latin(n):
    rows, cols, syms = [rng.sample(range(n), n) for _ in range(3)]
    return [[cols[(rows[i]+s) % n] for i in range(n)] for s in syms]


def variable(m, r):
    h = rng.randrange(1, m+1)
    c = [set(rng.sample(range(m), h)) for x in range(r)]
    mask = {(x, y, j): rng.randrange(4) != 0
            for x, y, j in product(range(r), range(r), range(m))}
    g = {(i, x, j, y): int(i in c[x] and mask[x, y, j] and rng.randrange(3) != 0)
         for i, x, j, y in product(range(m), range(r), range(m), range(r))}
    for base in latin(m):
        match = [latin(r) for _ in base]
        a = {(x, y, j): F(rng.randrange(6), 5)*mask[x, y, j] for x, y, j in mask}
        for t in range(r):
            pk = {}
            z = [[match[j][t][x] for j in range(m)] for x in range(r)]
            rr = {}
            for x in range(r):
                w = [F(m*g[base.index(j), x, j, z[x][j]], h) for j in range(m)]
                d = [[mask[u, z[x][j], j] for j in range(m)] for u in range(r)]
                for u in range(r):
                    pk[x, u] = sum(v*b for v, b in zip(w, d[u]))/m
                    rr[x, u] = [a[x, z[x][j], j]*d[u][j] for j in range(m)]
                for _ in range(4):
                    b = [rng.choice([-1, 1]) for _ in range(r)]
                    alpha = rng.choice([-1, 1])
                    test = [alpha+F(sum(b[u]*d[u][j] for u in range(r)), r)
                            for j in range(m)]
                    sep = sum(w[j]*test[j]-d[x][j]*max(0, test[j]) for j in range(m))
                    signed = [F(m*int(base.index(j) in c[x]), h)-1 for j in range(m)]
                    up = sum(signed[j]*d[x][j]*max(0, test[j]) for j in range(m))
                    assert sep <= up
                    for degree in (0, 1, 2):
                        v = sum(signed[j]*d[x][j]*(test[j]-alpha)**degree for j in range(m))
                        rhs = 0
                        for tup in product(range(r), repeat=degree):
                            val = [signed[j]*d[x][j] for j in range(m)]
                            for u in tup:
                                val = [v0*z0 for v0, z0 in zip(val, d[u])]
                            rhs += abs(sum(val))
                        assert abs(v)*r**degree <= rhs
                        counts["dual monomials"] += 1
            for x, u in product(range(r), repeat=2):
                direct = sum(g[i, x, base[i], z[x][base[i]]]*g[l, u, base[l], z[u][base[l]]]
                             *mask[x, z[u][base[l]], base[l]]*mask[u, z[x][base[i]], base[i]]
                             for i, l in product(range(m), repeat=2))
                assert pk[x, u]*pk[u, x] == F(direct, h*h)
                same = sum(a[x, z[x][j], j]*a[u, z[x][j], j]
                           *a[x, z[u][j], j]*a[u, z[u][j], j] for j in range(m))
                p, q = rr[x, u], rr[u, x]
                assert same <= sum(xx*yy for xx, yy in zip(p, q))
                assert same**2 <= sum(p)*sum(q)
                counts["distinct matching products"] += 1


def crossing(m, r):
    base = latin(m)
    # Pairs of independent block options at each base letter with generally biased marginals.
    options = [[latin(r), latin(r)] for _ in base]
    f = {(i, x, j, y): rng.choice([-1, 1])
         for i, x, j, y in product(range(m), range(r), range(m), range(r))}
    k = {key: rng.choice([-1, 1]) for key in f}
    for s, move in enumerate(base):
        for t in range(r):
            opts = [z[t] for z in options[s]]
            # The positive pairing is over augmented rows and columns, including repeats.
            aug = {(i, x, j, y, a, b):
                   f[i, x, j, y]*k[move.index(j), opts[b].index(y), move[i], opts[a][x]]
                   for i, x, j, y in f for a, b in product(range(2), repeat=2)}
            z2 = list(product(range(m), range(r), range(2)))
            mat = [[aug[i, x, j, y, a, b] for j, y, b in z2] for i, x, a in z2]
            lhs = sum(v*v for row in times(mat, transpose(mat)) for v in row)
            rhs = sum(v*v for row in times(transpose(mat), mat) for v in row)
            assert lhs == rhs and lhs >= len(z2)**3
            counts["augmented boxes"] += 1
            for i, u, j, v in product(range(m), repeat=4):
                cells = [move[i], move[u], j, v]
                if len(set(cells)) < 4:
                    continue
                x, xx, y, yy = [rng.randrange(r) for _ in range(4)]

                def term(a, aa, b, bb):
                    return (aug[i, x, j, y, a, b]*aug[u, xx, j, y, aa, b]
                            *aug[i, x, v, yy, a, bb]*aug[u, xx, v, yy, aa, bb])

                blocksum = sum(term(*(bits[c] for c in cells))
                               for bits in product(range(2), repeat=m))
                independent = sum(term(*bits) for bits in product(range(2), repeat=4))
                assert blocksum*16 == independent*(2**m)
                counts["independent moves"] += 1
        for i, u, j, v in product(range(m), repeat=4):
            if i != u and j != v:
                assert sum(len({q[i], q[u], j, v}) < 4 for q in base) <= 4
                counts["skipped transitions"] += 1


if __name__ == "__main__":
    for m in range(2, 6):
        moments(m, 4)
        for r in range(1, 5):
            variable(m, r)
    for m in (4, 5):
        for r in (2, 3, 4):
            crossing(m, r)
    print(dict(counts))
