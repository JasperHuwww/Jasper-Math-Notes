"""Finite identities for comparison-parity and comparison-saturation."""
from collections import Counter, defaultdict
from itertools import product
from math import prod, factorial
from random import Random

rng = Random(12223)
stats = Counter()


def table(n, density):
    rows = rng.sample(range(n), n)
    cols = rng.sample(range(n), n)
    return [{x: (rows[x]+cols[t]) % n for x in range(n)
             if rng.random() < density} for t in range(n)]


def local(n, N, A, D):
    # N is the first matching at t, A[z] the inverse labeling on the second.
    def q(z, x, y):
        return 2*D[A[z][x]][N[y]]-1

    root = Counter()
    direct = opposite = square = 0
    for x in N:
        paths = defaultdict(list)
        for z, matching in enumerate(A):
            if x not in matching or q(z, x, x) < 0:
                continue
            for y in N.keys() & matching.keys():
                if q(z, y, x) == 1:
                    paths[y].append(z)
        assert sum(map(len, paths.values())) == len({
            (A[z][x], A[z][y]) for y, zs in paths.items() for z in zs})
        for y, u in product(paths, repeat=2):
            left, right = paths[y], paths[u]
            assert len({A[z][y] for z in left}) == len(left)
            signs = {z: q(z, x, u)*q(z, y, u) for z in left}
            back = {w: q(w, x, y)*q(w, u, y) for w in right}
            W = [z for z in left if q(z, x, u) == q(z, y, u) == 1]
            V = [w for w in right if q(w, x, y) == q(w, u, y) == 1]
            assert 4*len(W) == len(left)+sum(signs.values())+sum(
                q(z, x, u)+q(z, y, u) for z in left)
            direct += len(W)*len(V)
            for z, w in product(W, V):
                root[A[z][x], A[z][y], A[w][x], A[w][u]] += 1
            b = sum(signs[z] == back[w] for z,w in product(left, right))
            diag = sum(signs[z] == back[z] for z in signs.keys() & back.keys())
            assert min(len(left),len(right))*diag <= 3*b
            opposite += 2*b
            square += len(left)*len(right) + sum(signs.values())*sum(back.values())
            stats['diagonal comparisons'] += len(signs.keys() & back.keys())
            stats['path pairs'] += len(left)*len(right)
    assert direct == sum(root.values())
    assert opposite == square
    assert sum(root.values())**3 <= n**8*sum(a**3 for a in root.values())
    stats['instances'] += 1


def test_products():
    # One shared position, with independently evaluated matrix entries.
    L = (0,1,2,3)
    M = (0,4,5,6)
    for bits in product((-1,1), repeat=7):
        a = dict(enumerate(bits))
        S = [[1 for _ in range(7)] for _ in range(7)]
        for i in range(7):
            for j in range(i):
                S[i][j] = rng.choice((-1,1))
                S[j][i] = -a[i]*a[j]*S[i][j]
        assert prod(S[i][j]*S[j][i] for i,j in product(L,M)) == -1
        stats['switched signs'] += 1
    for _ in range(2000):
        # The intermediate symbol's image need only be known on the common rows.
        n = 11
        common = rng.sample(range(n), 7)
        w = [[rng.choice((-1,1)) for _ in range(n)] for _ in range(n)]
        z, zp = [], []
        for Q in (z, zp):
            a,b = [[rng.choice((-1,1)) for _ in range(n)] for _ in range(2)]
            for y in range(n):
                Q.append([a[y]*b[u]*w[u][y] if u in common else rng.choice((-1,1))
                          for u in range(n)])
        x,y = rng.sample(range(n), 2)
        assert len({z[x][u]*z[y][u]*zp[x][u]*zp[y][u] for u in common}) == 1
        stats['intermediate products'] += 1


def test_loads(n):
    A = table(n,1)
    all_lists = defaultdict(list)
    for x,y,z,w in product(range(n), repeat=4):
        L = (A[z][x], A[z][y], A[w][x], A[w][y])
        all_lists[L[0]].append((L,(x,z)))
    loads = defaultdict(Counter)
    refs = Counter()
    for lists in all_lists.values():
        for (L,pos),(M,_) in product(lists, repeat=2):
            J = L+M[1:]
            refs[pos] += 1
            for r in range(7):
                for s in range(r):
                    loads[r,s][J[r],J[s]] += 1
            stats['glued arrays'] += 1
    assert max(refs.values()) <= n**5
    assert max(max(cnt.values()) for cnt in loads.values()) <= n**5
    for i in range(n):
        assert len({next(x for x,j in m.items() if i == j) for m in A}) == n


if __name__ == '__main__':
    for bits in product((0,1),repeat=9):
        local(3, table(3,1)[0], table(3,1), [bits[i:i+3] for i in range(0,9,3)])
    for n in (4,5,7,9):
        for _ in range(100):
            local(n,table(n,.8)[0],table(n,.8),
                  [[rng.randrange(2) for _ in range(n)] for _ in range(n)])
    test_products()
    for n in (2,3,4,5):
        test_loads(n)
    for m in (2,4,9):
        for a in (4,6,9):
            for r in range(1,5):
                inj = factorial(a)//factorial(a-r)
                assert (a*m)**(2*r)*m*inj**2 == m**(2*r-1)*inj**2*(m*a**r)**2
                stats['group moments'] += 1
    print(dict(stats))
