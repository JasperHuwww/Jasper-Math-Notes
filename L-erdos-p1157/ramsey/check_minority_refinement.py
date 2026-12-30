"""Rational comparisons and exact marked finite sums for minority-refinement.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_isolated_arcs import systems


def scalar(stats):
    r=Q('.0022')
    g=Q(3,10**7)
    assert 16*g<r*r==4*Q('.00000121')
    assert Q('4.5')*r/Q('.1')<Q('.125')
    assert Q('4.5')**2<20*Q('1.16')
    assert 9+5==14
    m=32*((2+16*r)/18+Q(1,8)+4*r)*(Q(1,18)+32*r)
    assert m<1
    assert 1-18*r>=Q('.9604')
    assert Q('.5')-19*r-28*r*r>Q('.45')
    margin=Q('.48')**5/84-2*g-58*r*r
    assert margin>Q('.000022')
    assert g/16==Q(3,160000000)
    print('mixed multiplier',float(m),'strict margin',float(margin))
    for k,b,claim in ((120000,Q('.008277'),Q('.0010265')),
                      (100000,Q('.009067'),Q('.0007982'))):
        assert k*b*b>=Q('2.867')**2
        t=Q('.48')
        gain=2*t*t*(2*t*t/(36+3*t)-b)/(Q('1.60')-b)-29*r*r
        assert gain>claim>Q(1,1000 if k==120000 else 1300)
        print(k,float(gain))
    for i in range(354):
        w=Q(i,1000)
        u=w*w
        assert u<Q(1,8)
        for j in range(23):
            v=Q(j,10000)
            ms=max(0,u*(Q(1,4)-u)/2-v*w/4)
            assert u<=18*ms+5*v*v
            stats['small label comparisons']+=1


def charges(stats):
    # Label classes 1 and 0 are source and sink majorities.
    for a,b,i,j in product((0,1,2),(0,1,2),(0,1),(0,1)):
        f=i==1 and j==0
        rev=i==0 and j==1
        if a==1 and b==0:
            assert f or i==0 or j==1
        if a==0 and b==1:
            assert rev or i==1 or j==0
        if a==b==1 and f:
            assert j==0
        if a==b==0 and f:
            assert i==1
        stats['endpoint cases']+=1


def board(n,E,stats,rng):
    R=range(n)
    P=[{} for s in R]
    T=[{} for s in R]
    for i,s,z in E:
        P[s][i]=z
        T[s][z]=i
    marked={(i,z) for i,s,z in E if rng.randrange(3)}
    for s in R:
        old=sum(i in P[s] and z in T[s] for i,z in marked)
        first=sum((i in P[s])*(2*(z in T[s])-1) for i,z in marked)
        second=sum(2*(i in P[s])-1 for i,z in marked)
        assert 4*old==len(marked)+2*first+second
        stats['union expansions']+=1
        for b in R:
            a=sum(i in P[s] for i in P[b])
            c=sum(z in T[s] for z in T[b])
            count=sum(i in P[s] and z in T[s] for i,z in P[b].items())
            rev=sum(i in P[b] and z in T[b] for i,z in P[s].items())
            plus=sum((P[b][i] in T[s]) and (P[s][i] in T[b]) for i in P[b].keys() & P[s].keys())
            minus=sum((P[b][i] not in T[s]) and (P[s][i] not in T[b]) for i in P[b].keys() & P[s].keys())
            assert count+rev==a+plus-minus
            signed=sum((2*(i in P[s])-1)*(2*(z in T[s])-1) for i,z in P[b].items())
            assert 4*count==signed+2*a+2*c-len(P[b])
            stats['ordered pair expansions']+=1
            stats['nonzero skew corrections']+=int(plus!=minus)
    stats['boards']+=1


if __name__=='__main__':
    stats=Counter()
    scalar(stats)
    charges(stats)
    rng=Random(635)
    for n,E in systems():
        board(n,E,stats,rng)
    print(dict(stats))

