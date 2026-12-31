"""Exact coefficient checks for the fixed-rank interpolation and recurrence."""
from fractions import Fraction as Q
from math import prod
from random import Random


def compare(p,n):
    r=Q(1,p)
    a=[r**(2*d) for d in range(n+9)]
    count=0
    for s in [Q(0)]+[sign*r**j for j in range(n+8) for sign in (-1,1)]:
        def lag(d):
            return prod((s*s-a[j])/(a[d]-a[j])
                        for j in range(n+1) if j!=d)
        weights=list(map(lag,range(n+1)))
        assert sum(weights)==1
        for d,w in enumerate(weights):
            ell=n-d
            expected=int(s*s==a[d])
            assert abs(w-expected)<=2*r**(ell*(ell+1))
            assert abs(s*r**(-d)*(w-expected))<=2*r**((ell+1)**2)
        k=weights[0]
        if n>0:
            kp=prod((s*s-a[j])/(1-a[j]) for j in range(1,n+1))
            q=(s**3-s)/(1-r*r)*prod((s*s-a[j])/(r*r-a[j]) for j in range(2,n+1))
            assert k==kp and q==-s*weights[1]
            assert abs(k-int(abs(s)==1))<=2*r**(n*(n+1))
            assert abs(q+s*int(abs(s)==r))<=2*r**(n*n+1)
        for i in range(2,n+2):
            h=-s*sum(weights[1:i])
            if n==i-1:
                assert h==s*k-s
            target=-s*int(s*s in a[1:i])
            b=n+1-i
            assert abs(h-target)<=3*r**(n+1+b*(b+1))
            assert (n+1+b*(b+1))-(2*n+1)==1-i+b*b
            count+=1
    return count


def flux(p,n):
    rng=Random(1703+p+n)
    r=Q(1,p)
    c=[r**i for i in range(n+2)]
    diag=[rng.randrange(-100,101) for _ in c]
    side=[rng.randrange(-100,101) for _ in c]
    b=[x*y for x,y in zip(c,side)]
    for i in range(1,n+1):
        e=side[i-1]+diag[i]+side[i]
        f=side[i-1]*c[i-1]+diag[i]*c[i]+side[i]*c[i+1]
        assert f-c[i]*e==(1-r)*(b[i-1]-b[i])
    return n


if __name__=="__main__":
    primes=[3,5,7,11,101]
    print("truncated-layer tests",sum(compare(p,n) for p in primes for n in range(11)))
    print("adjacent identities",sum(flux(p,40) for p in primes))
