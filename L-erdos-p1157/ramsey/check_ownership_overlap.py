"""Exact margins and finite comparisons for ownership-overlap.md."""
from fractions import Fraction as F
from random import Random
from itertools import product,combinations

def scalar():
    g=F(5,48)
    d=F(91,2000)
    assert (784*d/3-8)**2>15 and 784*d/3>8
    for k,r,b,ans in ((2,F(3,2),F(1,2),F(65,128)),
                      (3,F(1),F(1,4),F(27,64)),
                      (4,F(1),0,F(31,96))):
        a=F(k+1,2*k)-g*r*r
        assert a>0 and 1-2*g*r>a
        assert 1-2*g*r*F(3,4)-a*(1-b)==ans
        if k==2:assert a==F(33,64) and 2*g*r==F(5,16)
        if k==3:assert a==F(9,16)
        if k>=3:assert ans+a/8+2*g*r/64<F(1,2)
    a=3*F(65,128)-d*F(5,16)
    b=d*F(33,64)
    c=d*F(65,128)
    assert a>0 and c+b*b/(4*a)<F(3,128)
    print("quadratic upper",c+b*b/(4*a))

def matrix(v,c):
    return ((v&3) if c&1 else 0)^((v>>2) if c&2 else 0)

def verify(a,f,m):
    n=len(a)
    A=range(n)
    t=[[0]*4 for _ in A]
    d=[[0]*4 for _ in A]
    for x,y in product(A,repeat=2):
        i=a[x]
        if i!=a[y]:continue
        u=x^y
        t[u][i]+=1
        if not (x and y and u) or f[x]^f[y]^f[u]^matrix(m[x]^m[y]^m[u],i):
            d[u][i]+=1
    alpha=[a.count(i) for i in range(4)]
    base=sum(alpha[i]**2*alpha[j]**2 for i,j in combinations(range(4),2))
    Fsum=tot=0
    for i,j in combinations(range(4),2):
        z=sum(v[i]*v[j] for v in t)
        ok=sum((v[i]-w[i])*(v[j]-w[j]) for v,w in zip(t,d))
        assert 2*ok<=z
        trans=sum(sum(a[x]==i and a[x^u]==j for x in A)**2 for u in A)
        assert z==trans
        tot+=z
        Fsum+=z-ok
    var=sum((n*sum(v)-sum(x*x for x in alpha))**2 for v in t)
    assert 2*Fsum>=tot and 24*n*(tot*n-base)>=5*var
    return (3*sum(v*v for v in alpha)+2*sum(map(sum,d)))/n**2

def tests():
    scalar()
    count=0
    best=10
    for a in product(range(4),repeat=4):
        for v in range(4):
            best=min(best,verify(a,[0,0,0,v],[9]*4))
            count+=1
    rng=Random(1277)
    for k in (3,4,5,6):
        for _ in range(50):
            vals=(9,rng.choice([9,7,14,6,13,11]))
            m=rng.choices(vals,k=2**k)
            a=rng.choices(range(4),k=len(m))
            f=rng.choices(range(4),k=len(m))
            best=min(best,verify(a,f,m))
            count+=1
    print("finite checks",count,"smallest full price",best)

if __name__=="__main__":
    tests()
