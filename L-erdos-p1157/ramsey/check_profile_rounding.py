"""Finite audit of the binary list estimate, its obstruction and the exponents."""
from collections import Counter
from itertools import product, combinations
from fractions import Fraction as Fr
from random import Random


def audit(X,Z,W,K,scale,m,stats):
    # All vertex and edge weights are integers in units 1/scale.
    # X,Z are the word histograms. 1/K is used as the lower density.
    assert sum(X.values())==sum(Z.values())==scale
    words = set(X) | set(Z)
    assert len(words)<=2**m
    left,right = Counter(),Counter()
    for (x,z),v in W.items():
        left[x]+=v
        right[z]+=v
    a = max(sum((c*sgn-d*sgn) for k in words if (c:=V[k])*sgn>(d:=U[k])*sgn)
            for V,U in [(left,X),(right,Z)] for sgn in (-1,1))
    # Only the one-sided errors on equal-word rectangles are needed.
    b = max([0]+[W[w,w]*scale-K*X[w]*Z[w] for w in words])
    D = sum(t for (x,z),t in W.items() if x!=z)
    xi = max(sum(t for (x,z),t in W.items() if ((x^z)>>j)&1) for j in range(m))
    assert D<=m*xi
    H = [w for w in words if 2*K*K*X[w]>(2*K-1)*scale]
    assert len(H)<=K
    x0,z0 = (sum(T[w] for w in words if w not in H) for T in (X,Z))
    L = sum(W[w,w] for w in words if w not in H)
    assert z0-a-D<=L
    assert 2*K*scale*L<=(2*K-1)*z0*scale+2*K*(2**m)*b
    assert z0*scale<=2*K*((D+a)*scale+(2**m)*b)
    assert x0<=z0+D+2*a
    if m>2**K:
        classes = Counter()
        for j in range(m):
            classes[tuple(w>>j&1 for w in H)] += 1
        assert max(classes.values())>1
        gaps = [max(sum(T[w] for w in words if ((w>>j)^(w>>k))&1) for T in (X,Z))
                for j,k in combinations(range(m),2)
                if all(((w>>j)^(w>>k))&1==0 for w in H)]
        assert max(gaps)<=max(x0,z0)
        bound = ((2*K+1)*m*xi+(4*K+1)*a)*scale+2*K*2**m*b
        assert max(gaps)*scale<=bound
        stats['strictly useful'] += bound<scale**2
        stats['positive gaps'] += max(gaps)>0 and bound<scale**2
        stats['colliding coordinates'] += len(gaps)
    stats['profile cases'] += 1


def examples(stats):
    for K in (2,4,8):
        W = [sum(1<<j for j in range(2**K) if j>>i&1) for i in range(K)]
        assert all(sum(((w>>p)^(w>>q))&1 for w in W)>=1
                   for p,q in combinations(range(2**K),2))
        assert len({tuple((w>>p)&1 for w in W) for p in range(2**K)})==2**K
        stats['block examples'] += 1
    # For 4 heavy words, add a 17th bit that differs from one of the
    # original 16 only on one light word. Marked mass there is omitted.
    K,m = 4,17
    W = [sum(1<<j for j in range(16) if j>>i&1) for i in range(K)]
    for t in range(1,63):
        T = Counter({w:100000 for w in W})
        T[1<<16] = t
        G = Counter({(w,w):99900 for w in W})
        audit(T,T,G,K,sum(T.values()),m,stats)


def toy(rng,stats):
    # Uniform marginals up to explicit errors, all marked subsets of 3 by 3.
    for n in (2,3,4,6,9):
        K=2 if n<4 else 4
        m=2**K+1
        for mask in (range(1<<(n*n)) if n<=3 else [rng.getrandbits(n*n) for _ in range(256)]):
            X,Z = [[rng.getrandbits(m) for _ in range(n)] for _ in range(2)]
            W = Counter()
            for i,j in product(range(n),repeat=2):
                W[X[i],Z[j]]+=K*(mask>>(n*i+j)&1)
            audit(Counter(X*n),Counter(Z*n),W,K,n*n,m,stats)


def exponents(stats):
    for u in range(15):
        K = 4*2**u
        h = 121+3*u
        k = 72+2*u
        P = 7*u+K-4
        q = 17+u+K
        A = 16+2*h+q
        assert A==279+P and q==14+(2+u)+K+1
        assert 80+2*u+40+u+1==h
        assert -2*k+h<=-23
        assert (2*K+2)*(2**K+1)*8*2**k*4<2**(160+P)
        assert Fr(2*K-1,2*K*K)>Fr(1,K+1)
        assert 322+P-A==43
        assert Fr(1,2)-Fr(2,256)-Fr(1,2**400)-Fr(1,2**43)>Fr(1,8)
        den = A+4+2*(h+10+q)
        assert den==587+15*u+3*(K-4)
        assert den+1<600+3*P
        stats['dyadic margins']+=1


if __name__=='__main__':
    stats = Counter()
    examples(stats)
    toy(Random(616),stats)
    exponents(stats)
    print(dict(stats))

