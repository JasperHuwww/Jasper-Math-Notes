"""Local checks for the cut defect and signed separation. No numerical SVD."""
from collections import Counter
from itertools import permutations, product
from random import Random
from check_codex_latin_tensors import octs

stats = Counter()
rng = Random(197431)


def matching_checks(n):
    cells = n*n
    bits = [bin(i).count("1") for i in range(1 << cells)]
    masks = [(sum(1 << (i*n+j) for i, j in product(range(n), repeat=2)
                  if u >> i & 1 and w >> j & 1), bits[u]+bits[w]-n)
             for u, w in product(range(1 << n), repeat=2)]
    perms = [sum(1 << (i*n+j) for i, j in enumerate(p)) for p in permutations(range(n))]
    m = [max(bits[g & p] for p in perms) for g in range(1 << cells)]
    for g in range(1 << cells):
        deletion = [0]*(bits[g]+1)
        cut = [0]*(bits[g]+1)
        h = g
        while True:
            d = bits[g]-bits[h]
            deletion[d] = max(deletion[d], n-m[h])
            stats["subgraphs"] += 1
            if h == 0:
                break
            h = (h-1) & g
        for rect, deficit in masks:
            d = bits[rect & g]
            cut[d] = max(cut[d], deficit)
        for d in range(bits[g]+1):
            assert max(cut[:d+1]) == deletion[d]
            stats["matching budgets"] += 1


def rk(A):
    # Exact rational rank by primitive integer row elimination.
    from math import gcd
    spans = {}
    for row in A:
        u = row[:]
        for j in range(len(u)):
            if not u[j]:
                continue
            if j not in spans:
                spans[j] = u
                break
            v = spans[j]
            u = [v[j]*x-u[j]*y for x, y in zip(u, v)]
            g = gcd(*u)
            if g:
                u = [x//g for x in u]
    return len(spans)


def gap(p, trials):
    m = p*p
    n = 3*m
    def val(x, y):
        i, u = divmod(x, p)
        j, v = divmod(y, p)
        return p*((i+j) % p)+(u+v+i*i*j) % p
    L = {(x, y): val(x, y) for x, y in product(range(m), repeat=2)}
    T = {}
    for (x, y), z in L.items():
        T[x, 2*m+y] = T[2*m+x, y] = z
        T[m+x, 2*m+y] = m+z
        T[2*m+x, m+y] = 2*m+z
        if z == 0:
            T[m+x, m+y] = z
    assert len(T) == 4*m*m+m
    B = [(x, y, z) for (x, y), z in T.items()]
    for i in range(3):
        assert min(Counter(t[i] for t in B)[v] for v in range(n)) >= m
        assert len({(t[i], t[(i+1) % 3]) for t in B}) == len(B)
    if p == 3:
        count = octs(m, L)
        assert count*p**3 == (p**3-(p-1)**3)*m**5
        assert octs(n, T) <= 5**8*count
        stats["octahedron checks"] += 2
    for _ in range(trials):
        signs = [rng.choice((-1, 1)) for _ in range(n)]
        A = [[0]*n for _ in range(n)]
        for x, y, z in B:
            A[x][y] = signs[z]
        k = rk([[signs[L[x, y]] for y in range(m)] for x in range(m)])
        before = rk(A)
        assert before >= 2*k+m
        for i, j in product(range(m, 2*m), repeat=2):
            A[i][j] = 0
        after = rk(A)
        assert 2*k <= after <= 2*m
        if k == m:
            assert before-after == m
            stats["full one-third losses"] += 1
        stats["signed gaps"] += 1


if __name__ == "__main__":
    for n in (1, 2, 3):
        matching_checks(n)
    gap(3, 80)
    gap(5, 6)
    assert stats["full one-third losses"]
    print(dict(stats))
