"""Finite audit of the lifted permutation argument in signed-returns."""
from collections import Counter
from itertools import product
from random import Random
from fractions import Fraction as Q

from check_ambient_injective import tw, permprod


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def test(board, sign):
    n = len(board)
    V = range(n)
    H = [tuple(board[x].index(s) for x in V) for s in V]
    I = [inverse(h) for h in H]
    failed = even = 0
    for s, t, x in product(V, repeat=3):
        y = H[t][x]
        z = I[s][y]
        u = H[t][z]
        if I[s][u] != x:
            failed += 1
        elif sign[x][y]^sign[z][y]^sign[z][u]^sign[x][u] == 0:
            even += 1
    assert 14*(failed+even) >= n**3
    L = range(2*n)
    R = [tuple(2*H[s][x] + (b ^ sign[x][H[s][x]] ^ e)
               for x,b in product(V,range(2))) for s,e in product(V,range(2))]
    J = [inverse(h) for h in R]
    flip = tuple(i^1 for i in L)
    assert all(permprod(flip,R[s]) == R[s^1] for s in L)
    square = single = double = passed = 0
    # Bad comparisons indexed by their column rather than their row.
    D = [[[R[i][J[j][R[i][J[j][y]]]] != flip[y] for y in L] for j in L] for i in L]
    cyc = path = pair = union = 0
    for o in L:
        P = [permprod(J[o],R[s]) for s in L]
        Pinv = [inverse(p) for p in P]
        U = [[tuple(p[x] for p in P).index(y) for y in L] for x in L]
        square += sum(p[p[x]] != flip[x] for p in P for x in L)
        for s,t in product(L,repeat=2):
            W = permprod(P[s],P[t])
            single += sum(W[x] != flip[P[t][P[s][x]]] for x in L)
            r = [U[x][W[x]] for x in L]
            c = Counter(r)
            opposite = sum(c[z]*c[z^1] for z in L)
            assert 2*opposite <= (2*n)**2
            n_ok = 0
            for j in L:
                for x in L:
                    b = P[j][x]
                    double += P[j][W[x]] != W[b]
                    good = P[r[x]][b] == flip[W[b]]
                    assert good == (r[b] == r[x]^1)
                    h = r[x]
                    yj, yt, yr = R[j][x], R[t][x], R[h][x]
                    A, B, C = D[h][o][yj], D[j][h][yj], D[j][o][yr]
                    d, e, f, g = D[s][o][yt], D[j][s][yt], D[j][t][yt], D[t][o][yj]
                    assert f == D[j][t][yj] and B == D[j][h][yr]
                    # Errors of the seven arrows, computed by evaluating both words.
                    z = P[t][x]
                    assert A == (P[h][b] != flip[Pinv[h][b]])
                    assert B == (flip[Pinv[h][b]] != Pinv[j][P[h][x]])
                    assert C == (Pinv[j][P[h][x]] != flip[P[j][P[h][x]]])
                    assert d == (P[j][P[s][z]] != flip[P[j][Pinv[s][z]]])
                    assert e == (flip[P[j][Pinv[s][z]]] != P[s][Pinv[j][z]])
                    assert f == (P[s][Pinv[j][z]] != flip[P[s][Pinv[t][b]]])
                    assert g == (flip[P[s][Pinv[t][b]]] != P[s][P[t][b]])
                    cyc += not (A or B or f or g)
                    path += not (d or e or f)
                    pair += not (B or C)
                    union += bool(A or B or C or d or e or f or g)
                    n_ok += good
            assert n_ok == opposite
            passed += n_ok
    assert square == 8*(failed+even)
    assert single <= 3*square*(2*n)
    assert double <= 4*square*(2*n)**2
    assert (2*n)**5 - passed <= single*(2*n)+double
    num = (2*n)**5
    p = 1-Q(failed+even,n**3)
    assert Q(cyc,num) >= p**4 and Q(path,num) >= p**3 and Q(pair,num) >= p**2
    assert num-passed <= union <= num-cyc+2*p*num-path-pair
    assert p**4+p**3+p**2-2*p <= Q(1,2)
    return failed, even


if __name__ == "__main__":
    p = Q(9198,10000)
    assert p**4+p**3+p**2-2*p > Q(1,2)
    rng = Random(29901)
    total = fits = 0
    for n in (2,3,4,5,6,8):
        for i in range(5 if n != 8 else 2):
            if n in (2,4,8) and i % 2 == 0:
                table = [[x^y for y in range(n)] for x in range(n)]
            else:
                table = [[(x+y) % n for y in range(n)] for x in range(n)]
                if n % 2 == 0 and i == 1:  # an intercalate trade
                    for x,y in product((0,n//2),repeat=2):
                        table[x][y] = n//2-table[x][y]
            sign = [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
            if n == 8 and i == 0:
                sign = [[tw(x,y) for y in range(n)] for x in range(n)]
            out = test(table,sign)
            if n == 8 and i == 0:
                assert out == (0,64)
            total += 1
            fits += (2*n)**5
    print("signed boards", total, "lifted records", fits, "twist (0, 64)/512")
