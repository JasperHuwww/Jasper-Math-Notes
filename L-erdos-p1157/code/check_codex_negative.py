"""Independent finite checks of the negative-example identities over F_49."""
from random import Random
from itertools import product

p = 7
A = (0,1,3)
# E = F_7[i], i^2=-1, represented by pairs
E = list(product(range(p),repeat=2))
def add(a,b):
    return tuple((x+y)%p for x,y in zip(a,b))
def neg(a):
    return tuple(-x%p for x in a)
def sub(a,b):
    return add(a,neg(b))
def mul(a,b):
    x,y=a
    z,w=b
    return ((x*z-y*w)%p,(x*w+y*z)%p)
def inv(a):
    x,y=a
    d=pow((x*x+y*y)%p,-1,p)
    return (x*d%p,-y*d%p)
def lam(u):
    return mul(u,u) if u!=(0,0) else (1,0)
def J(u,x,inverse=False):
    v=lam(u)
    if inverse:
        v=inv(v)
    y=(-x[1]%p,x[0])+neg(mul(v,x[4:]))+mul(v,x[2:4])
    return neg(y) if inverse else y
def dot(x,y):
    return (x[0]*y[0]+x[1]*y[1]+2*mul(x[2:4],y[2:4])[0]+2*mul(x[4:],y[4:])[0])%p
def edge(a,s,t):
    b=add(s,J(s[:2],a,True))
    return (b,(t-dot(a,b))%p)
def incidence(c,s,t):
    b,i=c
    return (i-t-dot(J(s[:2],s),b))%p==0
def row(c,s):
    return J(s[:2],sub(c[0],s))
def coltest(a,c):
    return (c[1]+dot(a,c[0]))%p
def symlabel(a,b):
    return sub(b[:2],J((1,0),a,True)[:2])
def check(n=3000):
    rng=Random(1157106)
    randV=lambda: tuple(rng.randrange(p) for _ in range(6))
    for _ in range(n):
        a,b,s,t0=randV(),randV(),randV(),randV()
        t,r=rng.choice(A),rng.choice(A)
        u,v=s[:2],t0[:2]
        assert J(u,J(u,a),True)==a and dot(a,J(u,a))==0
        c=edge(a,s,t)
        d=edge(b,s,t)
        assert row(c,s)==a and coltest(a,c)==t and incidence(c,s,t)
        assert symlabel(a,c[0])==u
        z=(dot(sub(a,b),s)+dot(a,J(u,b,True)))%p
        assert coltest(a,d)==(t+z)%p and coltest(b,c)==(t-z)%p
        assert z==dot(J(u,c[0]),d[0])%p
        d=edge(a,t0,r)
        assert incidence(d,s,t)==((r-t-dot(J(u,c[0]),d[0]))%p==0)
        assert incidence(c,t0,r)==((t-r+dot(J(v,c[0]),d[0]))%p==0)
        v1=sub(J(u,J(v,t0),True),s)
        assert incidence(c,t0,r)==((t-r-dot(J(v,t0),s)+dot(v1,a))%p==0)
        v2=sub(J(v,J(u,s),True),t0)
        z=neg(mul(lam(u),inv(lam(v))))
        assert v2[2:]==mul(z,v1[2:4])+mul(z,v1[4:])
    print("Matching, inverse and six directed cross checks:",n)
    assert sum((t+z)%p in A and (t-z)%p in A for t in A for z in range(p))==len(A)
    for z in E[1:]:
        for shift in E[1:]:
            # Exact collision check for pairs before the one exceptional correction.
            vals=[(mul(z,mul(x,x))[0],mul(z,mul(add(x,shift),add(x,shift)))[0]) for x in E]
            # Projection of the difference is a nonzero linear functional.
            assert all(sum((b-a)%p==t for a,b in vals)==len(E)//p for t in range(p))
    print("Nonzero label shifts and coefficients:",(len(E)-1)**2)
if __name__=="__main__":
    check()
