"""Integer tests of tensor-responses.md. Includes a two-label negative control."""
from itertools import product
from random import Random
from collections import Counter
from math import prod

rng = Random(1157347)
stats=Counter()
sides=((0,1),(2,3),(0,2),(1,3))
alt=(1,-1,-1,1)


def alternating(vec):
    return any(all(x*y*sign>0 for x,y in zip(vec,alt)) for sign in (-1,1))


for vec in product(range(-4,5),repeat=4):
    witness=any(vec[i] and vec[i]*vec[j]>=0 for a,b in sides for i,j in [(a,b),(b,a)])
    assert witness==(any(vec) and not alternating(vec))
    stats['side tests']+=1

# Positive response weights need not give an injective triangular system
# on the full additive tensor space for a single frozen label pair.
alpha=((1,1,-1,-1),(1,-1,1,-1),(-1,1,-1,1),(-1,-1,1,1))
for v in list(alpha)+list(zip(*alpha)):
    assert sum(x*y for x,y in zip(v,alt))==0
for a,b in product(sides,repeat=2):
    entries=[alpha[i][j] for i,j in product(a,b)]
    assert set(entries)=={-1,1}
    weights=[entries.count(-x) for x in entries]
    assert min(weights)>0 and sum(x*y for x,y in zip(entries,weights))==0
    stats["cancelling faces"]+=1

# The normalized kernels X(p,s)=1_{colour(p xor s)=v} have exact Walsh SVD.
# All matrix components below are multiplied by n.
for n in (8,16):
    A=range(n)
    chi=[[(-1)**bin(i&j).count("1") for j in A] for i in A]
    for rep in range(8):
        colour=[rng.randrange(4) for p in A]
        weights=[[sum(chi[a][p] for p in A if colour[p]==v) for a in A] for v in range(4)]
        ranks=[sorted(A,key=lambda a:-abs(w[a])) for w in weights]
        def mat(v,indices):
            return [[sum(weights[v][a]*chi[a][p^s] for a in indices) for s in A]
                    for p in A]
        X=[mat(v,A) for v in range(4)]
        for p,s,v in product(A,A,range(4)):
            assert X[v][p][s]==n*(colour[p^s]==v)
        for k in (1,2):
            D=[mat(v,ranks[v][:k]) for v in range(4)]
            K=2*k+1
            residual=[mat(v,ranks[v][K:]) for v in range(4)]
            for h in (1,2,3):
                freq={a for ix in ranks for a in ix[:k]}
                active={0}
                for _ in range(h):
                    active={a^b for a,b in product(active,freq)}
                assert len(active)<=(4*k)**h
                for _ in range(4):
                    labels=[rng.randrange(n) for _ in range(h)]
                    v=[rng.randrange(4) for _ in range(h)]
                    mark=[rng.randrange(2) for _ in A]
                    vec=lambda j:[prod((D if i<j else X)[v[i]][p][labels[i]]
                                        for i in range(h)) for p in A]
                    vals=[vec(j) for j in range(h+1)]
                    for a in set(A)-active:
                        assert sum(x*y for x,y in zip(vals[h],chi[a]))==0
                        stats["head support"]+=1
                    changes=[0]*n
                    for i in range(h):
                        J=[mark[p]*prod((D if j<i else X)[v[j]][p][labels[j]]
                                        for j in range(h) if i!=j) for p in A]
                        for p in A:
                            changes[p]+=J[p]*(X[v[i]][p][labels[i]]-D[v[i]][p][labels[i]])
                        R=residual[v[i]]
                        # Mean over labels and sum over projected frequencies.
                        lhs=sum(sum(chi[a][p]*J[p]*R[p][s] for p in A)**2
                                for a,s in product(active,A))
                        ft=[sum(J[p]*chi[a][p] for p in A) for a in A]
                        tail=ranks[v[i]][K:]
                        exact=n*sum(weights[v[i]][b]**2*ft[a^b]**2
                                    for a,b in product(active,tail))
                        cap=max(weights[v[i]][b]**2 for b in tail)
                        assert lhs==exact<=n*n*cap*len(active)*sum(x*x for x in J)
                        assert cap*K<=n*n
                        stats["residual traces"]+=1
                        stats["positive traces"]+=int(lhs>0)
                    assert changes==[mark[p]*(vals[0][p]-vals[h][p]) for p in A]
                    stats["products"]+=1
print(dict(stats))
