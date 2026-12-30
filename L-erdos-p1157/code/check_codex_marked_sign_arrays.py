"""Exact finite checks for marked-sign-arrays §§1–6. No asymptotic inference."""
from itertools import permutations, product
from random import Random

SIGNS = list(product((1, -1), repeat=2))
TESTS = [(i, s) for i in range(2) for s in (1, -1)]


def det(a):
    n = len(a)
    if n == 1:
        return a[0][0]
    return sum((-1)**i * v * det([row[:i]+row[i+1:] for row in a[1:]])
               for i, v in enumerate(a[0]) if v)


def response(a, b):
    return [[(a, b)[i][j] if v[i] == s else 0
             for j, v in enumerate(SIGNS)] for i, s in TESTS]


def check_linear():
    counts = [0, 0]
    for weights in product(range(1, 4), repeat=8):
        a, b = weights[:4], weights[4:]
        matrix = response(a, b)
        diff = a[0]*a[3]*b[1]*b[2] - a[1]*a[2]*b[0]*b[3]
        assert abs(det(matrix)) == abs(diff)
        counts[bool(diff)] += 1
        for axis in range(4):
            assert det([row[:axis]+row[axis+1:] for row in matrix[:3]])
        assert det(matrix[:3]+[[1, -1, -1, 1]])
        # The four joint-pattern tests each suffice separately.
        for axis in range(4):
            assert det(matrix[:3]+[[int(j == axis) for j in range(4)]])
    return counts


def make_minor(omit):
    columns = [j for j in range(4) if j != omit]
    m = response([1]*4, [1]*4)
    for rows in permutations(range(4), 3):
        for cols in permutations(columns):
            if all(m[rows[i]][cols[i]] and not any(
                   m[rows[i]][cols[j]] for j in range(i+1, 3)) for i in range(3)):
                return rows, cols
    raise AssertionError(omit)


def check_box():
    m = response([1]*4, [1]*4)
    minors = [make_minor(omit) for omit in range(4)]
    boxes, entries = 0, 0
    for h in range(1, 5):
        for omissions in product(range(4), repeat=h):
            boxes += 1
            r = list(product(*(minors[omit][0] for omit in omissions)))
            c = list(product(*(minors[omit][1] for omit in omissions)))
            for i, vector in enumerate(r):
                for j in range(i, len(c)):
                    assert all(m[a][b] for a, b in zip(vector, c[j])) == (i == j)
                    entries += 1
    return boxes, entries


def check_latin():
    rng = Random(741159)
    tests, boards, pairs, moves = 0, 0, 0, 0
    for n in range(2, 11):
        for _ in range(12):
            boards += 1
            points = list(range(n))
            shifts = points[:]
            rng.shuffle(shifts)
            E = {(p, b, (p+shifts[b]) % n) for p in points for b in points
                 if rng.randrange(3)}
            X = {(p, b): z for p, b, z in E}
            Z = {(b, z): p for p, b, z in E}
            g = {(p, z): b for p, b, z in E}
            lx, lz, selector = (set(t for t in product(points, repeat=2)
                                     if rng.randrange(2)) for _ in range(3))
            U = {e for e in sorted(E) if rng.randrange(2)}
            for b, s in product(points, repeat=2):
                pairs += 1
                a, d, direct = [0]*4, [0]*4, [[0]*4 for _ in range(4)]
                for p in points:
                    if (p, b) not in X:
                        continue
                    z = X[p, b]
                    if (p, b, z) not in U:
                        continue
                    marks = ((p, s) in lx, (z, s) in lz)
                    f, h = 2*int((p, s) in X)-1, 2*int((s, z) in Z)-1
                    j = SIGNS.index((f, h))
                    a[j] += marks[0]
                    d[j] += marks[1]
                    for ri, (i, sign) in enumerate(TESTS):
                        direct[ri][j] += marks[i] and (f, h)[i] == sign
                    if f == h == 1:
                        row, sym = Z[s, z], X[p, s]
                        assert g[row, z] == g[p, sym] == s
                        assert X[p, b] == z and Z[b, z] == p
                        assert X[row, s] == z and Z[s, sym] == p
                        moves += 1
                assert direct == response(a, d)
                if (b, s) not in selector:
                    continue
                # Recover both missing axes used to insert g(p_i,z_j).
                for (p, i, z), (q, j, w) in product(sorted(U), repeat=2):
                    if (i, j) != (b, s):
                        continue
                    assert (Z[i, z], Z[j, w]) == (p, q)
                    assert ((q, z) in g) == ((Z[j, w], z) in g)
                    assert ((q, i) in lx) == ((Z[j, w], i) in lx)
                    assert ((w, i) in lz) == ((X[Z[j, w], j], i) in lz)
                    tests += 1
    return boards, pairs, moves, tests


if __name__ == "__main__":
    print("singular and invertible matrices", check_linear())
    print("boxes and triangular entries", check_box())
    print("boards, pairs, moves, cross decodings", check_latin())
