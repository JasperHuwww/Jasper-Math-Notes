"""Small crossing matrices and common spectral restrictions in opposite-lifts.md."""
from collections import Counter
from itertools import product, permutations
from math import sqrt, factorial, comb
from random import Random
from check_codex_sector_counting import eigenvalues, near

tot = Counter()
rng = Random(6210230)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mv(a, x):
    return [dot(row, x) for row in a]


def gram(a):
    return [[dot(u, v) for v in a] for u in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def reconstruct(spec, fun):
    return [[sum(fun(v)*x[i]*x[j] for v, x in spec)
             for j in range(len(spec))] for i in range(len(spec))]


def check(n, triples, s):
    m = n*n
    ii = range(m)
    e = {x*n+y for x, y, z in triples}
    M = [{x: y for x, y, z in triples if z == i} for i in range(n)]
    moves = [(x*n+v, u*n+y, i) for i, a in enumerate(M)
             for x, y in a.items() for u, v in a.items() if x != u]
    assert len({(i, j) for i, j, _ in moves}) == len(moves)
    q = sum(i in e and j in e for i, j, _ in moves)
    M0 = sum(i in s for i, j, _ in moves)
    assert M0 == sum(x in a and y in a.values() and a[x] != y
                     for i in s for x, y in [divmod(i, n)] for a in M)
    if not q and M0:
        tot['free with a triangle'] += 1
    H = 0
    Y = [[0.]*m for _ in ii]
    sign_count = 0
    for signs in product([-1, 1], repeat=n):
        sign_count += 1
        b = [[0]*m for _ in ii]
        for i, j, z in moves:
            b[i][j] = signs[z]
        b2 = gram(b)
        H += sum(dot(row, row) for row in b2)
        spec = eigenvalues([row[:] for row in b], True)
        pos = reconstruct(spec, lambda x: max(0., x))
        neg = reconstruct(spec, lambda x: max(0., -x))
        cap = reconstruct(spec, lambda x: min(1., abs(x)/sqrt(n)))
        for i in ii:
            for j in ii:
                near(pos[i][j]-neg[i][j], b[i][j])
                Y[i][j] += cap[i][j]/2**n
        near(sum(dot(pos[i], neg[i]) for i in ii), 0)
        if M0:
            k = [[(pos[i][j]+neg[i][j])/2 if i in s and j in s else 0
                  for j in ii] for i in ii]
            k2 = gram(k)
            assert trace(k2)+1.e-8 >= M0**2/(4*len(moves))
            theta = (M0/n**3)**2/32
            J = [[k2[i][j]-theta*(b2[i][j]+n*(i == j)
                   +(sum(b[i][a]*b[j][a] for a in e)*n**3/q if q else 0))
                   if i in s and j in s else 0. for j in ii] for i in ii]
            dirs = eigenvalues(J, True)
            assert sum(v > 1.e-10 for v, _ in dirs) > 0
            for v, w in dirs:
                if v <= 1.e-10:
                    continue
                out = mv(k, w)
                p = mv(pos, w)
                r = mv(neg, w)
                assert dot(p, p)+dot(r, r) <= dot(out, out)/theta+1.e-7
                for i in s:
                    near(p[i]+r[i], 2*out[i])
                if not q:
                    for i in e:
                        near(p[i], r[i])
                    tot["exact lift directions"] += 1
                tot["positive directions"] += 1
        tot["signings"] += 1
    assert H <= 3*n**4*sign_count
    # E min(|Z|,1) dominates c^2/4 on the full high-degree subspace.
    counts = Counter(i for i, _, _ in moves)
    for d in range(1, n+1):
        sel = [i for i in e if counts[i] >= d]
        if sel:
            vals = eigenvalues([[Y[i][j] for j in sel] for i in sel])
            assert min(vals) >= (d/n)**2/4-1.e-9
            tot["degree slices"] += 1
    tot["boards"] += 1


def word_check():
    for k in range(2, 66, 2):
        for l in [k, k+1, 11*k, 256*k]:
            raw = 4**k * factorial(k) * sum(comb(l, r) for r in range(1, k//2+1))
            assert raw <= 8**k * (k*l)**(k//2)
            tot["trace estimates"] += 1


if __name__ == "__main__":
    for n in range(2, 6):
        base = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        choices = range(6 if n < 5 else 3)
        for t in choices:
            table = [e for e in base if t == 0 or rng.random() < .61]
            check(n, table, {x*n+y for x, y, z in table if t <= 1 or rng.randrange(3)})
    triangle = [(0, 0, 1), (0, 1, 0), (1, 0, 0)]
    for p in permutations(range(3)):
        for t in range(4):
            part = [tuple(e[i] for i in p) for e in triangle]
            check(2, part, {x*2+y for x, y, z in part if x*2+y != t})
    word_check()
    print(dict(tot))
