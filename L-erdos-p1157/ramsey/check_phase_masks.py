"""Exact tests of the subloop statements in phase-masks.md §§4–6."""
from itertools import product, permutations
from collections import Counter
from check_transport_characters import compose, reduced
from check_cyclic_subsquares import binary


def loop(t, a, b):
    # Relabel by the symbol at each base slice, putting t[a][b] first.
    n = len(t)
    z = t[a][b]
    syms = [z]+[x for x in range(n) if x != z]
    r = [row[b] for row in t]
    T = [[syms.index(t[r.index(i)][t[a].index(j)]) for j in syms] for i in syms]
    assert T[0] == list(range(n)) == [x[0] for x in T]
    return T


def combine(A, B):
    n = len(B)
    return [[n*A[i//n][j//n]+B[i % n][j % n] for j in range(len(A)*n)]
            for i in range(len(A)*n)]


def subloops(t):
    # In a finite loop, multiplication closure implies division closure.
    n = len(t)
    one = frozenset([0])
    todo = [one]
    seen = {one}
    for S in todo:
        yield S
        for a in range(n):
            if a in S:
                continue
            U = set(S)
            add = [a]
            while add:
                x = add.pop()
                if x in U:
                    continue
                U.add(x)
                for y in U:
                    if t[x][y] not in U:
                        add.append(t[x][y])
                    if t[y][x] not in U:
                        add.append(t[y][x])
            key = frozenset(U)
            if key not in seen:
                todo.append(key)
                seen.add(key)


def split(A, B):
    T = combine(A, B)
    n = len(B)
    r = Counter()
    for S in subloops(T):
        a = {x//n for x in S}
        b = {x % n for x in S}
        if len(S) == len(a)*len(b):
            r['split'] += 1
        else:
            assert len(S) == len(a) == len(b)
            g = {x % n: x//n for x in S}
            assert all(A[g[i]][g[j]] == g[B[i][j]] for i, j in product(b, repeat=2))
            r['forget'] += 1
    return r


def group_test():
    S = list(permutations(range(3)))
    G = [[S.index(compose(a, b)) for b in S] for a in S]
    T = combine(G, G)
    invol = {i for i in range(36) if T[i][i] == 0}
    odd = {i for i in range(36) if T[i][T[i][i]] == 0}
    tests = 0
    for H in subloops(T):
        N = H & odd
        size = len(H) & (-len(H))
        P = next(A for A in subloops(T) if A <= H & invol and len(A) == size)
        assert all(T[i][j] == T[j][i] for Z in (N, P) for i, j in product(Z, repeat=2))
        d = Counter(T[i][j] for i, j in product(N, P))
        assert set(d) == H and set(d.values()) == {len(N & P)}
        tests += 1
    return tests


if __name__ == "__main__":
    for t in reduced(4):
        assert all(t[x][y] == t[y][x] and t[x][t[y][z]] == t[t[x][y]][z]
                   for x, y, z in product(range(4), repeat=3))
    print("order-four groups checked")
    for n, m in [(3, 3), (3, 7), (7, 7)]:
        cnt = Counter()
        for a, b in product((0, 1), repeat=2):
            cnt.update(split(loop(binary(n), 0, a), loop(binary(m), 0, b)))
        print(n, m, dict(cnt), flush=True)
    print("subgroups of the square of S3", group_test())

