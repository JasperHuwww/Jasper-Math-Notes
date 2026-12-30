"""Exact tests of character moments, CRT matrices and shared differences."""
from collections import Counter
from itertools import product, permutations
from math import prod
from random import Random


def chi(x,p):
    y=pow(x%p,(p-1)//2,p)
    return y if y<=1 else y-p


def kernel(x,z,p):
    t=(x+z,x-z,x*x-z*z)[p%3]
    return chi(t,p)


def field_tests(rng):
    tests=0
    for p in (3,5,7,11,13,17,19,23,29,31,43,59,103):
        for x,z in product(range(p),repeat=2):
            assert sum(chi(x-t,p)*chi(z-t,p) for t in range(p))==p*(x==z)-1
        for _ in range(50):
            t=rng.randint(1,min(12,p))
            U=rng.sample(range(p),t)
            signs=[rng.choice([-1,1]) for _ in U]
            A=rng.sample(range(1,1000),rng.randint(2,70))
            for u in U:
                s=sum(chi(x-u,p) for x in A)
                z=sum((x-u)%p==0 for x in A)
                best=max(sum(chi(x-u,p) in [0,k] for x in A) for k in (-1,1))
                assert 2*best==len(A)+abs(s)+z
            scores=[sum(k*chi(x-u,p) for k,u in zip(signs,U)) for x in range(p)]
            for s in (1,2,3,4):
                gap=sum(x**(2*s) for x in scores)-p*(2*s*t)**s
                assert gap<=0 or gap*gap<=p*(2*s*t**(2*s))**2
                tests+=1
    return tests


def falling(m,n):
    return prod(m-i for i in range(n))


def graph(rng):
    P=(3,5,7)
    count=0
    for _ in range(10):
        A=rng.sample(range(1,3000),rng.randrange(6,16))
        weights={p:([rng.choice([-1,0,1]) for x in A],
                    [rng.choice([-1,0,1]) for z in A]) for p in P}
        H={p:[weights[p][0][i]*weights[p][1][j]*kernel(x,z,p)
              for i,x in enumerate(A) for j,z in enumerate(A)] for p in P}
        for r in (1,2,3):
            direct=sum(sum(v)**(2*r) for v in zip(*H.values()))
            total=0
            for seq in product(P,repeat=2*r):
                val=sum(prod(H[p][i] for p in seq) for i in range(len(A)**2))
                total+=val
                D=prod(set(seq))
                col=sum(z*z for z in Counter(x%D for x in A).values())
                odd=[p for p,n in Counter(seq).items() if n%2]
                bound_sq=col*col*prod((4*p if p in odd else p*p) for p in set(seq))
                assert val*val<=bound_sq
                count+=1
            assert total==direct
        for n in range(1,len(P)+1):
            s1=sum(sum(z*z for z in Counter(x%prod(seq) for x in A).values())
                   for seq in permutations(P,n))
            s2=sum(falling(sum((x-z)%p==0 for p in P),n) for x,z in product(A,repeat=2))
            assert s1==s2
    return count


rng=Random(1109297)
print('even field moment checks',field_tests(rng))
print('ordered prime tuples incl. repeats',graph(rng))
