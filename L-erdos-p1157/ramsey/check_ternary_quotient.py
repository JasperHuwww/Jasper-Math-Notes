"""Exact finite tests for ternary-quotient.md. All matrices here are small."""
from itertools import product, combinations
from check_cyclic_subsquares import binary, bose, divisions


def extension():
    # Three Fano systems joined by the Latin law x+y+z=0 modulo seven.
    t = binary(7)
    def val(x, y):
        a, b = divmod(x, 7)
        c, d = divmod(y, 7)
        return 7*((-a-c) % 3)+(t[b][d] if a == c else (-b-d) % 7)
    return [[val(x, y) for y in range(21)] for x in range(21)]


def combine(A, B):
    b = len(B)
    return [[b*A[x][u]+B[y][v] for u, v in product(range(len(A)), range(b))]
            for x, y in product(range(len(A)), range(b))]


def forms(t):
    # Solve f(0)=0 and all f(x)+f(y)+f(z)=0 by elimination over F_3.
    n = len(t)
    pivot = {0: [1]+[0]*(n-1)}
    for x, y in combinations(range(n), 2):
        z = t[x][y]
        if y >= z:
            continue
        r = [int(i in (x, y, z)) for i in range(n)]
        for j in range(n):
            if r[j] == 0:
                continue
            if j not in pivot:
                pivot[j] = [r[j]*v % 3 for v in r]
                break
            r = [(u-r[j]*v) % 3 for u, v in zip(r, pivot[j])]
    free = sorted(set(range(n))-pivot.keys())
    out = []
    for v in product(range(3), repeat=len(free)):
        a = [0]*n
        for i, j in zip(free, v):
            a[i] = j
        for j in sorted(pivot, reverse=True):
            a[j] = -sum(x*y for x, y in zip(a, pivot[j])) % 3
        assert all((a[i]+a[j]+a[t[i][j]]) % 3 == 0 for i, j in product(range(n), repeat=2))
        if any(a):
            assert all(a.count(i)*3 == n for i in range(3))
        out.append(tuple(a))
    return set(out)


def orbits(t):
    # R_z R_0 suffice to generate all even translations.
    n = len(t)
    assert divisions(t) == (t, t)
    gens = [[t[z][t[0][i]] for i in range(n)] for z in range(n)]
    missing = set(product(range(n), repeat=2))
    sizes = []
    while missing:
        start = missing.pop()
        seen = [start]
        for x, y in seen:
            for g in gens:
                v = g[x], g[y]
                if v in missing:
                    missing.remove(v)
                    seen.append(v)
        sizes.append(len(seen))
    return sorted(sizes)


def section(A, C):
    a, c = len(A), len(C)
    T = combine(A, C)
    fa, fc = forms(A), forms(C)
    predicted = {tuple((x+y) % 3 for x in u for y in v) for u, v in product(fa, fc)}
    assert forms(T) == predicted
    tests = 0
    for u, v in product(fa, fc):
        if not any(u):
            continue
        for x, y in product(range(a), repeat=2):
            if (u[x], u[y]) != (0, 1):
                continue
            s = (x, y, A[x][y])
            F = [[c*s[(i-v[z]) % 3]+z for z in range(c)] for i in range(3)]
            assert len(set(sum(F, []))) == 3*c
            for i, j, p, q in product(range(3), range(3), range(c), range(c)):
                assert T[F[i][p]][F[j][q]] == F[(-i-j) % 3][C[p][q]]
                tests += 1
    print("product", a, c, "forms", len(predicted), "section checks", tests)
    return tests


if __name__ == "__main__":
    A, C, B, D = extension(), binary(3), bose(5), bose(3)
    for t, target in [(C, 3), (binary(7), 1), (binary(15), 1), (B, 1), (D, 9), (A, 3)]:
        assert len(forms(t)) == target
        print("order", len(t), "normalized forms", target, "pair orbits", orbits(t))
    print("section total", sum(section(P, Q) for P, Q in [(A, C), (D, C), (C, B), (D, D)]))
