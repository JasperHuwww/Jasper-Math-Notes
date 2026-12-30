"""Exact finite checks of the shifts, fits and transports in ambient-injective.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

counts = Counter()


def tw(x, y):
    X = [x >> i & 1 for i in range(3)]
    Y = [y >> i & 1 for i in range(3)]
    linear = sum(X[i]*Y[j] for i in range(3) for j in range(i, 3))
    cubic = sum(X[i]*Y[(i+1) % 3]*Y[(i+2) % 3] for i in range(3))
    return (linear + cubic) % 2


def matrix(H):
    n = len(H)
    V = range(n)
    M = [[0 for _ in V] for _ in V]
    for s, t, x in product(V, repeat=3):
        y = H[t][x]
        if y is None or y not in H[s]:
            continue
        r = H[s].index(y)
        w = H[t][r]
        if w is None:
            continue
        for u in V:
            if H[u][x] == w:
                M[s][u] += 1
    # Compare against a literal enumeration of ordered rectangles.
    board = [[None for _ in V] for _ in V]
    for s, x in product(V, repeat=2):
        y = H[s][x]
        if y is not None:
            assert board[x][y] is None
            board[x][y] = s
    T = [[0 for _ in V] for _ in V]
    for i, j, a, b in product(V, repeat=4):
        if board[i][a] is not None and board[i][a] == board[j][b]:
            s, u = board[j][a], board[i][b]
            if s is not None and u is not None:
                T[s][u] += 1
    assert T == M == list(map(list, zip(*M)))
    counts['rectangle tuples'] += n**4
    return M


def twist():
    for x, y, d in product(range(8), repeat=3):
        assert tw(x,y) ^ tw(x^d,y) ^ tw(x,y^d) ^ tw(x^d,y^d) == (d != 0)
        counts['shift tests'] += 1
    # Latin square on binary triples with an extra bit.
    H = [[None]*16 for _ in range(16)]
    for x, y in product(range(16), repeat=2):
        s = x ^ y ^ (8*tw(x % 8,y % 8))
        assert H[s][x] is None
        H[s][x] = y
    assert all(len(set(row)) == 16 for row in H)
    M = matrix(H)
    for s, u in product(range(16), repeat=2):
        assert M[s][u] == (224 if s ^ u == 8 else 32 if s == u else 0)
    assert Q(sum(M[s][u]**2 for s, u in product(range(16), repeat=2)
                 if s != u), 16**5) == Q(49, 64)


def permprod(*args):
    val = tuple(range(len(args[0])))
    for p in reversed(args):
        val = tuple(p[i] for i in val)
    return val


def fit_test(raw, rng):
    n = len(raw)
    V = range(n)
    M = matrix(raw)
    L = [j for j in V if 2*sum(x is not None for x in raw[j]) >= n]
    assert L
    best = [max((j for j in V if j != s), key=M[s].__getitem__) for s in V]
    H = []
    for row in raw:
        free = [x for x in V if x not in row]
        rng.shuffle(free)
        H.append(tuple(x if x is not None else free.pop() for x in row))
    inv = [tuple(row.index(x) for x in V) for row in H]
    R = [permprod(inv[o], H[best[o]]) for o in V]
    size = len(L)
    lam = Q(sum(1 for s,t,x in product(L,L,V)
                if (raw[t][x] is None or raw[t][x] not in raw[s] or
                    raw[t][raw[s].index(raw[t][x])] is None or
                    raw[t][raw[s].index(raw[t][x])] != raw[best[s]][x])), n*size**2)
    c1 = c2 = miss1 = miss2 = 0
    fits = Counter()
    # K0 is a subkernel. In integer units, its entries are 0 or 1.
    cells = sum(y is not None for j in L for y in raw[j])
    union = [[int(any(raw[j][x] == y for j in L)) for y in V] for x in V]
    c4 = sum(sum(union[x][y]*union[z][y] for y in V)**2 for x,z in product(V,repeat=2))
    assert n**4*c4 >= cells**4
    for o in L:
        P = [permprod(inv[o],H[j]) for j in V]
        for s,t in product(L,repeat=2):
            W = permprod(P[s],P[t])
            target = permprod(R[o],P[t],P[s])
            c1 += sum(W[x] != target[x] for x in V)
            c2 += sum(P[j][W[x]] != W[P[j][x]] for x,j in product(V,L))
            for x in V:
                if raw[t][x] is None or raw[s][P[t][x]] is None:
                    continue
                good = [r for r in L if raw[r][x] is not None and P[r][x] == W[x]]
                if not good:
                    continue
                assert len(good) == 1
                r = good[0]
                fits[o,x,r] += 1
                for j in L:
                    b = P[j][x]
                    miss1 += P[r][b] != R[o][W[b]]
                    for k in L:
                        bb = P[k][b]
                        miss2 += P[r][bb] != W[bb]
        K = [[sum(raw[j][x] is not None and P[j][x]==b for j in L)
              for b in V] for x in V]
        for x in V:
            p = 0
            for b in V:
                two = sum(K[x][y]*K[y][b] for y in V)
                share = K[x][b]*two
                assert share <= min(size*K[x][b],two)
                p += share
                counts['overlap tests'] += 1
            assert p == sum(fits[o,x,r] for r in L)
    assert sum(fits.values()) >= c4
    assert all(z <= size for z in fits.values())
    assert Q(c1, n*size**3) <= 7*lam
    assert Q(c2, n*size**4) <= 22*lam
    assert Q(miss1, n*size**4) <= 29*lam
    assert Q(miss2, n*size**5) <= 66*lam
    counts['fits'] += sum(fits.values())
    counts['two-step tests'] += size**2*sum(fits.values())
    counts['tables'] += 1


def arithmetic():
    g = Q(1,50000)
    a = Q(49,100)
    assert ((Q(1,2)+12*g)**2-Q(1,4)+14*g)/a**2 <= 120*g
    assert (12+8)/a <= 60
    assert 2*(60+8)/a <= 300
    assert 8+300+16/a <= 400
    assert (a-32*g)**2 > Q(239,1000) > Q(231,1000) > (96*120+8/a)*g
    g = Q(1,100000)
    assert (3600+8236/a)*g < Q(205,1000) < a-400*g


if __name__ == "__main__":
    arithmetic()
    twist()
    rng = Random(8811)
    for n in (3,4,5,6,8):
        for r in range(6):
            H = [[(x ^ s) if n in (4,8) else (x+s) % n for x in range(n)] for s in range(n)]
            if r:
                for s in range(n):
                    for i in rng.sample(list(range(n)),rng.randrange(n//2+1 if s == 0 else n)):
                        H[s][i] = None
            fit_test(H,rng)
    print(dict(counts))
