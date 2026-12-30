"""Finite score tests and CRT injections for third-pivot rounding."""
from fractions import Fraction as F
from itertools import product
from random import Random

rng=Random(792)
third=F(1,3)
ninth=third**2


def w(x,l):
    if x <= third:
        return 9*l*x*x
    if x <= 2*third:
        return l
    return 1-9*(1-l)*(1-x)**2


def scores():
    n=tight=0
    for a in range(901):
        x=F(a,900)
        loss=x*(1-x)*max(0,x-third)
        assert loss>=2*ninth*(x*x-w(x,ninth))
        tight+=loss==2*ninth*(x*x-w(x,ninth))
        for b in range(55):
            l=F(b,216)
            assert w(x,ninth)-w(x,l) <= max(0,1-9*l)*x*(1-x)/2
            n+=1
    assert (2*third)**2-((2*third)**3+2*third**3)==2*ninth*((2*third)**2-ninth)
    return n,tight


def injections():
    n=0
    for k in (1,2,3):
        F3=list(product(range(3),repeat=k))
        for mod,primes in [(3,[]),(9,[]),(15,[5]),(45,[5]),(105,[5,7])]:
            for _ in range(8):
                assigned={p:rng.sample(list(product(range(p),repeat=k)),len(F3)) for p in primes}
                lift={}
                for j,v in enumerate(F3):
                    lift[v]=tuple(rng.choice([z for z in range(t,mod,3)
                        if all(z%p==assigned[p][j][i] for p in primes)])
                        for i,t in enumerate(v))
                for x,y in product(F3,repeat=2):
                    if x==y:
                        continue
                    a,b=lift[x],lift[y]
                    assert all(any((u-v)%p for u,v in zip(a,b)) for p in [3]+primes)
                    for i in range(k):
                        for j in range(i):
                            assert (a[i]*b[j]-a[j]*b[i]-x[i]*y[j]+x[j]*y[i])%3==0
                    n+=1
    return n


def masks():
    # Order-3 and order-9 fibre groups with exponent 3.
    n=0
    for k in (1,2):
        vs=list(product(range(3),repeat=k))
        q=len(vs)
        for mask in range(1<<q):
            E=[a for i,a in enumerate(vs) if (mask>>i)&1]
            x=F(len(E),q)
            power=0
            for b in vs:
                vals=[sum(i*j for i,j in zip(a,b))%3 for a in E]
                u,v,h=[vals.count(i) for i in range(3)]
                t=F(u*u+v*v+h*h-u*v-v*h-h*u,q*q)
                if any(b):
                    assert t<=min(x*x,ninth)
                power+=t
            assert power==x
            n+=1
    return n


if __name__=="__main__":
    print("rational tests, first-step ties",scores())
    print("injected pairs",injections())
    print("fibre masks",masks())
