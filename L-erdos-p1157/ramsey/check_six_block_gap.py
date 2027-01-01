"""Finite diagnostics for the two-scale comparison and the support obstruction."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

stats=Counter()


def subsets(n,k):
    return [frozenset(x) for x in combinations(range(n),k)]


def resampling():
    # The status of a variable on the 5-set determines which faces can change.
    for size in (2,3,4):
        for changed in subsets(5,size):
            fixed=set(changed)
            for new in range(32):
                active={i for i in range(5) if (new>>i)&1}
                if not fixed<=active or len(active) in (3,4):
                    continue
                stats['face resamplings']+=1
                if size>=3:
                    assert len(active)==5
                else:
                    assert len({int(i in active) for i in set(range(5))-fixed})==1


def half_lines():
    for n in (4,6,8):
        A=frozenset(range(n))
        parts=subsets(n,n//2)
        for X,Y in combinations(parts,2):
            assert (not X&Y)==(X==A-Y)
            stats['parallel sections']+=1
        for X,Y in product(parts,repeat=2):
            err=Q(len(X^Y),n)
            for m in (j for j in range(1,n+1) if n%j==0):
                for i in range(m):
                    I=frozenset(k for k in range(n) if k*m//n==i)
                    for B,C in [(X,A-Y),(A-X,Y)]:
                        mass=Q(len(I&B)+len(I&C),n//2)
                        assert mass>=2*Q(1,m)-2*err
                        if err<=Q(1,2*m):
                            assert max(len(I&B),len(I&C))*4*m>=n
                        stats['bin inequalities']+=1
    # Two equal Boolean maps of independent pairs of free labels are constant.
    for a,b in product(range(16),repeat=2):
        agree=all(((a>>i)&1)==((b>>j)&1) for i,j in product(range(4),repeat=2))
        assert agree==(a==b and a in (0,15))
        stats['rectangle comparisons']+=1


def predictor_cost():
    # Test all binary error masks on a 4-by-4 grid by their basis vectors.
    for n,m in [(4,2),(4,4),(6,2),(6,3),(8,4)]:
        prices=Counter()
        for x,y,z,t in product(range(n),repeat=4):
            if x*m//n==z*m//n and y*m//n==t*m//n:
                prices[x,y]+=1
        assert len(prices)==n*n and set(prices.values())=={(n//m)**2}
        stats['predictor atoms']+=len(prices)
    # Marginal collision alone would fail for two identical coupled permutations.
    law=[(0,1),(1,0)]
    assert sorted(x for x,y in law)==sorted(y for x,y in law)
    assert all(x!=y for x,y in law)


def graph(N,edges):
    adj=[set() for _ in range(N)]
    for x,y in edges:
        assert x!=y and y not in adj[x]
        adj[x].add(y)
        adj[y].add(x)
    return adj


def triangular(v,offset=0):
    labels=list(combinations(range(v),2))
    names={p:i+offset for i,p in enumerate(labels)}
    designated=[tuple(names[p] for p in combinations(t,2))
                for t in combinations(range(v),3)]
    edges=[p for triple in designated for p in combinations(triple,2)]
    return edges,designated


def check_degree(A,d):
    for x,W in enumerate(A):
        assert len(W)==2*d
        for y in W:
            assert len(W&A[y])==d
            stats['oriented edge codegrees']+=1


def test_supports():
    # At d=9/55, the triangular graph passes all support-level matching tests.
    edges,tri=triangular(11)
    A=graph(55,edges)
    check_degree(A,9)
    for x in range(55):
        mat=[tuple(j for j in t if j!=x) for t in tri if x in t]
        for (u,v),(s,t) in combinations(mat,2):
            assert sum(y in A[z] for y,z in product((u,v),(s,t)))==2
            stats['two-entry squares']+=1
    # Exhaustive cuts of one neighbourhood by a Gray code.
    vertices=sorted(A[0])
    S=set()
    cut=best=0
    for i in range(1,1<<len(vertices)):
        v=vertices[(i&-i).bit_length()-1]
        delta=9-2*len(S&A[v])
        cut+=(-delta if v in S else delta)
        S.symmetric_difference_update([v])
        best=max(cut,best)
    assert best==49 and Q(81-best,81)==Q(32,81)
    stats['cuts']+=1<<len(vertices)
    # Sharp residual arithmetic at 3/19. A K_333 and T(5).
    edges=[(x,y) for x,y in combinations(range(9),2) if x//3!=y//3]
    edges+=triangular(5,9)[0]
    A=graph(19,edges)
    check_degree(A,3)
    assert all((u//3!=v//3)==(v in A[u]) for u,v in combinations(A[0],2))
    assert max(len(set.intersection(*(A[u] for u in C)))
               for C in combinations(range(9,19),3))>0
    assert any(all(y in A[x] for x,y in combinations(C,2))
               for C in combinations(range(9,19),4))
    # At 1/6 two disjoint triangles meet both degree equations.
    check_degree(graph(6,list(combinations(range(3),2))+list(combinations(range(3,6),2))),1)
    assert Q(3,19)<Q(4,25)<Q(9,55)<Q(1,6)


if __name__=='__main__':
    assert __debug__
    resampling()
    half_lines()
    predictor_cost()
    test_supports()
    print(dict(stats))
