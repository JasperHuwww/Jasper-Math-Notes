"""Exact finite accounting for directed-support.md. No asymptotic solver."""

from itertools import product
from random import Random

SEED = 1157279
rng = Random(SEED)


def cut(a):
    return max(sum(abs(sum(r*s for r, s in zip(row, signs))) for row in a)
               for signs in product((-1, 1), repeat=len(a)))


def matrix_tests():
    spill = splice = profiles = 0
    for n in range(2, 8):
        pts = range(n)
        pairs = list(product(pts, repeat=2))
        for _ in range(24):
            # Profile scale 1/8, including the half cap.
            p = [[rng.randrange(5) for j in pts] for i in pts]
            r = [[p[i][j]*p[j][i] for j in pts] for i in pts]
            d = [[int(i != j and rng.randrange(8) < p[i][j]) for j in pts] for i in pts]
            L = [[int(d[i][j] and rng.randrange(8) < p[j][i]) for j in pts] for i in pts]
            err = [[64*L[i][j]-r[i][j] for j in pts] for i in pts]
            Delta = cut(err)
            for i, j in pairs:
                assert r[i][j] == r[j][i]
                ex = max(0, p[i][j]+p[j][i]-4)
                assert ex*ex <= r[i][j]
                profiles += 1
            for _ in range(8):
                A = [rng.randrange(2) for i in pts]
                e = [rng.randrange(n+1) for i in pts]
                expected = sum(A[i]*r[i][j]*e[j] for i, j in pairs)
                for flip in range(2):
                    actual = 64*sum(A[i]*e[j]*(L[j][i] if flip else L[i][j]) for i, j in pairs)
                    assert abs(actual-expected) <= n*Delta
                    spill += 1
            p2 = [[rng.randrange(5) for j in pts] for i in pts]
            target = sum(p[i][j]*p2[j][i] for i, j in pairs if i != j)
            got = 0
            for z in product(range(2), repeat=n):
                mixed = [p[i] if z[i] else p2[i] for i in pts]
                directed = sum(p[i][j]*p2[j][i] for i, j in pairs if z[i] and not z[j])
                assert sum(mixed[i][j]*mixed[j][i] for i, j in pairs) >= 2*directed
                got += directed
                splice += 1
            assert 4*got == (1 << n)*target
    return profiles, spill, splice


def assignment_tests():
    """Both half sizes n. Types are (home half, targets opposite half)."""
    T = list(product(range(2), repeat=2))
    cases = saturated = 0
    for n in range(1, 33):
        for a, b in product(range(n+1), repeat=2):
            weights = {(0, 0): n-a, (0, 1): a, (1, 0): n-b, (1, 1): b}
            allowed = [0, 0, 0]
            for (p, x), (q, y) in product(T, repeat=2):
                count = int((p ^ x) == q)+int((q ^ y) == p)
                allowed[count] += weights[p, x]*weights[q, y]
            assert sum(allowed) == 4*n*n
            assert allowed[0] == n*n+(a+b-n)**2
            assert allowed[1] == 2*(a+b)*(2*n-a-b)
            assert allowed[1]+allowed[2] <= 3*n*n
            if allowed[1]+allowed[2] == 3*n*n:
                assert a+b == n and allowed[1] == 2*n*n
                saturated += 1
            cases += 1
    return cases, saturated


if __name__ == "__main__":
    print("seed", SEED, "profile entries, spill tests, splices", matrix_tests(),
          "assignments, extremal assignments", assignment_tests())
