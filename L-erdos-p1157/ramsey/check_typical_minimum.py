"""Independent exact rational checks for both seven-point contributions."""
from itertools import product, permutations, combinations, combinations_with_replacement
from math import prod
from collections import Counter
from fractions import Fraction as Q
from random import Random

rng=Random(1453)
patterns=[[(0,1,2),(0,3,4),(1,3,5),(2,4,5)],
          [(0,1,2),(0,3,4),(1,3,5),(2,4,6)],
          [(0,1,2),(0,3,4),(0,5,6),(1,3,5)]]


def check(n,F,D,brute):
    labels=range(n)
    pairs=list(product(labels,repeat=2))
    triples=list(product(labels,repeat=3))
    P={(a,b):sum(F[a,b,c] for c in labels) for a,b in pairs}
    u={a:sum(P[a,b] for b in labels) for a in labels}
    A=Q(sum(x*x for x in u.values()),n**5*D**2)
    B=Q(sum(x*x for x in P.values()),n**4*D**2)
    m=Q(sum(u.values()),n**3*D)
    C={(a,b):sum(P[a,c]*P[b,c] for c in labels) for a,b in pairs}
    T=Q(sum(x*x for x in C.values()),n**8*D**4)
    cube=Q(sum(x**3 for x in C.values()),n**11*D**6)
    split=Q(sum(F[x,a,b]*F[x,c,d]*P[a,c]*P[b,d]
                for x,a,b,c,d in product(labels,repeat=5)),n**7*D**4)
    sail=Q(sum(F[a,b,c]*P[x,a]*P[x,b]*P[x,c]
               for x,a,b,c in product(labels,repeat=4)),n**7*D**4)
    assert 3*B<=1+3*A-m*m
    assert split>=T-B*(1-B)/2
    assert sail*sail<=cube<=(T+A*B)/2
    bound=5+27*A+3*m*m+3*split+2*sail
    assert bound>=Q(9,2)
    if not brute:
        return
    fourth=[]
    mono=[]
    for edges in patterns:
        v=max(map(max,edges))+1
        signed=count=0
        for z in product(labels,repeat=v):
            terms=[F[tuple(z[x] for x in e)] for e in edges]
            signed+=prod(terms)
            count+=prod(D+t for t in terms)+prod(D-t for t in terms)
        fourth.append(Q(signed,n**v*D**4))
        mono.append(Q(count,n**v*(2*D)**4))
    assert fourth[1:]==[split,sail]
    assert 8*(3*mono[1]+2*mono[2])==bound
    return fourth,mono


def example():
    alphabet=list(product([-1,1],repeat=2))
    F={}
    for key in product(range(4),repeat=3):
        vec=[(a,b,a*b) for a,b in [alphabet[i] for i in key]]
        low=sum(a*x+b*y-2*c*z for (a,b,c),(x,y,z) in combinations(vec,2))
        high=sum(a[0]*b[1]*c[2] for a,b,c in permutations(vec))
        F[key]=low+2*high
    assert Counter(F.values())=={0:24,4:24,-12:12,12:4}
    fourth,mono=check(4,F,12,True)
    assert fourth==[Q(i,12**4) for i in (6,-6,-24)]
    assert 8*(3*mono[1]+2*mono[2])/5==1-Q(11,17280)
    for J in range(0,2401,24):
        for P in range(J//24+1):
            total=Q(5*J,12)-5*P
            cost=P*mono[0]+(J//4-6*P)*mono[1]+(J//6)*mono[2]
            assert cost<=total*(1-Q(11,17280))/8
    print("upper example:", fourth, mono)


if __name__=="__main__":
    example()
    for n in range(2,7):
        for j in range(100):
            table={key:rng.randrange(-7,8)
                   for key in combinations_with_replacement(range(n),3)}
            F={k:table[tuple(sorted(k))] for k in product(range(n),repeat=3)}
            check(n,F,7,j<4 and n<=4)
    print("500 exact moment checks, 12 additional full expansions, 5151 count profiles")
