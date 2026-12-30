"""Exact tests for end-rectangles.md. Run on finite, irregular projection masks."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from math import isqrt
from itertools import product

rng = Random(1157658)
stats = Counter()

def f(x):
    return x*(4-x)/(4+x)

def j(x):
    return 32/(4+x)**2-1

def sq(x):
    return x*x/3*(1/(4+x)+1/(12+x))

def scalar():
    r=F('.0022')
    d=F('.4774')
    assert F(1,2)-10*r-116*r*r>d
    y=F('.15')
    L=1-j(y)/2
    J=(f(y)-j(y)*y)/2
    assert L*(1-d)<F('.3') and (L-F('.3'))*d/3-J>F('.03789')
    assert sq(d)>F('.02305')
    assert F(2867,1000)**2< 300*F(1,6)**2
    assert F(2867,1000)**2<1000*(F(1,3)*(F(1,5)+F(1,13)))**2
    for n,goal in [(120000,'.01085'),(100000,'.01050'),(40000,'.00820'),
                   (10000,'.00265'),(7200,'.00110'),(6000,'.00012')]:
        b=F(isqrt((2867**2*10**24)//n)+1,10**15)
        assert b*b*n>F('2.867')**2
        value=(d*max(0,F('.03789')-b)+d*d*max(0,F('.02305')-b))/(F('1.60')-b)-29*r*r
        print(n,float(value))
        assert value>F(goal)
    for i,k in product(range(1,101),range(101)):
        s,u=F(i,100),F(k,100)
        assert f(u)<=f(s)+j(s)*(u-s)
        assert sq(s)==s/3-(f(s)/3+f(s/3))/2
        q=max(u,s*s/3+(1-s)*u)
        cost=q-f(q)/2-F('.3')*u
        assert cost>=min(s*s/6,s/15)
        if s>=d:
            assert cost>F('.03789')
        assert q-f(q)/2>=L*q-J
        stats['thresholds']+=1

def mean(values):
    return sum(values,F(0))/len(values)

def profiles():
    for _ in range(220):
        n=rng.randrange(2,10)
        beta=F(rng.randrange(1,n+1),n)
        G=[[rng.randrange(2) for _ in range(n)] for _ in range(n)]
        mark=[[G[x][z]*rng.randrange(2) for z in range(n)] for x in range(n)]
        v=[F(rng.randrange(11),10) for _ in range(n)]
        W=[[2*x/beta for x in row] for row in mark]
        for _ in range(n):
            B=[F(rng.randrange(11),10) for _ in range(n)]
            D=mean(B)
            C=[mean([B[i]*W[i][z] for i in range(n)]) for z in range(n)]
            U=[mean([B[i]*(2*G[i][z]-1) for i in range(n)]) for z in range(n)]
            for c,u in zip(C,U):
                assert beta*c<=D+u
                stats['cap entries']+=1
            err=mean([B[i]*abs(mean(W[i])-1) for i in range(n)])
            assert abs(mean(C)-D)<=err
            h=mean([max(0,m-j(beta)) for m in v])
            slack=max(0,h-(f(beta)-beta*j(beta)))
            lhs=mean([m*c for m,c in zip(v,C)])
            assert lhs<= D*f(beta)/beta+j(beta)*err+(D*slack+mean([abs(x) for x in U]))/beta
            stats['finite row corrections']+=1

def retention():
    # The two forward cuts use a common start and different end cells.
    for b,s,i,x,z in product("BLJ","BLJ",range(2),range(2),range(2)):
        protected=(s=="B" or b=="L")
        for end in [x,z]:
            hit=i*(1-end)
            assert int(protected)*hit<=int(b=="L")*i+int(s=="B")*(1-end)
            stats['membership tests']+=1
    for _ in range(1000):
        m=[rng.randrange(21) for _ in range(3)]
        rem=[F(x*rng.randrange(11),10) for x in m]
        T=rng.randrange(24)
        assert max(0,sum(rem)-T)>=sum(max(0,x-T)-(x-y) for x,y in zip(m,rem))
        stats['shared tips']+=1

if __name__=="__main__":
    scalar()
    profiles()
    retention()
    print(stats)

