"""Exact coefficient and finite directed-table checks for cycle-degrees.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


def P(c):
    return R(937,1250)+R(2,5)*(8*c*c/3-c)


def h(c):
    return max(0,1-2*c)*((R(25,81)-R(32,243)*c)**2-R(2500,12*81**2)*(1-2*c)**2)


def primitive(r,c):
    if r<=c:
        return R(0)
    return R(25,81)*(r*r-c*c)-R(32,243)*c*(r-c)


def tail_bound(r,c):
    return R(0) if r<=c else r*r*(r-c)/(3*r-c)


def identities(stats):
    assert (8*R(282,100))**2<509
    assert R(3,4)-P(R(3,8))==R(1,2500)
    assert R(3,10000)-R(22,1000)**2/8>0
    assert P(R(1))>1
    for j in range(1001):
        c=R(j,1000)
        if c<=R(1,2):
            u=c-R(3,8)
            a=R(735538,295245)-R(185408,295245)*u
            exp=R(124157,393660000)+R(86984,4100625)*u+a*u*u
            assert a>2
            # Simpson integration of a quadratic between c and 1-c.
            f=lambda x: R(50,81)*x-R(32,243)*c
            assert (1-2*c)*(f(c)*f(1-c)+2*f(R(1,2))**2)/3==h(c)
        else:
            v=c-R(1,2)
            exp=R(61,1500)+R(1063,1250)*v+(2-16*v/15)*v*v
        assert (3-c)*P(c)-2+2*h(c)==exp>0
        stats["coefficients"]+=1
    for j in range(81):
        c=R(j,80)
        for k in range(j+1,81):
            r=R(k,80)
            assert R(50,81)*r-R(32,243)*c<=2*r/3-2*c/9+2*c**3/(9*(3*r-c)**2)
            assert 0<primitive(r,c)<=tail_bound(r,c)
            stats["tangent"]+=1


def table(A,scale,stats):
    # T is the complete reference matrix in units absorbing 1/2.
    # c is the largest induced cycle ratio of A. Checking induced
    # sublists suffices for the two quantile inequalities.
    n=len(A)
    N=range(n)
    e=[0]*(1<<n)
    t=[0]*(1<<n)
    for i,j in product(N,repeat=2):
        mask=(1<<i)|(1<<j)
        e[mask]+=A[i][j]
        for k in N:
            t[mask|(1<<k)]+=A[i][j]*A[j][k]*A[k][i]
    for i in N:
        for j in range(1<<n):
            if (j>>i)&1:
                e[j]+=e[j^(1<<i)]
                t[j]+=t[j^(1<<i)]
    c=max((R(b,n*scale**2*a) for a,b in zip(e,t) if a),default=R(0))
    p=R(e[-1],n*n*scale)
    X=[scale*n-sum(r) for r in A]
    Y=[scale*n-sum(r) for r in zip(*A)]
    H=R(sum(x*y for x,y in zip(X,Y)),scale**2*n**3)
    assert c<=1 and 3*p-2+2*H<=R(t[-1],scale**3*n**3)<=c*p
    xr,yr=sorted(X),sorted(Y,reverse=True)
    Hmin=R(sum(x*y for x,y in zip(xr,yr)),scale**2*n**3)
    assert H>=Hmin>=h(c) and p<=P(c)
    for j in range(1,n+1):
        r=R(j,n)
        if r<=c:
            continue
        low=tail_bound(r,c)
        assert R(sum(xr[:j]),scale*n**2)>=low
        assert R(sum(yr[-j:]),scale*n**2)>=low
        stats["quantile_pair"]+=1
    stats["boards"]+=1
    stats["overlap"]+=int(c<R(1,2) and Hmin>0)


def degrees(n,rng,stats):
    m=[rng.randint(0,n) for _ in range(n)]
    d=R(sum(m),n*n)
    shift=sum(j*j*(P(3*n*d/(8*j))-R(937,1250)) for j in m if j)
    assert shift==R(2,5)*3*n*d/8*(n*d*sum(bool(j) for j in m)-sum(m))<=0
    stats["degree_lists"]+=1
    stats["zero_degree"]+=int(0 in m and d>0)


if __name__=="__main__":
    rng=Random(1157420)
    stats=Counter()
    identities(stats)
    for n in (1,2,3):
        for v in product(range(2),repeat=n*n):
            table([v[i*n:i*n+n] for i in range(n)],1,stats)
    for n in range(4,10):
        for rep in range(60):
            b=1 if rep%3==0 else 8
            table([[rng.randint(0,b) for _ in range(n)] for _ in range(n)],b,stats)
    for n in range(1,81):
        for rep in range(5):
            degrees(n,rng,stats)
    print(stats)
