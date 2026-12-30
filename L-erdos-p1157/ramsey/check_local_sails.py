"""Finite component checks for local-sails.md. No enumeration of arbitrary lifts."""
from collections import Counter
from itertools import product, permutations, combinations
from functools import reduce
from operator import xor
from fractions import Fraction as F
from random import Random

rng = Random(11571086)


def plane():
    def roles(p,h):
        return next((x,y,x^y) for x,y in permutations((p,h,p^h),2)
                    if (x&-x)<(y&-y) and not x&(y&-y))
    tests = [((3,4,7),1,[31,21,31]), ((1,2,3),7,[13,23,13]),
             ((1,6,7),2,[12,31,32]), ((2,4,6),1,[21,21,21]),
             ((2,4,6),3,[23,21,23])]
    for B,h,code in tests:
        assert roles(B[0],B[1])==B
        for p,c in zip(B,code):
            L=roles(p,h)
            assert c==10*(L.index(p)+1)+L.index(h)+1
    assert [roles(p,1)==roles(p,3) for p in (2,4,6)] == [True,False,False]
    print("ordered spoke roles",3*len(tests))


def labels():
    n = 0
    for d in range(3,7):
        V = range(1,1<<d)
        for p in V:
            reps = [x for x in V if x<x^p]
            for u in (0,1):
                g = [a for a in range(1<<d) if bin(a&p).count("1")%2==u]
                for x,y in combinations(reps,2):
                    z = min(x^y,x^y^p)
                    law = Counter(tuple(bin(a&j).count("1")%2 for j in (x,y,z))
                                  for a in g)
                    assert len(law)==4 and set(law.values())=={1<<(d-3)}
                    assert len({reduce(xor,t) for t in law})==1
                    for i,j in combinations(range(3),2):
                        assert len({(t[i],t[j]) for t in law})==4
                    n += 1
    print("pairwise independent triples of functional evaluations",n)


def parity():
    # Pairwise-independent fair triples of signs are mixtures of the two
    # parity classes. The zero-hit endpoint forces the negative one.
    n = 0
    for q in range(1,25):
        for k in range(q+1):
            law={t:(k if reduce(xor,t) else q-k) for t in product((0,1),repeat=3)}
            assert all(sum(a for t,a in law.items() if t[i]==b and t[j]==c)==q
                       for i,j in combinations(range(3),2) for b,c in product(range(2),repeat=2))
            if law[1,1,1]==0:
                assert all((2*x-1)*(2*y-1)*(2*z-1)==-1 for (x,y,z),a in law.items() if a)
            n += 1
    print("pairwise uniform three-sign laws",n)


def correlated():
    # Three pairwise independent group values with product signs -1. Every
    # bit corresponds to a private centre choice. Compare two such tests.
    n = 0
    for d in (1,2,3,4):
        for _ in range(40):
            q=rng.randrange(1,9)
            masks=[rng.randrange(1,2**d) for w in range(q)]
            shift=[rng.randrange(2) for w in range(q)]
            def bit(m,x):
                return bin(m&x).count("1") % 2
            def table(x):
                return [2*(bit(m,x)^a)-1 for m,a in zip(masks,shift)]
            def mid(x):
                return [2*bit(m,x)-1 for m in masks]
            G=range(2**d)
            for x,y in product(G,repeat=2):
                assert all(a*b*c==-1 for a,b,c in zip(table(x),mid(x^y),table(y)))
            total=0
            for i,j in product(range(q),repeat=2):
                x=sum(t[i]*t[j] for t in map(table,G))
                y=sum(t[i]*t[j] for t in map(mid,G))
                assert y*len(G)==x*x
                total += y
                n += 1
            assert total>=q*len(G)
    print("same-centre square identities",n)


def patterns():
    n = 0
    # Four rectangles cover a 4 x 4 space exactly. Confirm single-input
    # density and the mixture identity by reconstructing all partitions.
    bits=[set(A) for A in combinations(range(4),2)]
    rects=[(A,B,{(x,y) for x in A for y in B}) for A,B in product(bits,repeat=2)]
    for S in combinations(rects,4):
        if len(set.union(*(a[2] for a in S)))<16:
            continue
        for A,B,R in S:
            assert [sum((x,y) in R for y in range(4)) for x in range(4)]==[
                2*int(x in A) for x in range(4)]
        n += 1
    print("rectangular partitions of the four by four table", n)


def bessel():
    n = 0
    # Pairwise independent vectors with sixteen values. The vectors need
    # not be jointly independent. Use direct sums of binary evaluations.
    for d in (2,3):
        vec = range(1,1<<d)
        labels = list(product(range(1<<d),repeat=4))
        N = len(labels)
        groups = {w:[sum((bin(x&w).count("1") % 2)<<j for j,x in enumerate(u))
                     for u in labels] for w in vec}
        for u,v in combinations(vec,2):
            law=Counter(zip(groups[u],groups[v]))
            assert len(law)==256 and set(law.values())=={N//256}
        for _ in range(80):
            selected = rng.sample(range(N),rng.randint(1,N-1))
            p = F(len(selected),N)
            err = F(0)
            for w in vec:
                hist=Counter(groups[w][i] for i in selected)
                projections=[F(hist[x],N//16)-p for x in range(16)]
                err += sum(x*x for x in projections)/16
                n += 1
            assert err <= p*(1-p)
        # Affine evaluations are three-wise independent but a common
        # directional derivative is repeated in every parallel pair.
        U = [(x,b) for x in range(1<<d) for b in range(2)]
        def sign(a,u):
            return (bin(a&u[0]).count("1")%2)^u[1]
        for triple in combinations(vec,3):
            assert len({tuple(sign(a,u) for a in triple) for u in U})==8
        for w in vec:
            if w > 1:
                assert all(sign(w,u)^sign(w^1,u)==(u[0]&1) for u in U)
    print("Bessel projections and affine controls",n,2)


if __name__=="__main__":
    plane()
    labels()
    parity()
    correlated()
    patterns()
    bessel()
