"""Check the local estimates of coset-cycles.md with deterministic examples."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt, cos, pi
from random import Random
import cmath

rng = Random(1157644)


def scalar():
    c = Q(131,500)
    hi = Q(223607,100000)
    assert hi**2 > 5
    a = (3+hi)/6
    assert a*a/3 + (1-a)**2/2 < c
    assert Q(3,10)*(1-c)/(Q(1,5)-Q(1,8))==Q(369,125)
    e0 = Q(19,250)
    def J(e):
        return (1-2*e)**4 - Q(1,2) - (3*e-6*e**2)/2 + Q(369,125)*(2*e-Q(1,8))
    ds = -8*(1-2*e0)**3 - Q(3,2) + 6*e0 + Q(738,125)
    assert ds == -Q(71881,3906250)
    assert J(e0) == Q(278443,1953125000)
    assert J(e0) - ds*ds/12 > Q(1,10000)
    for i in range(1001):
        e=Q(i,1000)
        assert J(e)>=J(e0)+ds*(e-e0)+3*(e-e0)**2
    print("rational gap",J(e0)-ds*ds/12)


def cycles():
    # An assignment is a cyclic list of frequencies. Compare survival by
    # averaging the products of cosines with a separate signed-subset sum.
    counts = [0,0,0]
    for p,r in [(3,2),(5,2),(7,2),(17,2),(3,3),(5,3),(11,4)]:
        n = 2*r
        arrays = (product(range(1,p),repeat=n) if p**n<100000 else
                  [tuple(rng.randrange(1,p) for _ in range(n)) for i in range(100)])
        for labels in arrays:
            bits={0:1}
            good=True
            for i,lbl in enumerate(labels):
                nxt={}
                for x,w in bits.items():
                    for bit in (-1,1):
                        z=(x+bit*lbl)%p
                        if z==0 and i<n-1:
                            good=False
                        nxt[z]=nxt.get(z,0)+w
                bits=nxt
            count=bits.get(0,0)
            mean=sum(prod_cos(p,x,labels) for x in range(p))/p
            assert abs(mean-count/2**n)<1e-10
            if good:
                # The prefix-only condition does not suffice in general.
                good=not any(sum(a*b for a,b in zip(labels,s))%p==0
                             for s in product((-1,0,1),repeat=n)
                             if 0<s.count(0)<n)
            if good:
                assert count<=2
            counts[0]+=1
            counts[1]+=good
            counts[2]+=count>2
    # Powers of two plus one balancing label guarantee precisely one
    # relation up to sign on cycles of arbitrary fixed length.
    for r in range(2,10):
        n=2*r
        labels=[1<<i for i in range(n-1)]+[(1<<(n-1))-1]
        modulus=2**(n+1)+1
        assert sum(sum(x*y for x,y in zip(z,labels))%modulus==0
                   for z in product((-1,1),repeat=n))==2
    assert all(counts)
    print("cycle labels, passing, excluded with >2",counts)


def prod_cos(p,x,labels):
    ans=1.
    for a in labels:
        ans *= cos(2*pi*x*a/p)
    return ans


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def unit():
    v=[rng.gauss(0,1) for i in range(3)]
    return [x/sqrt(dot(v,v)) for x in v]


def rotations():
    # Compute all rotations using a fixed vertex and an adjacent vertex.
    phi=(1+sqrt(5))/2
    V=[]
    for a,b in product((-1,1),repeat=2):
        v=[0,a,b*phi]
        for j in range(3):
            V.append([x/sqrt(1+phi**2) for x in v[j:]+v[:j]])
    def frame(u,v):
        t=dot(u,v)
        w=[(y-t*x)/sqrt(1-t*t) for x,y in zip(u,v)]
        z=[u[(i+1)%3]*w[(i+2)%3]-u[(i+2)%3]*w[(i+1)%3] for i in range(3)]
        return [u,w,z]
    frames=[frame(x,y) for x in V for y in V if abs(dot(x,y)-1/sqrt(5))<1e-9]
    assert len(frames)==60
    def orbit(v):
        b=[dot(w,v) for w in frames[0]]
        return [[dot(b,z) for z in zip(*frame)] for frame in frames]
    for v in V:
        for x in orbit(v):
            assert max(dot(x,u) for u in V)>1-1e-10
    equality=0
    for u,v in list(product(V,repeat=2))+[(unit(),unit()) for _ in range(1000)]:
        X=[abs(dot(u,x)) for x in orbit(v)]
        for k in (2,4):
            assert abs(sum(z**k for z in X)/60-1/(1+k))<1e-10
        assert sum(X)/60 <= (1+sqrt(5))/6+1e-10
        equality += abs(sum(X)/60-(1+sqrt(5))/6)<1e-10
    assert equality==144
    print("rotation tests, sharp",1144,equality)


def lists():
    # C_p with several orbits. Check both row and column budgets, including
    # the extra copy of b_0 on the left of (7).
    c=131/500
    total=0
    for p in (5,7,9,11):
        U=range(p)
        chi=[[cmath.exp(-2j*pi*i*k/p) for k in U] for i in U]
        for count in (1,2,4):
            signs=[[[rng.choice((-1,1)) for k in U] for a in range(count)]
                   for _ in range(24)]
            def weights(f,g):
                rows=[[x*y for x,y in zip(va,vb)] for va,vb in zip(f,g)]
                return [sum(abs(dot(row,w)/p)**2 for row in rows)/count for w in chi]
            matrix=[[weights(F,G) for G in signs] for F in signs]
            for t in (1,3,7):
                lists=[{0}|{k for k in U if sum(w[k]>c for w in row)>=t} for row in matrix]
                for i,row in enumerate(matrix):
                    for j,w in enumerate(row):
                        B=sum(w[k] for k in lists[i]|lists[j])
                        assert B+w[0]<=sum(w[k] for l in (lists[i],lists[j]) for k in l)+1e-10
                        if all(w[k]<=c+1e-10 for k in set(U)-lists[i]-lists[j]):
                            assert dot(w,w)<=c+(.5-c)*B+w[0]/2+1e-10
                        total+=1
    print("pair list budgets",total)


if __name__ == "__main__":
    scalar()
    cycles()
    rotations()
    lists()
