"""Verify the role selection law, its compatibility, and the Walsh calculations."""
from fractions import Fraction as Q
from itertools import product
from random import Random

def assignment(a):
    assert 0<=a<=1
    k=min(Q(1,2),1/(3*(1-a*a/2)))
    inside=Q(2,3)-k*(1-a*a)
    q=(1+a)/2
    c=lambda t:k if a<=Q(1,3) else k*(t==1)/q
    assert 2*k<=1
    def prob(j,b):
        return Q(1,2) if j==0 else (1+a*b)/2
    def choice(i,bs):
        x,y,z=bs
        yf=c(z)*(1-a*y)
        zf=c(y)*(1-a*z)
        assert 0<=yf+zf<=1
        return (1-yf-zf,yf,zf)[i]
    for i in range(3):
        others=[j for j in range(3) if j!=i]
        for s,t in product((-1,1),repeat=2):
            v=0
            for b in (-1,1):
                bs=[b]*3
                bs[others[0]],bs[others[1]]=s,t
                v+=b*choice(i,bs)*prob(i,b)
            assert v==0
        for b in (-1,1):
            v=0
            for s,t in product((-1,1),repeat=2):
                bs=[b]*3
                bs[others[0]],bs[others[1]]=s,t
                v+=choice(i,bs)*prob(others[0],s)*prob(others[1],t)
            if i==0:assert (v+Q(1,3))/2==inside
            else:assert v==k*(1-a*b)
    avg=lambda l:(inside**l+q*(k*(1-a))**l+(1-q)*(k*(1+a))**l)/2
    assert avg(1)==Q(1,3)
    var=avg(2)-Q(1,9)
    t=(1-a*a)/4
    if a*a<=Q(2,3):
        assert inside==k and 9*var/(1+9*var)==a*a/2
    else:
        assert k==Q(1,2) and avg(2)==t/2+2*(Q(1,3)-t)**2
        assert t<=4*t/(3*(1+4*t))
    if a==Q(4,7):
        assert var==Q(8,369) and k==Q(49,123)
        assert k*(1-a)==Q(7,41) and k*(1+a)==Q(77,123)
        print("sharp law",k,var)

def walsh(n):
    rng=Random(n+1291)
    lines=[(x,y,x^y) for x in range(1,n) for y in range(x+1,n) if y<x^y]
    pos=[rng.choice(L) for L in lines]
    b=[0]+rng.choices((-1,1),k=n-1)
    deg=[pos.count(x) for x in range(n)]
    def ch(x,k):return (-1)**(bin(x&k).count('1'))
    hat=[sum(ch(x,k)*b[x] for x in range(n)) for k in range(n)]
    assert sum(t**3 for t in hat)==6*n*sum(b[x]*b[y]*b[z] for x,y,z in lines)
    assert sum(t*t for t in hat)==n*(n-1)
    for k in range(n):
        projected=sum(ch(x,k)*b[x]*deg[x] for x in range(n))
        test=0
        for z,L in zip(pos,lines):
            x,y=[i for i in L if i!=z]
            test+=ch(x,k)*ch(y,k)*b[z]
        assert projected==test
    div=sum(z*z for z in deg)
    num=sum(deg)
    assert sum((b[i]*(div-num*deg[i]))**2 for i in range(n))==div*((n-1)*div-num*num)

if __name__=="__main__":
    for j in range(101):assignment(Q(j,100))
    assignment(Q(4,7))
    for k in range(2,8):walsh(2**k)
    print("102 role laws, Walsh tests through order 128")
