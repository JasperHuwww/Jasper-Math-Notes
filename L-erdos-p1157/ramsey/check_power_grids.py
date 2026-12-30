"""Finite integer checks of power-grids.md and doubled-rows.md."""
from collections import Counter
from itertools import product
from random import Random

from check_cyclic_subsquares import divisions
from check_product_steps import dihedral

stats = Counter()
rng = Random(1157824)


def chein_dihedral(q):
    base = dihedral(q)
    k = len(base)
    inv = [r.index(0) for r in base]

    def mul(i, j):
        a, b = i % k, j % k
        if i < k:
            return base[a][b] if j < k else base[b][a]+k
        return base[a][inv[b]]+k if j < k else base[inv[b]][a]

    dom = range(2*k)
    T = [[mul(i, j) for j in dom] for i in dom]
    for a, u, v in product(dom, repeat=3):
        assert T[T[a][u]][T[v][a]] == T[T[a][T[u][v]]][a]
        stats['moufang'] += 1
        stats['nonassoc'] += int(T[T[a][u]][v] != T[a][T[u][v]])
    return T


def check_array(q):
    T = chein_dihedral(q)
    left, right = divisions(T)
    dom = range(len(T))
    inv = [row.index(0) for row in T]
    roots = {d: {d*p % q: p for p in range(1, q)} for d in range(1, 9)}
    assert all(len(r) == q-1 for r in roots.values())
    for a, p in product(dom, range(1, q)):
        D = [left[a][T[T[a][p]][w]] for w in dom]
        power = list(dom)
        for i in range(9):
            row = T[a][i*p % q]
            assert [T[a][c] for c in power] == T[row]
            stats['row_powers'] += 1
            if i:
                assert roots[i][T[inv[a]][row]] == p
            power = [D[c] for c in power]
    for _ in range(12000):
        a, p, w = rng.choice(dom), rng.randrange(1, q), rng.choice(dom)
        X = [T[a][p*i % q] for i in range(4)]
        Y = [T[T[p*j % q][w]][a] for j in range(4)]
        Z = [T[T[a][T[p*k % q][w]]][a] for k in range(7)]
        assert [len(set(v)) for v in (X, Y, Z)] == [4, 4, 7]
        for i, j in product(range(4), repeat=2):
            assert T[X[i]][Y[j]] == Z[i+j]
            stats['entries'] += 1
            stats['wrong_parens'] += int(T[X[i]][T[p*j % q][T[w][a]]] != Z[i+j])
        d = rng.randrange(1, 4)
        i, j = rng.randrange(4-d), rng.randrange(4-d)
        p0 = roots[d][T[inv[X[i]]][X[i+d]]]
        a0 = right[p0*i % q][X[i]]
        w0 = left[p0*j % q][right[a0][Y[j]]]
        assert (a, p, w) == (a0, p0, w0)
        stats['recovery'] += 1
    for h in range(3, 17):
        b = (h+1)//2
        cells = [(x, y, x+y) for y in range(b) for x in range(2)][:h]
        assert sum(len(set(axis)) for axis in zip(*cells)) == h+3
        stats['spans'] += 1


def check_doubling(q):
    T = dihedral(q)
    inv = [r.index(0) for r in T]
    dom = range(len(T))
    for a, g, z in product(dom, repeat=3):
        a0 = T[a][inv[g]]
        a1 = T[a][g]
        a2 = T[a1][g]
        b = T[inv[a]][z]
        c = T[g][b]
        assert T[a0][c] == T[a][b] == z
        assert T[a1][b] == T[a][c]
        assert T[a1][c] == T[a2][b]
        assert T[inv[a0]][z] == c
        assert T[c][inv[b]] == g
        stats['label_changes'] += 1
        stats['wrong_side'] += int(T[b][g] != c)
    for i, j, k, l in product((0, 1), repeat=4):
        # If either row chooses the same copy then both opposite
        # column-symbol pairs at that row are already covered.
        row_flips = i != j and k != l
        # At the shared symbol exactly one opposite cell must be present.
        symbol_flip = (i == j) != (k == l)
        assert not (row_flips and symbol_flip)
        stats['double_bits'] += 1


if __name__ == '__main__':
    for prime in (11, 13, 17):
        check_array(prime)
    check_doubling(7)
    assert all(stats[k] for k in ('wrong_side', 'wrong_parens', 'nonassoc'))
    print(dict(stats))

