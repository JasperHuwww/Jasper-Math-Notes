"""Exact small tests for horizontal-grading. All cyclotomic sums use counts."""
from itertools import product
from collections import Counter


def check_pencil(p):
    # L_zeta is spanned by the first two covectors on H.
    # H has four coordinates. The two tail variables are independent.
    # Sample a full list of scalar indices for the two inputs.
    cases = Counter()
    grid = list(product(range(p), repeat=2))
    seq = [(u * u + 2 * v + u * v + 1) % p for u, v in grid]
    kernel = {}
    for x, y in grid:
        kernel[x, y] = Counter()
        for (u, v), g in zip(grid, seq):
            kernel[x, y][(x * v - y * u) % p] += g

    def test(b, c, t, s, a, h, x, y):
        # Input at a'=h, with frequencies -b t and -c s on X'.
        # Compare the direct kernel of T, summed over X', with the
        # transposed lower transform, zero if either constraint fails.
        q = Counter()
        out1, out2 = (h + 2 * x) % p, (a + y) % p
        w = (-h * (out1 * t + out2 * s)) % p
        for u, v in grid:
            shift = (w + (a - b) * t * u + (a - c) * s * v) % p
            for z, g in kernel[x, y].items():
                q[(z + shift) % p] += g
        if (a - b) * t % p == 0 and (a - c) * s % p == 0:
            for z, g in kernel[x, y].items():
                q[(z + w) % p] -= p ** 2 * g
        assert len({q[i] for i in range(p)}) == 1
        cases['product' if t and s else 'transpose'] += 1

    for a, b, c, h in product(range(p), repeat=4):
        for x, y in grid:
            test(b, c, 0, 1, a, h, x, y)
            test(b, c, 1, p-1, a, h, x, y)
        # When b != c, a frequency pair t=e3*, s=e4* puts
        # the product entirely off the core in this example.
        if b != c:
            assert all((u-b) % p or (u-c) % p for u in range(p))
            cases['off-core'] += 1
    return cases


def rank(rows, p):
    lines = [list(r) for r in rows]
    k = 0
    for i in range(len(rows[0])):
        idx = next((j for j in range(k, len(lines)) if lines[j][i] % p), None)
        if idx is None:
            continue
        lines[k], lines[idx] = lines[idx], lines[k]
        lead = pow(lines[k][i], -1, p)
        for j in range(k+1, len(lines)):
            val = lines[j][i] * lead
            lines[j] = [(a - val*b) % p for a, b in zip(lines[j], lines[k])]
        k += 1
    return k


def check_ranks():
    # Up to GL(4) fix the first plane. Enumerate the second input.
    def matrix(a, b, c, d, e, f):
        return [(0, a, b, c), (-a, 0, d, e), (-b, -d, 0, f), (-c, -e, -f, 0)]
    hist = Counter()
    first = matrix(1, 0, 0, 0, 0, 0)
    for args in product(range(3), repeat=6):
        second = matrix(*args)
        result = matrix(args[0]+1, *args[1:])
        k = rank(second, 3)
        new = rank(result, 3)
        t = 2+k-rank(first+second, 3)
        assert new in ((k+2,), (k,), (k, k-2))[t]
        if new == k-2:
            assert rank(first+result, 3) == k
        if t == 1:
            for v in [(1, i, 0, 0) for i in range(3)] + [(0, 1, 0, 0)]:
                if rank(second+[v], 3) == k:
                    assert rank(result+[v], 3) == k
        hist[k, new, t] += 1
    return hist


if __name__ == '__main__':
    print("rank cases", check_ranks())
    for prime in (3, 5):
        print(prime, check_pencil(prime))
