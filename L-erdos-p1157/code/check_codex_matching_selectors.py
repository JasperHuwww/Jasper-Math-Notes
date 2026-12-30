"""Exact finite tests for matching-selectors. No asymptotic inputs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

rng = Random(1157302)
stats = Counter()


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def signed_trace(n, board, c):
    T = [[0]*(n*n) for _ in range(n*n)]
    for z,t in product(range(n),repeat=2):
        terms = [(board[y,z],board[y,t],c[y,z]*c[y,t]) for y in range(n)
                 if (y,z) in board and (y,t) in board]
        for (k,l,d),(v,u,g) in product(terms,repeat=2):
            T[k*n+u][l*n+v] += d*g
    assert T==list(map(list,zip(*T)))
    return Q(sum(dot(a,b)**2 for a,b in product(T,repeat=2)),n**8)


def trial(n):
    S = range(n)
    I = range(3)
    B = {(y,z):(y+z)%n for y,z in product(S,repeat=2) if rng.random()<.86}
    fibers = [[e for e in B if B[e]==k] for k in S]
    c = {e:rng.choice([-1,1]) for e in B}
    tau = min(signed_trace(n,M,{e:1 for e in M})
              for M in (B,{(z,y):k for (y,z),k in B.items()}))
    tc = min(signed_trace(n,B,c),signed_trace(n,{(z,y):k for (y,z),k in B.items()},
                                             {(z,y):d for (y,z),d in c.items()}))
    assert tc<=tau
    q = [[rng.choice([-1,1]) for k in S] for s in I]
    row = [[rng.randrange(2) for y in S] for s in I]
    col = [[rng.randrange(2) for z in S] for s in I]
    for h in (1,2,3):
        probes = list(product(I,repeat=h))
        size = len(probes)
        K = [rng.randrange(2) for k in S]
        V = [[K[k]*prod(q[s][k] for s in u) for k in S] for u in probes]
        # An arbitrary rational orthogonal residual on the label axis.
        t = [rng.choice([-1,1]) for k in S]
        Z = [[n*v[k]-dot(t,v)*t[k] for k in S] for v in V]  # divide by n
        assert sum(dot(v,w) for v,w in zip(Z,V))*n==sum(dot(v,v) for v in Z)
        assert all(dot(v,v)<=n**3 for v in Z)
        mom = Q(sum(dot(v,w)**4 for v,w in product(Z,repeat=2)), size**2*n**12)
        a = [[rng.choice([-1,1]) for _ in S] for u in probes]
        b = [[rng.choice([-1,1]) for _ in S] for u in probes]
        H = [[sum(a[i][y]*b[i][z]*c[y,z] for y,z in F) for F in fibers]
             for i in range(size)]
        score = Q(sum(dot(v,w) for v,w in zip(Z,H)),size*n**3)
        assert score**16<=tc*mom
        stats['signed tests']+=1
        stats['nonzero scores']+=int(score!=0)
        for directions in product((0,1),repeat=h):
            # One slot per probe. Replace one row or column factor by its mean.
            j = rng.randrange(h)
            index = directions[j]
            U = (row,col)[index]
            def rest(u,e):
                return prod((row,col)[d][s][e[d]] for l,(s,d) in
                            enumerate(zip(u,directions)) if l!=j)
            def sel(u,e):
                return U[u[j]][e[index]]*rest(u,e)
            cut = max(sum(abs(sum((n*x-sum(v))*sgn for x,sgn in zip(v,f)))
                          for v in U) for f in product((-1,1),repeat=n))
            loss = 0
            for i,u in enumerate(probes):
                for k,F in enumerate(fibers):
                    L = sum(sel(u,e) for e in F)
                    loss += abs(n*L-sum(U[u[j]])*sum(rest(u,e) for e in F))
                    lifted = sum(sel(u,e)*K[k]*prod(q[s][B[e]] for s in u) for e in F)
                    assert V[i][k]*L==lifted
                    for threshold in (1,2,3):
                        recovered = Q(lifted,max(threshold,L))
                        assert (V[i][k]-recovered)**2<=int(L<threshold)
                        stats['inverse cutoffs']+=1
            assert loss*len(I)<=cut*n*(size//len(I))*len(I)
            stats['averaged cut tests']+=1
    stats['boards']+=1


for n in range(2,7):
    for _ in range(8):
        trial(n)
print(dict(stats))
