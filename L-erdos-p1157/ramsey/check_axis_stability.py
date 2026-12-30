"""Exact constants and stability identities for the weighted tournament law."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import factorial
from random import Random

from check_isolated_arcs import systems


def scalar(stats):
    assert F(1,24)<F(1,4)**2
    assert (F(32,3)-8)**3>=9**3*F(1,10)**2
    assert 4**9*26**2<F('.413')**9*20**9
    assert (7*26)**2<F('.001')**2*20**9
    assert sum(F(7**i,factorial(i)) for i in range(20))>500
    # Uniform bounds at d=1. The powers used below are d^(9/2)
    # and d^(9/4), each at most d in the specified range.
    assert 26**2<F('.00604')**4*20**9
    assert 2**2<F('.00006')**2*20**9
    assert F('.413')+F('.001')+F('.007')+8*F('.0061')<F(1,2)
    for i,j in product(range(101),repeat=2):
        a,b=F(i,100),F(j,100)
        assert (a+b/2)/(1-F(1,4))<=(a+b)*F(4,3)
        x=a
        t=b
        assert 2*x*max(0,t-x)<=t*t/2
        if x>0:
            # Integral of twice (t-x)/t^3 between x and one.
            assert 2-x+(-2+x)-(-2/x+x/(x*x))==1/x
            h=max(x,F(1,2))
            right=4*max(x-F(1,2),0)-(1/h+x/F(1,2)**2-2/F(1,2)) if x>=F(1,2) else 0
            assert right==max(2-1/x,0)
        stats['scalar grid']+=1


def board(n,E,stats,rng):
    R=range(n)
    M=[{} for _ in R]
    for i,b,z in E:
        M[b][i]=z
    dom=[set() for _ in R]
    for i,b,z in E:
        dom[i].add(z)
    w=[rng.randrange(1,8) for i in R]
    W=sum(w)
    p=[sum(w[i] for i in m) for m in M]
    q=[sum(w[i] for i in R if z in dom[i]) for z in R]
    P=Q=cost=neg=bad=0
    for i,b,z in E:
        P+=w[i]*p[b]
        Q+=w[i]*q[z]
        out=w[i]
        for j in M[b]:
            g=z in dom[j]
            h=M[b][j] in dom[i]
            bad+=2*w[i]*w[j]*int(g and h)
            if i!=j and (not g if h!=g else i<j):
                out+=2*w[j]
        diff=2*(W-q[z])-out
        cost+=w[i]*abs(diff)
        neg+=w[i]*max(-diff,0)
    assert cost==2*W*sum(p)-P-2*Q+2*neg
    assert neg<=bad
    stats['boards']+=1
    stats['two-sided corrections']+=int(0<2*neg and cost>neg)


def area(stats):
    # Compare upper and lower hinge integrals for atomic size bias.
    for n in range(2,26):
        law=[F(2*i+1,2*n) for i in range(n)]
        assert sum(2*x/n for x in law)==1
        assert sum(2*x/n/x for x in law)==2
        assert sum(abs(2*x-1) for x in law)==sum(2*x*max(2-1/x,0) for x in law)
        values=[]
        for i in range(21):
            t=F(i,20)
            dp=t**3/3-sum(2*x*max(t-x,0) for x in law)/n
            dc=t**3/3+F(2,3)-t-sum(2*x*max(x-t,0) for x in law)/n
            assert dc-dp==F(2,3)-sum(2*x*x for x in law)/n
            values.append(dp-t*t)
        for a,b,c in zip(values,values[1:],values[2:]):
            assert a+c<=2*b
            stats['concavity checks']+=1


if __name__=='__main__':
    stats=Counter()
    scalar(stats)
    area(stats)
    rng=Random(634)
    for n,E in systems():
        board(n,E,stats,rng)
    print(dict(stats))

