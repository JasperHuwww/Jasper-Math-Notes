"""Independent finite tests for successive-shifts.md."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from random import Random

rnd = Random(1157328)
stats = Counter()


def constants():
    a,b = 48*3201,146
    q,d = 4,0
    for j in range(2000):
        m=j+1
        limit = (1<<54)*3**m
        p=1600*j+2
        w=1000*p*p
        assert 8*w<limit and 2*48*(3200*m+5)<limit
        assert 1+p*(4*48*(2*p+1)+2*b)<=w
        delta=(1<<45)*m*m
        assert 1600*(4*a+2*b+4*w)<=delta
        q+=delta
        assert q<=((1<<45)+4)*m**3
        s=d+2*q
        assert 2*a<=s and 32*s<=limit
        assert d+2*s==3*d+4*q
        d+=2*s
        assert 16*(d+q)<=limit
        stats["stages"]+=1
    assert 165*((1<<45)+4)<8*(1<<50)
    x=Fraction(1,3)
    assert x*(1+4*x+x*x)/(1-x)**4==Fraction(33,8)


def mul(a,b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in range(len(a)))


def dist(a,b):
    return sum(i!=j for i,j in zip(a,b))


def conjugation():
    G=list(permutations(range(3)))
    for base,t,tp,v in product(G,repeat=4):
        a,b=mul(inv(base),t),mul(inv(base),tp)
        d=mul(inv(t),tp)
        e=dist(mul(mul(a,v),inv(a)),mul(mul(b,v),inv(b)))
        assert e==dist(mul(v,d),mul(d,v))
        stats["conjugation identities"]+=1
        stats["noncommuting"]+=int(e>0)


def empirical():
    G=list(permutations(range(4)))
    for trial in range(150):
        V=rnd.sample(G,rnd.randint(2,5))
        Y=rnd.sample(G,rnd.randint(1,3))
        t,tp=rnd.sample(G,2)
        d=mul(inv(t),tp)
        z=rnd.choices(G,k=8)
        zp=[mul(inv(d),s) if rnd.random()>.06 else rnd.choice(G) for s in z]
        if trial%5==0:
            V=[G[0],d]
            zp=[mul(inv(d),s) for s in z]
        B=max(dist(s,mul(d,u)) for s,u in zip(z,zp))
        C=max(dist(mul(v,d),mul(d,v)) for v in V)
        Z=rnd.sample(G,12)
        q=rnd.choice([0,0,2])
        for r in G:
            rd=mul(r,d)
            def hits(p,s,radius):
                return any(dist(mul(mul(p,v),s),w)<=radius for v in V for w in Y)
            f0=f1=0
            for s,u in zip(z,zp):
                left=hits(r,s,q)
                right=hits(rd,u,q+B+C)
                assert left<=right
                f0+=int(left)
                f1+=int(right)
                if left and not hits(rd,u,q+B):
                    stats["needed commutator allowance"]+=1
                stats["slot tests"]+=1
            g0=sum(hits(r,s,q) for s in Z)
            g1=sum(hits(rd,s,q+B+C) for s in Z)
            assert 8*max(0,g0-g1)<=abs(8*g0-12*f0)+abs(8*g1-12*f1)
            stats["positive errors retained"]+=int(g0>g1)
            stats["empirical tests"]+=1


def overlapping_sets():
    # S3 times the integers with an additive bi-invariant distance.
    G=list(permutations(range(3)))
    def d(x,y):
        return dist(x[0],y[0])+abs(x[1]-y[1])
    def op(x,y):
        return mul(x[0],y[0]),x[1]+y[1]
    one=G[0],0
    for _ in range(150):
        V=[one]+[(rnd.choice(G),rnd.randrange(-5,6)) for _ in range(4)]
        dia=max(d(x,y) for x,y in product(V,repeat=2))
        q0=rnd.randrange(0,3)
        q=q0+4
        s=dia+2*q
        g=(rnd.choice(G),s+rnd.randrange(1,s-3))
        assert s<d(g,one)<=2*s
        W=[op(g,v) for v in V]
        assert min(d(x,y) for x,y in product(V,W))>2*q
        U=V+W
        D=max(d(x,y) for x,y in product(U,repeat=2))
        assert D<=3*dia+4*q
        sep=D+2*q+1
        Y=[(rnd.choice(G),j*sep) for j in range(-1,2)]
        for _ in range(60):
            l=(rnd.choice(G),rnd.randrange(-sep,sep))
            z=(rnd.choice(G),rnd.randrange(-sep,sep))
            def count(A,t):
                return sum(any(d(op(op(l,v),z),y)<=t for y in Y) for v in A)
            left,right=count(V,q),count(W,q)
            assert (left>0)+(right>0)==int(count(U,q)>0)
            assert (left>0)+(right>0)<=int(count([one],D+q)>0)
            stats["union tests"]+=1
            stats["internal overlaps"]+=int(max(left,right)>1)


if __name__=="__main__":
    constants()
    conjugation()
    empirical()
    overlapping_sets()
    assert min(stats.values())>0 and stats["needed commutator allowance"]>0
    print(dict(stats))
