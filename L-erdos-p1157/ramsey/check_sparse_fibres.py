"""Independent finite checks for sparse-fibres.md."""
from itertools import permutations, product, combinations
from check_ternary_quotient import forms, binary, extension, bose, combine


def vector_test(N):
    probs = [(i, j, N-i-j) for i in range(N+1) for j in range(N-i+1)]
    checked = passed = 0
    triples = list(permutations(range(3)))
    for a, b, c in product(probs, repeat=3):
        checked += 1
        if all(a[i]*b[j] == a[i]*c[k] == b[j]*c[k] for i, j, k in triples):
            passed += 1
            if max(a) < N:
                assert a == b == c and all(3*x == N for x in a)
            else:
                assert max(b) == max(c) == N
                assert (a.index(N)+b.index(N)+c.index(N)) % 3 == 0
    assert passed == 9+int(N % 3 == 0)
    return checked


def select(A):
    fs = forms(A)
    n = len(A)
    zero = (0,)*n
    residual = fs-{zero}
    used = []
    while residual:
        x = next(i for i in range(n) if any(f[i] for f in residual))
        used.append(tuple(sorted([0, x, A[0][x]])))
        residual = {f for f in residual if f[x] == 0}
    assert len(set(used)) == len(used)
    assert 3**len(used) == len(fs) <= n
    for f in fs-{zero}:
        assert any(len({f[i] for i in block}) == 3 for block in used)
    if not used:
        used = [(0, 1, A[0][1])]
    print("base", n, "forms", len(fs), "selected", used)
    return used


def sections(A, B):
    n, m = len(A), len(B)
    count = 0
    for f in forms(A):
        if not any(f):
            continue
        x = f.index(1)
        s = 0, x, A[0][x]
        for g in forms(B):
            for cx, cy in product(range(3), repeat=2):
                cz = (-cx-cy) % 3
                for a, b, c in permutations(range(3)):
                    X = [s[(a-cx-g[u]) % 3] for u in range(m)]
                    Y = [s[(b-cy-g[u]) % 3] for u in range(m)]
                    Z = [s[(c-cz-g[u]) % 3] for u in range(m)]
                    for u, v in product(range(m), repeat=2):
                        assert A[X[u]][Y[v]] == Z[B[u][v]]
                        count += 1
    return count


if __name__ == "__main__":
    print("proportion tests", sum(vector_test(k) for k in range(1, 11)))
    A, B, C = binary(3), bose(3), extension()
    for table in (binary(7), bose(5), B, C, combine(A, B), combine(B, B)):
        select(table)
    print("shifted sections", sum(sections(t, u) for t, u in (
        (B, A), (A, C), (C, B), (B, B))))

