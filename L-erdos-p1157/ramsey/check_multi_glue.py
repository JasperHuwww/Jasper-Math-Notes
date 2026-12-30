"""Exact finite tests for weighted-glue §6. No asymptotic tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product,combinations
from random import Random
from math import prod

rng=Random(1157289)
count=Counter()


def slots(k):
    m=k+int(k%2==0)
    S=[tuple(j*m+(i+t*j)%m for j in range(k))
       for t in (0,1) for i in range(m)]
    assert Counter(a for s in S for a in s)==Counter({i:2 for i in range(m*k)})
    assert len(S)*(len(S)-1)//2%2
    for s,r in combinations(S,2):
        assert len(set(s)&set(r))<=1
        count["pair_intersections"]+=1
    return S


def table_test():
    S=slots(3)
    assign=[tuple(4*v[a]+2*v[b]+v[c] for a,b,c in S)
            for v in product(range(2),repeat=9)]
    # Unnormalised expression on a three-dimensional binary box.
    def density(B):
        return Q(sum(prod(B[i] for i in v) for v in assign),512)
    points=list(product(range(2),repeat=3))
    sets=[{0},{1},{0,1}]
    boxes=[[i for i,p in enumerate(points) if all(x in J for x,J in zip(p,A))]
           for A in product(sets,repeat=3)]
    def cut(B):
        return Q(max(abs(sum(B[i] for i in box)) for box in boxes),8)
    for B in product(range(2),repeat=8):
        A=tuple(rng.randrange(2) for _ in range(8))
        t=density(B)
        assert t>=Q(sum(B),8)**27
        assert abs(t-density(A))<=6*cut([a-b for a,b in zip(A,B)])
        # Arbitrary thinned activation and random product coarsening.
        mask=tuple(b*rng.randrange(2) for b in B)
        coords={j for j in range(3) if rng.randrange(2)}
        J=lambda p:tuple(p[j] for j in sorted(coords))
        blocks=[[i for i,p in enumerate(points) if J(p)==v] for v in set(map(J,points))]
        rho=Q(sum(B),8)
        deviation=cut([x-rho for x in B])
        loss=sum(max(Q(0),sum(mask[i] for i in K)-len(K)*rho) for K in blocks)/8
        assert loss<=len(blocks)*deviation
        count["binary_tables"]+=1


def labels(l):
    side=list(product(range(l),repeat=2))
    def L(p):
        return tuple((p[j][0]+p[(j+1)%3][1])%l for j in range(3))
    for k in (1,2):
        for J in combinations(range(3),k):
            counts=Counter((tuple(p[j] for j in J),L(p))
                           for p in product(side,repeat=3))
            if k==1:
                assert len(counts)==l**5 and set(counts.values())=={l}
            else:
                assert len(counts)==l**6 and set(counts.values())=={1}
            count["conditional_atoms"]+=len(counts)
    if l==2:
        # One shared variable makes two labels conditionally independent uniform.
        S=slots(3)
        for s,t in combinations(S,2):
            keys=sorted(set(s+t))
            atoms=Counter()
            for v in product(side,repeat=len(keys)):
                data=dict(zip(keys,v))
                atoms[L([data[i] for i in s]),L([data[i] for i in t])]+=1
            assert len(atoms)==l**6 and len(set(atoms.values()))==1
            count["slot_laws"]+=1


if __name__=="__main__":
    for k in range(2,34):
        slots(k)
    table_test()
    for l in range(2,6):
        labels(l)
    print(dict(count))
