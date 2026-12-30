"""Finite mod-p test for the normalized trilinear obstruction in §7."""
from collections import Counter
from itertools import product, permutations
from check_pinned_comparison import heisenberg, compose, inverse, normalized
from check_cyclic_subsquares import binary, bose


def reduced(n):
    first = tuple(range(n))
    cols = [{a} for a in first]
    table = [first]
    candidates = [[(i,)+p for p in permutations(x for x in first if x != i)
                   if all(v != j for j, v in enumerate(p, 1))] for i in first]

    def rows(i):
        if i == n:
            yield tuple(table)
            return
        for r in candidates[i]:
            if any(x in cols[j] for j, x in enumerate(r)):
                continue
            for j, x in enumerate(r):
                cols[j].add(x)
            table.append(r)
            yield from rows(i+1)
            table.pop()
            for j, x in enumerate(r):
                cols[j].remove(x)
    yield from rows(1)


def generate(t):
    A = normalized(t)
    return [[compose(inverse(A[0][y]), compose(A[u][y],
             compose(inverse(A[u][0]), A[0][0]))) for y in range(len(t))] for u in range(len(t))]


def rank(matrix, p):
    pivots = {}
    for row in matrix:
        v = list(row)
        for i in range(len(v)):
            z = v[i] % p
            if z == 0:
                continue
            if i not in pivots:
                h = pow(z, -1, p)
                pivots[i] = [x*h % p for x in v]
                break
            v = [(x-z*y) % p for x, y in zip(v, pivots[i])]
    return len(pivots)


def obstruction(n, gens):
    eye = list(range(n))
    base, inc = [], []
    for g in gens:
        for i in eye:
            r = [0]*n
            r[g[i]] += 1
            r[i] -= 1
            if i == 0:
                w = r
                inc.append(r)
            else:
                base.append([x-y for x, y in zip(r, w)])
    for p in (2, 3, 5, 7, 11, 13):
        if p > n or n % p:
            continue
        if rank(base, p) < rank(base+inc, p):
            return p
    return 0


def brute(n, gens):
    for p in (2, 3, 5):
        if p > n:
            continue
        for v in product(range(p), repeat=n-1):
            w = (0,)+v
            if any(w[g[0]] for g in gens) and all(
                    (w[g[i]]-w[i]-w[g[0]]) % p == 0 for g in gens for i in range(n)):
                return p
    return 0


def verify_generators(t, generators):
    n = len(t)
    I = tuple(range(n))
    # Derive R_s directly by looking up s in each column.
    cols = list(zip(*t))
    R = [tuple(col.index(s) for col in cols) for s in I]
    S = [compose(inverse(R[0]), perm) for perm in R]
    for u, y in product(I, repeat=2):
        g = generators[u][y]
        assert g == compose(inverse(S[y]), compose(S[t[u][y]], inverse(S[u])))
        assert g[S[u][y]] == inverse(S[y])[S[u][0]]
        if compose(S[y], S[u]) == compose(S[u], S[y]):
            assert g[S[u][y]] == S[u][y]
    # Check the free action hypothesis by closing the group while
    # rejecting any two distinct elements with the same image of zero.
    seen = {0: I}
    stack = [I]
    moves = set(g for row in generators for g in row)
    while stack:
        g = stack.pop()
        for h in moves:
            k = compose(g, h)
            if k[0] in seen:
                if seen[k[0]] != k:
                    return False
                continue
            if any(k[x] == x for x in I):
                return False
            seen[k[0]] = k
            stack.append(k)
    for p in S:
        q = I
        for j in range(1, n+1):
            q = compose(p, q)
            assert q in S
            if q == I:
                assert n % j == 0
                break
            assert all(q[x] != x for x in I)
        else:
            raise AssertionError("power closure")
    if n in (2, 3, 5, 7, 11, 13):
        assert moves == {I}
    return True


def sweep(n):
    tally = Counter()
    I = tuple(range(n))
    free = 0
    for t in reduced(n):
        generators = generate(t)
        free += verify_generators(t, generators)
        S = {g for row in generators for g in row}
        pin = any(all(g[x] == x for g in S) for x in I)
        S.discard(I)
        p = 0 if pin else obstruction(n, S)
        if n <= 5 and not pin:
            assert p == brute(n, S)
        if p:
            # First row/column normalized, so associativity means this
            # very table is a group table.
            assert all(t[t[i][j]][k] == t[i][t[j][k]]
                       for i, j, k in product(range(n), repeat=3))
            assert any(t[i][j] != t[j][i] for i, j in product(range(n), repeat=2))
        tally[pin, p] += 1
    print("order", n, "free actions", free)
    return tally


def groupcheck(H):
    n = len(H)
    M = generate(H)
    inv = [r.index(0) for r in H]
    for u, y in product(range(n), repeat=2):
        a = H[H[H[u][inv[y]]][inv[u]]][y]
        assert M[u][y] == tuple(H[v][a] for v in range(n))
    return obstruction(n, {g for row in M for g in row})


if __name__ == "__main__":
    for n, count in zip(range(2, 7), (1, 1, 4, 56, 9408)):
        tally = sweep(n)
        assert sum(tally.values()) == count
        print(n, dict(tally), flush=True)
    elements = list(permutations(range(3)))
    S3 = [[elements.index(compose(x, y)) for y in elements] for x in elements]
    assert groupcheck(S3) == 3 and groupcheck(heisenberg()) == 2
    print("noncommutative group checks passed")
