"""Exact integer checks for averaged-flips and the group-colours spectral bound."""
from itertools import product, permutations
from collections import Counter
from math import gcd
from random import Random

rng = Random(1157819)
stats = Counter()


def transpose(A):
    return [list(z) for z in zip(*A)]


def mul(A, B):
    C = transpose(B)
    return [[sum(x*y for x,y in zip(row,col)) for col in C] for row in A]


def tr(A):
    return sum(row[i] for i,row in enumerate(A))


def mats(n, kind):
    out = []
    for p in permutations(range(n)):
        inv = sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        for signs in product([-1,1],repeat=n):
            pos = (signs.count(-1)+inv)%2 == 0
            if kind == "rot" and not pos:
                continue
            if kind == "tet" and (not pos or inv%2):
                continue
            out.append([[s*int(a==j) for j in range(n)] for s,a in zip(signs,p)])
    I = [[int(i==j) for j in range(n)] for i in range(n)]
    out.remove(I)
    return [I]+out


def operator(rep, group, mask, rev=False):
    n,r = len(rep), len(rep[0])
    return [[mask[y][u]*rep[group[y][u] if rev else group[u][y]][i][j]
             for u,j in product(range(n),range(r))] for y,i in product(range(n),range(r))]


def scale(A,t):
    return [[t*x for x in z] for z in A]


def psd_nullity(M):
    assert transpose(M) == M
    while M:
        j = max(range(len(M)), key=lambda i:M[i][i])
        if M[j][j] == 0:
            assert not any(any(row) for row in M)
            return len(M)
        assert M[j][j]>0
        K = [i for i in range(len(M)) if i!=j]
        P = M[j][j]
        M = [[P*M[a][b]-M[a][j]*M[j][b] for b in K] for a in K]
        d = 0
        for row in M:
            for x in row:
                d = gcd(d,x)
        if d>1:
            M = [[x//d for x in row] for row in M]
    return 0


def spectral(g,inv):
    n = len(g)
    M = [[0]*(n*n) for _ in range(n*n)]
    for x,y,h in product(range(n),repeat=3):
        i = x*n+y
        h2 = g[h][h]
        M[i][i] += 1
        M[i][g[x][h2]*n+g[inv[h]][y]] += 1
        M[i][g[x][h]*n+g[inv[h2]][y]] += 1
        M[i][g[x][h2]*n+g[inv[h2]][y]] -= 1
    print("order", n, "spectral equality dimension", psd_nullity(M))


def checks(rep):
    n,r = len(rep),len(rep[0])
    g = [[rep.index(mul(a,b)) for b in rep] for a in rep]
    inv = [row.index(0) for row in g]
    index = range(n)
    for x,y,u in product(index, repeat=3):
        s = g[u][y]
        v = g[inv[x]][s]
        a,b = g[x][y],g[u][v]
        assert a == g[s][g[inv[b]][s]]
        assert rep[a] == mul(mul(rep[s],transpose(rep[b])),rep[s])
        stats["twist"] += 1
        stats["wrong_inverse"] += (a != g[s][g[b][s]])
    all_one = [[1]*n for _ in index]
    for rev in (False,True):
        T = operator(rep,g,all_one,rev)
        S = mul(mul(T,transpose(T)),T)
        assert S == scale(T,(n if rev else n//r)**2)
        stats["schur_blocks"] += n*n
    if n<=12:
        spectral(g,inv)
    if n>8:
        return
    for _ in range(32):
        F = [[rng.randrange(2) for _ in index] for _ in index]
        f = [[2*t-1 for t in row] for row in F]
        D,R = operator(rep,g,f),operator(rep,g,F)
        P = [[g[s][inv[y]] for y in index] for s in index]
        S = mul(mul(D,transpose(D)),D)
        assert tr(mul(transpose(D),S)) == sum(x*x for row in mul(transpose(D),D) for x in row)
        for K in (D,operator(rep,g,all_one)):
            L = mul(K,transpose(R))
            for i,j in product(index,repeat=2):
                s0 = [[0]*r for _ in range(r)]
                for s in index:
                    u = P[s][j]
                    b = mul([row[u*r:(u+1)*r] for row in K[i*r:(i+1)*r]],transpose(rep[s]))
                    for a,c in product(range(r),repeat=2):
                        s0[a][c] += b[a][c]*F[j][u]
                    if F[j][u] and F[i][P[s][i]]:
                        v = P[s][i]
                        a0 = mul([row[v*r:(v+1)*r] for row in K[j*r:(j+1)*r]],transpose(rep[s]))
                        q = 1 if K is not D else f[i][u]*f[j][v]
                        assert b == scale(transpose(a0),q)
                        stats["active_blocks"] += 1
                assert s0 == [row[j*r:(j+1)*r] for row in L[i*r:(i+1)*r]]
                stats["matching_average"] += 1
        stats["trace"] += 1


if __name__ == "__main__":
    for r,kind in [(2,"all"),(3,"tet"),(3,"rot")]:
        checks(mats(r,kind))
    print(dict(stats))

