"""Finite accounting for binary-return. No claims about limiting hypotheses."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from random import Random

rng = Random(1157285)
cnt = Counter()


def angular(m):
    # Independent isotopies on the four blocks. The occupied mask is arbitrary.
    bit = lambda a: a // m
    R = range(2*m)
    E = set()
    for a,b in product(range(2),repeat=2):
        p,q,r = (rng.sample(range(m),m) for _ in range(3))
        E.update((a*m+x,b*m+i,(a^b)*m+r[(p[x]+q[i])%m])
                 for x,i in product(range(m),repeat=2)
                 if rng.randrange(7)<4)
    T = {(t,i):x for x,i,t in E}
    N = {(t,x):i for x,i,t in E}
    F = {(x,i) for x,i,t in E}
    assert len(E)==len(T)==len(N)==len(F)
    f = lambda x,i: 2*((x,i) in F)-1
    I = {i for i in range(m) if rng.randrange(5)}
    row = {y:[rng.choice((-1,1)) for k in R] for y in range(m,2*m)}
    eligible = [(t,i) for t,i in T if bit(t) and i in I]
    assert len(eligible)==sum(i in I and bit(x) for x,i,t in E)
    assert len({(t,T[t,i]) for t,i in eligible})==len(eligible)
    for t,i in eligible:
        y=T[t,i]
        assert bit(y)
        lhs = bad = rhs = 0
        for x in range(m):
            if (t,x) not in N:
                continue
            k=N[t,x]
            assert bit(k)
            lhs += f(x,i)!=-row[y][k]
            bad += f(x,i)==f(y,k)
            rhs += f(y,k)!=row[y][k]
            cnt["masked_flips"]+=1
        assert abs(rhs-bad)<=lhs<=rhs+bad
        assert rhs<=sum(f(y,k)!=row[y][k] for k in range(m,2*m))
        cnt["transfer_bounds"]+=1


def refine(m):
    # A balanced distribution on two bits is (a,b,b,a).
    for i,j in product(range(m+1),repeat=2):
        X,Y = [(a,m-a,m-a,a) for a in (i,j)]
        for mask in range(1,16):
            H=[k for k in range(4) if mask>>k&1]
            cnt["tested_quotients"]+=1
            if any(X[x]!=Y[x^k] for k in H for x in range(4)):
                continue
            if any(X[x]*Y[y] and (x^y not in H)
                   for x,y in product(range(4),repeat=2)):
                continue
            assert len({a for a in X+Y if a})==1
            q=sum(a>0 for a in X)
            assert q in (2,4)
            assert q==2 or Q(max(Y),4*m)==Q(1,8)
            cnt["compatible_quotients"]+=1


def paths(m):
    # On a cross pair of halves paths factor at the middle vertex.
    A,B = range(m),range(m,2*m)
    D={(i,k) for i in A for k in B if rng.randrange(3)==0}
    H={(k,i) for k in B for i in A if rng.randrange(3)==0}
    p=[sum((k,i) in H for k in B) for i in A]
    q=[sum((i,k) in D for k in B) for i in A]
    S={i for i in A if p[i]<=q[i]}
    loss=sum(i not in S for i,k in D)+sum(i in S for k,i in H)
    paths=sum((k,i) in H and (i,l) in D for i,k,l in product(A,B,B))
    assert paths==sum(x*y for x,y in zip(p,q))
    assert loss==sum(min(x,y) for x,y in zip(p,q))
    assert loss**2<=m*paths
    cnt["deletions"]+=1


for m in range(2,15):
    for _ in range(16):
        angular(m)
        paths(m)
    refine(m)
for i in range(121):
    a=Q(i,120)
    for j in range(121):
        d=Q(j,480)
        if d>=Q(1,6) and d<=a/4:
            assert a>=Q(2,3)
            assert a>Q(2,3) or d==a/4
            bound=(1-a)/4+max(Q(1,6),a/4)/2
            assert bound==(2-a)/8 and bound<=Q(1,6)
            assert (bound==Q(1,6))==(a==Q(2,3))
            cnt["cap_bounds"]+=1
print(dict(cnt))
