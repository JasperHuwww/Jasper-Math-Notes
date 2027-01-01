"""Exact identity checks for ordered tips, circulation and the phase trace."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random
from fractions import Fraction as Q
from math import cos, sin, sqrt, pi

rng = Random(1057)
stats = Counter()


def permutation_check(p):
    m = len(p)
    inv = sum(p[i] > p[j] for i, j in combinations(range(m), 2))
    odd = sum(((p[i] > p[j]) + (p[i] > p[k]) + (p[j] > p[k])) % 2
              for i, j, k in combinations(range(m), 3))
    assert m*inv - sum((i-j)**2 for i, j in enumerate(p)) == odd
    assert sum(abs(i-j) for i, j in enumerate(p)) <= 2*inv
    # Cut the two circular orders at each possible anchor.
    cost = sum(sum(abs((p[i]-p[j]) % m - (i-j) % m) for i in range(m))
               for j in range(m))
    assert cost <= 6*odd
    assert (odd == 0) == (len({(p[i]-i) % m for i in range(m)}) == 1)
    stats["permutations"] += 1


def tournament(n, ordered):
    R = set()
    for i, j in combinations(range(n), 2):
        R.add((i, j) if ordered or rng.randrange(2) else (j, i))
    return R


def table_check(T, n):
    F = {(i, j): k for i, j, k in T}
    G = {(i, k): j for i, j, k in T}
    H = {(j, k): i for i, j, k in T}
    assert len(T) == len(F) == len(G) == len(H)
    X, Y, Z = (tournament(n, rng.randrange(2)) for _ in range(3))
    tri = set()
    positives = set()
    pxy = 0
    for x, y, z in product(range(n), repeat=3):
        if (x, y) not in F or (x, z) not in G or (y, z) not in H:
            continue
        a, b, c = H[y,z], G[x,z], F[x,y]
        abc = x - c + y - a + z - b
        if x == a:
            assert y == b and z == c and abc == 0
            continue
        assert y != b and z != c
        t = x, y, z, a, b, c
        tri.add(t)
        pos = [(x, a) in X, (y, b) in Y, (z, c) in Z]
        pxy += int(pos[0] and pos[1])
        if sum(pos) >= 2:
            positives.add(t)
        two_s = sum(2*n*(i < j)+2*(i-j)-n for i, j in ((x,a),(y,b),(z,c)))
        assert (two_s + n - 2*abc) % (2*n) == 0
        # The modular identity uses the global ranks on all three parts.
        stats["phases"] += 1
        if (a, x) in X:
            if (b, y) in Y:
                if (a, b) in F:
                    u = a,b,z,x,y,F[a,b]
                    assert (a,x) in X and (b,y) in Y and (u[0],u[1],u[5]) in T
                else:
                    stats["negative XY"] += 1
            if (c, z) in Z:
                if (a, c) in G:
                    u = a,y,c,x,G[a,c],z
                    assert (a,x) in X and (c,z) in Z and (u[0],u[4],u[2]) in T
                else:
                    stats["negative XZ"] += 1
    # Arm descriptions and defects, including nonflips.
    Phi = [rng.randrange(-7, 8) for _ in range(n)]
    diff = bound = rhs = lower = 0
    arms = set()
    for x, b, z in T:
        for a, y, zz in T:
            if zz != z or x == a:
                continue
            A = int((x, a) in X)
            C = int((x, y) in F)
            Cr = int((a, b) in F)
            D = Phi[b]-Phi[y]
            diff += D*(2*A*C - (A+C-1))
            rhs -= D*(1-A)*(C+Cr-1)
            bound += abs(D)*(C == Cr)
            if C:
                arms.add((x,y,z,a,b,F[x,y]))
                lower += A*int((y,b) in Y)
            stats["arms"] += 1
    assert diff == rhs and abs(diff) <= bound
    assert arms == tri and lower == pxy
    assert len(positives) <= len(tri)
    stats["tables"] += 1


def trace_check():
    for k in range(201):
        s = Q(k,200)
        for t in (Q(0), Q(1), (1-s)/2, Q(rng.randrange(201),200)):
            assert s*min(t,(1-s)/2) <= s*s/6+t/3
            stats["scalar"] += 1
    for k in range(15001):
        x = k/10000
        assert cos(2*pi*x) + 1e-12 >= .5-3*sqrt(3)*pi*(x*x-1/36)
    # Random real correlation blocks from genuine vectors. Take rational
    # Householder transforms, then inner products between three frames.
    def dot(u,v):
        return sum(x*y for x,y in zip(u,v))
    def frame(n):
        U = [[Q(i == j) for j in range(n)] for i in range(n)]
        for _ in range(2):
            w = [rng.randrange(-2,3) for _ in range(n)]
            if dot(w,w):
                U = [[x-2*dot(u,w)*y/dot(w,w) for x,y in zip(u,w)] for u in U]
        return U[:rng.randrange(1,n+1)]
    for _ in range(112):
        n = rng.randrange(2,7)
        X,Y,Z = [frame(n) for _ in range(3)]
        tr = sum(dot(x,y)*dot(y,z)*dot(z,x) for x,y,z in product(X,Y,Z))
        hs = sum(dot(u,v)**2 for U,V in ((X,Y),(Y,Z),(Z,X))
                 for u,v in product(U,V))
        assert -6*tr <= hs
        stats["blocks"] += 1
    assert -6*Q(-1,2)**3 == 3*Q(1,2)**2


for n in range(1,9):
    for p in permutations(range(n)):
        permutation_check(p)
for n in range(2,12):
    for seed in range(50):
        perms = [rng.sample(range(n),n) for _ in range(3)]
        cut = rng.randrange(2,11)
        T = {(perms[0][i],perms[1][j],perms[2][(i+j) % n])
             for i, j in product(range(n),repeat=2) if rng.randrange(10) < cut}
        table_check(T,n)
    # The integer example with one reversed order.
    T = {(x,y,n-1-x-y) for x in range(n) for y in range(n-x)}
    for x,y,z in product(range(n),repeat=3):
        a,b,c = n-1-y-z,n-1-z-x,n-1-x-y
        if min(a,b,c) >= 0:
            assert a-x == b-y == c-z
            assert not (x > a and y < b)
trace_check()
print(dict(stats))
