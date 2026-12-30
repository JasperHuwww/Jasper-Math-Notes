"""Exact finite tests for sign-compression entries and the two events."""
from collections import Counter
from itertools import product, permutations
from math import prod
from random import Random

rng = Random(1157516)
stats = Counter()


def board(n, j):
    I = range(n)
    M = [{x:(s-x)%n for x in I if j%2==0 or rng.randrange(4)}
         for s in I]
    inv = [{y:x for x,y in a.items()} for a in M]
    f = [[(-1)**rng.randrange(2) for _ in I] for _ in I]
    k = 2
    edges = list(product(range(k),repeat=2))
    pat = [[e for l,e in enumerate(edges) if (D>>l)&1] for D in range(16)]
    cut = max(abs(sum(abs(sum(f[x][y]*u[y] for y in I)) for x in I))
              for u in product((-1,1),repeat=n))
    for s,t in product(I,repeat=2):
        A,B = M[s],inv[t]
        c = {(x,y):f[x][y]*f[B[y]][A[x]] for x,y in product(A,B)}
        for distinct in (False,True):
            def tuples(V):
                return permutations(V,k) if distinct else product(V,repeat=k)
            r = [[0]*16 for _ in range(16)]
            hits = {-1:0,1:0}
            for X,Y in product(tuples(A),tuples(B)):
                a = [prod(f[X[i]][Y[j]] for i,j in D) for D in pat]
                b = [prod(f[B[Y[j]]][A[X[i]]] for i,j in D) for D in pat]
                for i,u in enumerate(a):
                    for l,v in enumerate(b):
                        r[i][l] += u*v
                for sign in (-1,1):
                    hits[sign] += all(c[X[i],Y[j]] == sign for i,j in edges)
                stats["tuples"] += 1
            for sign in (-1,1):
                assert 16*hits[sign] == sum(sign**len(D)*r[i][i] for i,D in enumerate(pat))
                if not distinct:
                    # Jensen over the whole rectangle with zero extension.
                    num = sum(1+sign*z for z in c.values())
                    assert num**4 <= 16*hits[sign]*n**4
                    # Jensen on a random nonempty subrectangle.
                    U = [x for x in A if rng.randrange(2)]
                    V = [y for y in B if rng.randrange(2)]
                    num = sum(1+sign*c[x,y] for x,y in product(U,V))
                    assert num**4 <= 16*hits[sign]*(len(U)*len(V))**2
                stats["events"] += 1
            for i,l in permutations(range(16),2):
                assert abs(r[i][l]) <= cut*n*n
                stats["unmatched"] += 1
            if not distinct:
                box = sum(sum(c[x,y]*c[v,y] for y in B)**2
                          for x,v in product(A,repeat=2))
                assert r[-1][-1]==box
                stats["box"] += 1


for n in range(2,6):
    for j in range(4):
        board(n,j)
print(dict(stats))
