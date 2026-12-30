"""Integer tests of slice detection, padding and group conventions."""
from collections import Counter
from itertools import product, permutations
from math import prod
from random import Random

rng = Random(1157512)
stats = Counter()


def board(n, iteration):
    I = range(n)
    X,Y = (rng.sample(list(I), n) for _ in range(2))
    match = [{X[x]: Y[(x+s) % n] for x in I
              if not iteration % 3 or rng.randrange(5)} for s in I]
    S = [[rng.choice([-1, 0, 1]) for y in I] for x in I]
    if not iteration % 3:
        for i,j in product(I,repeat=2):
            S[X[i]][Y[j]] = 1 if i < j else -1
    d = list(map(len, match))
    slices = {}
    for l in (1,2):
        omega = []
        for a in I:
            for rows in product(I, repeat=l):
                ok = all(x in match[a] for x in rows)
                b = [prod(S[v][match[a][x]] for x in rows) if ok else 0
                     for v in I]
                c = [prod(S[x][y] for x in rows) if ok else 0 for y in I]
                w = [sum(b[v]*c[y] for v,y in m.items()) for m in match]
                omega.append((a,b,c,w))
        slices[l] = omega
        left = sum(sum(w[s]*w[t] for a,b,c,w in omega)**2
                   for s,t in product(I,repeat=2))
        right = sum(sum(u*v for u,v in zip(w,r))**2
                    for a,b,c,w in omega for e,f,g,r in omega)
        assert left == right
        stats["Gram"] += 1
    Z = {}
    for s,t in product(I,repeat=2):
        A,B = match[s],match[t]
        def integral(k):
            # Kernel 1 - S S', unnormalized, divide by n^(2k).
            return sum(sum(prod(1-S[x][y]*S[v][A[x]] for x in rows)
                           for v,y in B.items())**k
                       for rows in product(A,repeat=k))
        u,v,w = map(integral, (1,2,3))
        assert u**4 <= v*n**4 and v**9 <= w**4*n**12
        stats["power"] += 2
        Z[s,t] = v
        if v > n**4:
            assert any(a == s and h[t] for omega in slices.values()
                       for a,b,c,h in omega)
            stats["positive"] += 1
    weights = {(s,t): rng.randrange(6) for s,t in Z}
    for l in (1,2):
        for a,b,c,h in rng.sample(slices[l],5):
            def evaluate(s,t):
                A,B = match[s],match[t]
                # First choice on both output rows and both input columns.
                # Second choice only on the first input/output row and column.
                i,j = 0,0
                for x,v,X1,V1 in product(A,B,A,B):
                    i += b[v]*b[V1]*c[B[v]]*c[B[V1]]
                    j += b[x]*c[B[v]]*b[v]*c[A[x]]
                assert (i,j) == (d[s]**2*h[t]**2,d[s]*h[s]*d[t]*h[t])
                if s == t:
                    assert i == j
                stats["padding"] += 1
                return i*Z[s,t],j*Z[s,t]
            q = {p:evaluate(*p) for p in Z}
            delta = [sum(weights.values())*sum(q[s,s][j] for s in I)
                     - n*sum(weights[p]*q[p][j] for p in Z) for j in (0,1)]
            assert delta[1]-delta[0] == n*sum(
                weights[s,t]*Z[s,t]*d[s]*h[t]*(d[s]*h[t]-d[t]*h[s])
                for s,t in Z)
            stats["weighted"] += 1


def group(G, mul, identity, degrees):
    n = len(G)
    inv = {g:next(h for h in G if mul(g,h)==identity) for g in G}
    # n^2 times (common average minus uniform independent).
    P = list(product(G,repeat=2))
    A = [[n*(mul(x,v)==mul(u,y))-1 for u,v in P] for x,y in P]
    B = [[sum(x*y for x,y in zip(i,j)) for j in A] for i in A]
    square_sum = sum(sum(x*x for x in row) for row in B)
    assert sum(B[i][i] for i in range(len(P))) == n**4*sum(d*d for d in degrees)
    assert square_sum == n**8*len(degrees)
    for x,y,s,g in product(G,repeat=4):
        t = mul(s,g)
        u = mul(t,inv[y])
        v = mul(inv[x],s)
        assert v == mul(mul(mul(inv[x],u),y),inv[g])
        j = rng.choice(G)
        assert mul(inv[u],mul(t,inv[j])) == mul(y,inv[j])
        assert mul(mul(inv[j],s),inv[v]) == mul(inv[j],x)
        stats["translations"] += 1
    stats["group"] += 1


for n in range(3,7):
    for j in range(6):
        board(n,j)
group(list(range(3)), lambda x,y:(x+y)%3, 0, [1,1])
group(list(permutations(range(3))), lambda x,y:tuple(x[i] for i in y),
      (0,1,2), [1,2])
group(list(product(range(4),range(2))),
      lambda x,y:((x[0]+(-1)**x[1]*y[0])%4,(x[1]+y[1])%2),
      (0,0), [1,1,1,2])
assert stats["positive"]
print(dict(stats))
