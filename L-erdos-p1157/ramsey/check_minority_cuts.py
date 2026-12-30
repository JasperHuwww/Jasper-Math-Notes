"""Integer and rational checks for minority-cuts. No asymptotic host claim."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def margins(stats):
    for M in range(401):
        for m in range(1+M):
            charge=m if M>=100 else M+m-100
            assert (2*m+charge)*400<=16*M*m
            stats['activity comparisons']+=1
    assert (30-8)**2>16*30
    r=Q(1,1000)
    k=32*((2+16*r)/20+Q(1,4)+4*r)
    assert 32*r*k<1 and k/(1-32*r*k)<20
    assert Q(1,2)-21*r-60*r*r>Q(47,100)
    s=Q(1,16000000)
    assert 16*s==r*r
    margin=Q(47,100)**5/84-2*s-242*r*r
    assert margin>0
    print('strict score contradiction margin',float(margin))
    b=Q(9067,1000000)
    assert 100000*b*b>=Q('2.867')**2 and b<Q(1,75)
    r=Q(2,100000)
    assert 4*Q(1,10**10)==r*r
    power=(Q(1,75)-b)/(2*(Q('1.60')-b))-20*r-122*r*r-Q(1,1200)
    assert power>0
    print('certified margin above 1/1200',float(power))
    r=Q(1,1000)
    assert 4*Q(1,4000000)==r*r
    t=Q(49,100)
    assert 1-20*r==2*t
    gain=2*t*t*(2*t*t/(36+3*t)-b)/(Q('1.60')-b)-121*r*r
    assert gain>Q('.0010104')
    print('nonmixed squares lower bound',float(gain))


def flows(n,U,V,stats):
    # Arc endpoints are independently uniform in this model. The two
    # orientations must use the same total at every start.
    weights=[U,V]
    X=[sum(row) for row in U]
    assert X==[sum(row) for row in V]
    Y=[sum(T[i][j] for i in range(n) for T in weights) for j in range(n)]
    e=Q(sum(X),n*n)
    s=max(Q(1,4)-e,0)
    h=Q(sum(x*y for x,y in zip(X,Y)),n**3)
    r2=Q(3,2)*s+4*h
    S=[2*x>=y for x,y in zip(X,Y)]
    low=[2*max(2*x,y)<n for x,y in zip(X,Y)]
    m=[Q(min(2*x,y),2*n) for x,y in zip(X,Y)]
    M=[Q(max(2*x,y),2*n) for x,y in zip(X,Y)]
    assert e-Q(1,4)<=sum(m[i]+(M[i]-Q(1,4))*low[i] for i in range(n))/n
    assert sum(m)/n<=s/2+4*h
    cut=[int(S[i] and not S[j]) for i,j in product(range(n),repeat=2)]
    add=dist=0
    for T in weights:
        for a,b in zip(cut,(y for row in T for y in row)):
            add+=a*(1-b)
            dist+=abs(a-b)
    assert Q(add,2*n*n)<=r2 and Q(dist,2*n*n)<=2*r2
    assert (Q(sum(S),n)-Q(1,2))**2<=r2
    stats['paired flow models']+=1
    stats['nonempty low set']+=any(low)
    stats['different incoming profiles']+=U!=V
    stats['sharp linear upper bound']+=sum(m)/n==s/2+4*h


def test_cycles(stats):
    for colors in product((0,1),repeat=3):
        for signs in product((0,1),repeat=3):
            F=[i for i in range(3) if colors[i]>colors[i-1]]
            R=[i for i in range(3) if colors[i]<colors[i-1]]
            assert len(F)==len(R)<=1
            q=[signs[i]==signs[i-1] for i in range(3)]
            assert sum(q[i] for i in R)<=sum(1-q[i] for i in F)+int(all(q))
            stats['cell cut rotations']+=1


if __name__=='__main__':
    stats=Counter()
    margins(stats)
    test_cycles(stats)
    for bits in product((0,1),repeat=9):
        A=[list(bits[3*i:3*i+3]) for i in range(3)]
        flows(3,A,A,stats)
    rng=Random(620)
    for n in range(2,21):
        for _ in range(20):
            A=[[Q(rng.randrange(5),4) for _ in range(n)] for _ in range(n)]
            flows(n,A,[rng.sample(row,n) for row in A],stats)
        A=[[int(i<n//2<=j) for j in range(n)] for i in range(n)]
        flows(n,A,A,stats)
    print(dict(stats))

