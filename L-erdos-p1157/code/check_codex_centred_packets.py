"""Exact checks for centred-packets.md, using integer denominators throughout."""
from itertools import product
from random import Random
from collections import Counter

rng = Random(1157409)
stats = Counter()


def gram(F):
    return [[sum(x*y for x, y in zip(row, other)) for other in F] for row in F]


def tr(F):
    return list(zip(*F))


def norm(A):
    return sum(x*x for row in A for x in row)


def signed_matrix(n):
    return [[rng.choice([-1, 0, 1]) for _ in range(n)] for _ in range(n)]


def centred(n):
    X = range(n)
    f, v = signed_matrix(n), signed_matrix(n)
    a, d = gram(f), gram(tr(v))
    sum_z = sum_exp = sum_box = sum_main = masks = 0
    m = rng.randint(1, n)
    for _ in range(m):
        P, Q = (rng.sample(X, n) for _ in range(2))
        A = [[f[i][j]*v[Q[j]][P[i]] for j in X] for i in X]
        G = gram(A)
        sum_box += norm(G)
        w, t = (rng.choices([-1, 1], k=n) for _ in range(2))
        h = sum(w[i]*t[j]*A[i][j] for i, j in product(X, repeat=2))
        assert h**4 <= n**4*norm(G)
        masks += h
        for i, I in product(X, repeat=2):
            left = [n*f[i][j]*f[I][j]-a[i][I] for j in X]
            right = [n*v[y][P[i]]*v[y][P[I]]-d[P[i]][P[I]] for y in X]
            assert sum(left) == sum(right) == 0
            raw_z = sum(left[j]*right[Q[j]] for j in X)
            base = n*a[i][I]*d[P[i]][P[I]]
            assert n*n*G[i][I] == raw_z+base
            kernel = sum(left[j]*left[J]*right[Q[j]]*right[Q[J]]
                         for j, J in product(X, repeat=2))
            assert kernel == raw_z**2
            sum_main += base**2
            sum_z += kernel
            sum_exp += (raw_z+base)**2
            stats['centred pair squares'] += 1
    assert sum_exp == n**4*sum_box
    assert sum_main <= m*n**4*min(norm(a), norm(d))
    assert (sum_exp-sum_main-sum_z)**2 <= 4*sum_main*sum_z
    assert masks**4 <= m**3*sum_exp
    stats['movement samples'] += 1


def packets(n):
    X = range(n)
    p, q = (rng.sample(X, n) for _ in range(2))
    E = {(i, j): (p[i]+q[j]) % n for i, j in product(X, repeat=2)
         if rng.random() < .72}
    groups = {}
    for cell, s in E.items():
        key = s, rng.randrange(3)
        groups.setdefault(key, []).append(cell)
    X0 = set(rng.sample(X, rng.randint(1, n)))
    a = len(X0)
    part = {i: rng.randrange(2) for i in X0}
    p0 = [sum((i, j) in E for i in X0) for j in X]
    # The next averaging denominators divide a!.
    den = 1
    for i in range(1, a+1):
        den *= i
    p0 = [v*(den//a) for v in p0]
    p1 = {(i, j): den*sum((k, j) in E for k in X0 if part[k] == part[i]) //
          sum(part[k] == part[i] for k in X0) for i, j in product(X0, X)}
    lifted = set()
    actual = raw0 = raw1 = repeated = squares = 0
    at_cell_1, at_cell_4 = Counter(), Counter()
    for (s, _), cells in groups.items():
        M = dict(cells)
        missing = sorted(set(X)-set(M.values()))
        rng.shuffle(missing)
        M.update(zip(sorted(set(X)-set(M)), missing))
        assert len(set(M.values())) == n
        cells = [(i, j) for i, j in cells if i in X0]
        squares += sum(p0[j] for i, j in cells)**2
        for (i, l), (k, j) in product(cells, repeat=2):
            assert M[i] == l and M[k] == j
            at_cell_1[i, j] += 1
            at_cell_4[k, l] += 1
            raw0 += p0[j]*p0[l]
            raw1 += p1[i, j]*p1[k, l]
            if (i, j) not in E or (k, l) not in E:
                continue
            assert E[k, j] == E[i, l] == s
            if (i == k):
                assert j == l
                repeated += 1
            else:
                assert len({E[i, l], E[i, j], E[k, l], E[k, j]}) <= 3
                stats['nontrivial boxes'] += 1
            key = i, k, j, l
            assert key not in lifted
            lifted.add(key)
            actual += 1
    assert repeated <= n*n
    assert max([0]+list(at_cell_1.values())+list(at_cell_4.values())) <= a
    assert raw0 == squares
    assert abs(raw1-raw0) <= 2*a*den*sum(abs(p1[i, j]-p0[j]) for i, j in p1)
    assert raw0*len(groups) >= (sum(p0[j] for i, j in E if i in X0))**2
    assert actual <= sum((i, j) in E and (k, l) in E and (i, l) in E
                         and (k, j) in E and E[i, l] == E[k, j]
                         for i, k, j, l in product(X0, X0, X, X))
    stats['partial boards'] += 1


if __name__ == '__main__':
    for n in range(2, 12):
        for _ in range(32):
            centred(n)
            packets(n)
    print(dict(stats))
