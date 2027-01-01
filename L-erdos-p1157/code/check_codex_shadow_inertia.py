"""Exact checks for real-shadow-inertia, including the three rotated pivots."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1099)
counts = Counter()


def rank(rows):
    a = [list(row) for row in rows]
    r = 0
    for j in range(len(a[0])):
        for i in range(r, len(a)):
            if a[i][j]:
                a[i], a[r] = a[r], a[i]
                break
        else:
            continue
        for i in range(r+1, len(a)):
            if a[i][j]:
                a[i] = [a[r][j]*x-a[i][j]*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def one(n, mark, U):
    F = {(x, y) for x, y, z in mark}
    Q = D = L = 0
    for z in range(n):
        lit = [(x, y) for x, y, s in mark if s == z]
        D += len(lit)**2
        for (x, y), (a, b) in product(lit, repeat=2):
            L += (x, b) in F
            Q += (x, b) in F and (a, y) in F
    r = rank(U)
    d = sum(U[x][y] != 0 for x, y in F)
    e = sum(t != 0 for row in U for t in row)-d
    assert (Q+2*n*e)*n*r*(r+1) >= 2*d*d
    h = max(1, max(abs(t) for row in U for t in row))
    d2 = sum(U[x][y]**2 for x, y in F)
    e2 = sum(t*t for row in U for t in row)-d2
    assert (Q*h**4+2*n*e2*h*h)*n*r*(r+1) >= 2*d2*d2
    S = [[2*int((x, y) in F)-1 for y in range(n)] for x in range(n)]
    assert (2*Q-2*L+D)*rank(S) >= D
    counts["mark tests"] += 1
    return Q, D, L


def two(n, table, U, sharp=False):
    f = {(x, y): c for x, y, z, c in table}
    h = n*n-len(f)
    e = sum(U[x][y] != c for (x, y), c in f.items())
    r = rank(U)
    Q = B = 0
    for z in range(n):
        lit = [(x, y, c) for x, y, s, c in table if s == z]
        if sharp:
            assert sum(c for x, y, c in lit) == 0
        for x, y, c in lit:
            mates = []
            for a, b, d in lit:
                p, q = f.get((x, b)), f.get((a, y))
                Q += c == d == p == q
                B += c == d and p == q == -c
                if sharp and c == d and p == q == -c:
                    mates.append((a, b))
            if sharp:
                (a, b), = mates
                assert all(f[x, j] == -f[a, j] and f[j, y] == -f[j, b] for j in range(n))
                counts["opposite mates"] += 1
    assert B <= Q+2*n*h
    assert (Q+2*n*h+n*e)*4*n*r >= (n*n-h-e)**2
    if not h:
        E = sum((U[x][y]-c)**2 for (x, y), c in f.items())
        P = max(0, sum(U[x][y]*c for (x, y), c in f.items()))
        # Test (6) by squaring twice with a separate nonpositive branch.
        T = P*P-2*n*r*(2*Q+n*E)
        assert T <= 0 or T*T <= (4*n*r)**2*2*Q*n*E
        counts["squared error tests"] += 1
    if sharp:
        assert 4*r == n and Q == B == n*n
        assert h == e == 0
    counts["colour tests"] += 1


def explicit(row_masks):
    r = len(row_masks)
    n = 4*r
    h = [[1-2*((a >> j) & 1) for j in range(r)] for a in row_masks]
    assert rank(h) == r
    for i, j, d in product(range(r), repeat=3):
        if d:
            assert h[i][j]*h[i^d][j]*h[i][j^d]*h[i^d][j^d] == -1
    table = []
    for x, y in product(range(n), repeat=2):
        i, t, u = x//4, x//2 % 2, x % 2
        j, s, v = y//4, y//2 % 2, y % 2
        z = (i^j)*4+(t^v)*2+(u^s)
        table.append((x, y, z, (-1)**(t+s)*h[i][j]))
    for axis in range(3):
        U = [[0]*n for _ in range(n)]
        for x, y, z, c in table:
            assert not U[x][y]
            U[x][y] = c
        two(n, table, U, sharp=True)
        for t in (1, -1):
            mark = [(x, y, z) for x, y, z, c in table if c == t]
            Q, D, L = one(n, mark, U)
            assert (Q, D, L) == (n*n//2, n**3//4, n**3//8)
        table = [(y, z, x, c) for x, y, z, c in table]
        counts["equality orientations"] += 1


for masks in ((0,), (1, 0), (3, 6, 5, 0), (51, 90, 15, 105, 60, 102, 85, 0)):
    explicit(masks)

for n in range(2, 12):
    for trial in range(80):
        r = rng.randrange(1, min(n, 5)+1)
        V = [[rng.randrange(-1, 2) for _ in range(r)] for i in range(n)]
        W = [[rng.randrange(-1, 2) for _ in range(r)] for i in range(n)]
        U = [[sum(x*y for x, y in zip(v, w)) for w in W] for v in V]
        table = []
        mark = []
        for x, y in product(range(n), repeat=2):
            z = (x+y) % n
            if U[x][y] and rng.random() < .9 or rng.random() < .07:
                mark.append((x, y, z))
            if trial % 2 == 0 or rng.random() < .89:
                c = U[x][y] if abs(U[x][y]) == 1 and rng.random() < .86 else rng.choice((-1, 1))
                table.append((x, y, z, c))
        one(n, mark, U)
        two(n, table, U)
print(dict(counts))

# Independent binary check after the column swap. In additive coordinates
# the first row bit and the last column bit occur in the colour.
masks = (51, 90, 15, 105, 60, 102, 85, 0)
def colour(x, y):
    return ((x >> 1) ^ y ^ (masks[x//4] >> (y//4))) & 1


def pair_colour(x, y):
    return colour(x//32, y//32)*2+colour(x % 32, y % 32)


assert sum(colour(x, y) for x, y in product(range(32), repeat=2)) == 512
quads = 0
for x, y, d in product(range(32), range(32), range(1, 32)):
    assert len({colour(x, y), colour(x^d, y), colour(x, y^d), colour(x^d, y^d)}) > 1
    quads += 1
assert quads == 31744
# For each nonzero displacement on order 1024 check a random pair explicitly.
for d in range(1, 1024):
    x, y = rng.randrange(1024), rng.randrange(1024)
    assert len({pair_colour(x, y), pair_colour(x^d, y), pair_colour(x, y^d),
                pair_colour(x^d, y^d)}) > 1
print({"order 32 nonzero square descriptions": quads, "order 1024 sampled pairs": 1023})
