"""Finite tests of kernel reconstruction and simultaneous left translation."""
from collections import Counter
from itertools import product, permutations
from random import Random

stats = Counter()
rng = Random(1157522)


def implementation(G, op, e):
    n = len(G)
    I = range(n)
    t = [[G.index(op(a,b)) for b in G] for a in G]
    inv = [r.index(G.index(e)) for r in t]
    return I, t, inv, G.index(e)


def reconstruction(H):
    I,t,v,e = H
    def mul(A,B):
        return frozenset(t[x][y] for x,y in product(A,B))
    def comm(A,B):
        return frozenset(t[t[x][y]][t[v[x]][v[y]]] for x,y in product(A,B))
    def closure(A,x):
        Z = A|frozenset(t[t[v[y]][x]][y] for y in I)
        while True:
            B = mul(Z,Z)
            if B==Z:
                return Z
            Z=B
    N = [frozenset([e])]
    for a in N:
        for i in I:
            if i not in a:
                b = closure(a,i)
                if b not in N:
                    N.append(b)
    joins = {(a,b):mul(a,b) for a,b in product(N,repeat=2)}
    for r in (3,4,5):
        for kernels in product(N,repeat=r):
            rest = [kernels[:i]+kernels[i+1:] for i in range(r)]
            if any(not frozenset.intersection(*rest[i])<=a
                   for i,a in enumerate(kernels)):
                continue
            for i,a in enumerate(kernels):
                b = frozenset.intersection(*(joins[a,h] for h in rest[i]))
                c = b
                for _ in range(r-2):
                    c = comm(c,b)
                assert c<=a
                if b!=a:
                    stats["proper reconstruction"] += 1
                stats["kernels"] += 1


def action(H):
    I,t,v,e = H
    n = len(I)
    m = list(I)
    # The commutator subgroup and the degree-one coefficient projection.
    K = {t[t[x][y]][t[v[x]][v[y]]] for x,y in product(I,repeat=2)}
    while True:
        S = {t[x][y] for x,y in product(K,repeat=2)}
        if K==S:
            break
        K=S
    C = [[t[x][y] for y in K] for x in I]
    for _ in range(10):
        f = [[rng.randrange(-1,2) for _ in I] for _ in I]
        row_pair = 0
        simultaneous = 0
        for y,z in product(I,repeat=2):
            k = [p[y]*p[z] for p in f]
            row_pair += sum(sum(k[x]*k[t[x][a]] for x in block)**2
                            for a,block in product(I,C))
            simultaneous += sum(sum(k[t[g][x]]*k[t[g][u]] for g in K)**2
                                for x,u in product(I,repeat=2))
        assert simultaneous==row_pair
        stats["derivatives"]+=n**4
        # The degree one channel in W on the first input row projects out
        # exactly the component acting on the K-coset mean.
        sample = list(product(I,repeat=4)) if n<=6 else [tuple(rng.choices(m,k=4)) for i in range(100)]
        for x,a,y,b in sample:
            def h(u,V):
                return f[u][V]*f[t[u][a]][V]*f[u][t[b][V]]*f[t[u][a]][t[b][V]]
            # Input first row u and second coordinate v=x^-1 u y.
            w = sum(h(u,t[t[v[x]][u]][y]) for u in I)
            direct = sum(f[t[s][v[y]]][t[v[x]][s]]*
                         f[t[s][v[t[v[a]][y]]]][t[v[x]][s]]*
                         f[t[s][v[y]]][t[v[t[x][v[b]]]][s]]*
                         f[t[s][v[t[v[a]][y]]]][t[v[t[x][v[b]]]][s]]
                         for s in I)
            assert w==direct
            left = sum(h(U,t[t[v[x]][u]][y]) for u in I for U in C[u])
            right = sum(h(u,t[t[t[v[x]][u]][y]][g]) for u in I for g in K)
            assert left==right
            stats["channels"]+=1


s3 = implementation(list(permutations(range(3))),lambda a,b:tuple(a[j] for j in b),(0,1,2))
d8 = implementation(list(product(range(4),range(2))),
                    lambda a,b:((a[0]+(-1)**a[1]*b[0])%4,(a[1]+b[1])%2),(0,0))
for G in (s3,d8):
    reconstruction(G)
    action(G)
print(dict(stats))
