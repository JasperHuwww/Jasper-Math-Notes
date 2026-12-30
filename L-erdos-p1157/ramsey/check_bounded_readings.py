"""Verify the finite row-reduced inclusions used in bounded-readings sections 3 and 4."""
from itertools import product, combinations

def unit(j):
    return 1 << (j-1)

def lead(x):
    return (x & -x).bit_length()

def bit(x, j):
    return int(bool(x & unit(j)))

def setbit(x, j, b):
    return (x & ~unit(j)) | (unit(j) if b else 0)

def reduced(*rows):
    pivots = [lead(v) for v in rows]
    assert all(pivots) and pivots == sorted(set(pivots))
    assert all(bit(v, a) == int(lead(v) == a) for v in rows for a in pivots)
    return rows

def line(x, y):
    return frozenset((x, y, x ^ y))

def base(L):
    y = max(L, key=lead)
    x, = [x for x in L if not bit(x, lead(y))]
    return reduced(x, y)

def role(x, y, z, j):
    return (x, y, x ^ y)[j]

def spokes(x, y, z):
    return tuple(line(v, z) for v in (x, y, x ^ y))

def lifts(x, y, z, d, e):
    reduced(x, y, z)
    return line(x ^ d*z, y ^ e*z)

def run():
    a, b, c, z0 = (unit(i) for i in range(1, 5))
    triangles = 0
    for t, series in enumerate(((a, b, c), (a, a ^ b, a ^ b ^ c), (a ^ b ^ c, b ^ c, c))):
        for x, y in combinations(series, 2):
            u, v = base(line(x, y))
            reduced(u, v, z0)
            assert ((u, v), (u, u ^ v), (u ^ v, v))[t] == (x, y)
            triangles += 1
    W = [unit(j) for j in range(4, 7)]
    runs = [list(range(7+8*i, 15+8*i)) for i in range(4)]
    for run in runs:
        for index, col in zip(run, product(range(2), repeat=3)):
            for j in range(3):
                W[j] = setbit(W[j], index, col[j])
    reduced(*W)
    points = [x*W[0] ^ y*W[1] ^ z*W[2] for x, y, z in product(range(2), repeat=3) if x+y+z]
    lines = {line(x, y) for x, y in combinations(points, 2)}
    assert len(lines) == 7
    first = second = third = 0
    for d, e in product(range(2), repeat=2):
        def lift_from(u, v, s):
            reduced(u, v)
            assert (bit(u, s), bit(v, s)) == (d, e)
            Z = unit(s)
            X, Y = u ^ d*Z, v ^ e*Z
            assert lifts(X, Y, Z, d, e) == line(u, v)
            return spokes(X, Y, Z)
        for L, M in product(lines, repeat=2):
            u, v = base(L)
            r, w = base(M)
            s = next(j for j in runs[0] if bit(v, j) == bit(w, j) == e)
            i = next(j for j in runs[1] if (bit(u, j), bit(v, j)) == (d, e))
            j = next(j for j in runs[2] if (bit(r, j), bit(w, j)) == (d, e))
            P = unit(2) | d*(unit(s) | unit(i) | unit(j))
            assert lift_from(P, v, i)[1] == lift_from(u, v, i)[1]
            assert lift_from(P, w, j)[1] == lift_from(r, w, j)[1]
            assert lift_from(P, v, s)[0] == lift_from(P, w, s)[0]
            first += 1
            for kind in range(3):
                piv = unit(lead(v)) | unit(lead(w))
                P, Q = unit(2) | d*piv, unit(3) | e*piv
                for m, Z in ((i, v), (j, w)):
                    def valid(pair):
                        p, q = pair
                        return role(p ^ d*bit(Z, m), q ^ e*bit(Z, m), 0, kind) == d
                    p, q = next(pair for pair in product(range(2), repeat=2) if valid(pair))
                    P, Q = setbit(P, m, p), setbit(Q, m, q)
                for m, U, Z in ((i, u, v), (j, r, w)):
                    X, Y = P ^ d*Z, Q ^ e*Z
                    assert lifts(X, Y, Z, d, e) == line(P, Q)
                    R = role(X, Y, Z, kind)
                    assert base(spokes(X, Y, Z)[kind]) == (R, Z)
                    assert lift_from(R, Z, m)[1] == lift_from(U, Z, m)[1]
                second += 1
            P = unit(2) | unit(lead(v)) | unit(lead(w))
            Z = unit(s)
            for V in (v, w):
                Y = V ^ e*Z
                X = P ^ Y
                L1 = lifts(X, Y, Z, d, e)
                assert base(L1)[1] == V
                assert spokes(X, Y, Z)[2] == line(P, Z)
                reduced(unit(1), *base(L1))
            third += 1
    print('Spoke types, first, transferred, third:', triangles, first, second, third)


if __name__ == '__main__':
    run()

