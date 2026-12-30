"""Rational bounds and interleaved shift/restart tests for the two notes."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from random import Random

stats = Counter()
rng = Random(1157331)


def parameters():
    # Compute the Eulerian coefficients also for the stated sixth moment.
    coeff = [1]
    for n in range(1,7):
        a = [0]*(n+1)
        for i,c in enumerate(coeff):
            a[i] += i*c
            a[i+1] += (n-i)*c
        coeff = a
    x = Fraction(1,2)
    assert sum(c*x**i for i,c in enumerate(coeff))/(1-x)**7==9366
    assert 5*9366*((1<<50)+4)<1<<66
    q,d,h = 4,0,0
    for j in range(1,2001):
        p=6000*j
        h+=p
        assert h==3000*j*(j+1) and h+2<=6002*j*j
        w=1000*(h+2)**2
        a,b = 48*(2*p+1),146
        delta=(1<<50)*j**5
        den=1<<(70+j)
        assert 8*w<den and 48*(2*(h+2)+1)<=w
        assert p*(4*a+2*b+4*w)<=delta
        q+=delta
        assert q<=((1<<50)+4)*j**6
        t=d+2*q
        assert 2*q>=2*48*800 and 2*q>=6 and 8*t<=den
        assert d+t+2*q==2*t
        d=2*d+4*q
        assert d==2*t and d+q<=1<<(66+j)
        assert d+2*q<den
        stats["radii"]+=1
    for den in range(1,95):
        for num in range(1,den+1):
            delta=Fraction(num,den)
            for e in (1,2):
                m=1
                while (1<<m)*delta<=e:
                    m+=1
                assert (1<<(70+m))*delta<=(1<<71)*e
                stats["density checks"]+=1


def logstar(x):
    # For integers this tests membership in exact tower intervals.
    t,i=1,0
    while t<x:
        i+=1
        t=1<<t
    return i


def iteration():
    C=1000*6000**2
    for M in [*range(1,800),1000,2048,4096,16384,65536,65537,100000]:
        left,h = M,32
        q,J = 4,0
        while left:
            j=min(h,left)
            q=((4<<j)+1)*(q+C*j*j)
            left-=j
            J+=1
            if left:
                h=min(left,1<<min(left.bit_length(),h//4))
        assert J<=1+logstar(M)
        assert q<=4096*C*4**J*(1<<M)
        assert 8*q<=(1<<15)*C*4**(1+logstar(M))*(1<<M)
        stats["schedules"]+=1


S=tuple(permutations(range(3)))
one=S[0],0,0


def mul(x,y):
    return tuple(x[0][i] for i in y[0]),x[1]^y[1],x[2]+y[2]


def dist(x,y):
    return max(3*int(x[0]!=y[0]),abs(x[2]-y[2]),100*(x[1]!=y[1]))


def tests():
    # S3 times F2^5 times Z. For the last stages a diameter of at least
    # 100 permits a fresh separated list born entirely in the middle factor.
    # This tests the finite alternatives once the lists are supplied.
    for pattern in product((False,True),repeat=3):
        q0=1
        V=[one]
        d=0
        probe=[rng.randint(-90,90) for _ in range(7)]
        symbols=[(rng.choice(S),rng.randrange(32),rng.randint(-120,120)) for _ in range(9)]
        symbols.append((tuple(S[2].index(i) for i in range(3)),0,0))
        probe.append(0)
        # One target, and independent probes by row. Compare unnormalized
        # counts with the actual largest mean deficits at each transition.
        def hits(g,A,r):
            out=[]
            for l in probe:
                y=mul((S[2],0,l),g)
                out.append(sum(any(dist(mul(mul(y,v),z),one)<=r for v in A)
                               for z in symbols))
            return out
        def deficit(a,b,k=1):
            return sum(max(k*x-y,0) for x,y in zip(a,b))
        initial=hits(one,[one],q0)
        old=initial
        error=0
        for j,restart in enumerate((False,False)+pattern,1):
            q=(10,14,18,24,32)[j-1]
            t=d+2*q
            if restart:
                V=[one]+[(rng.choice(S),s,0) for s in range(1,2**j)]
                assert max(dist(x,one) for x in V)<=t
                assert min(dist(x,y) for x in V for y in V if x!=y)>2*q
                h=[hits(v,[one],q) for v in V]
                new=hits(one,V,q)
                assert [sum(a) for a in zip(*h)]==new
                zeta=max(deficit(initial,a) for a in h)
                assert deficit(initial,new,2**j)<=zeta*2**j
                stats["restarts"]+=1
                stats["positive restart charges"]+=int(zeta>0)
            else:
                g=(rng.choice(S[1:]),0,rng.choice([-1,1])*rng.randint(t+1,t+2*q))
                assert t<dist(g,one)<=t+2*q
                W=[mul(g,v) for v in V]
                assert min(dist(x,y) for x in V for y in W)>2*q
                shifted=hits(g,V,q)
                first=hits(one,V,q)
                new=hits(one,V+W,q)
                assert all(x+y==z for x,y,z in zip(first,shifted,new))
                assert all(x<=y for x,y in zip(old,first))
                zeta=deficit(old,shifted)
                assert deficit(old,new,2)<=zeta
                stats["noncommuting slots"]+=sum(mul(g,v)!=mul(v,g) for v in V)
                V=V+W
                stats["translations"]+=1
            d=2*d+4*q
            assert len(V)==2**j and one in V
            assert max(dist(x,y) for x in V for y in V)<=d
            coarse=hits(one,[one],d+q)
            assert all(x<=y for x,y in zip(new,coarse))
            error=max(error,zeta)
            assert deficit(initial,new,2**j)<=(2**(j+1)-1)*error
            old=new
            stats["joint stages"]+=1


if __name__=="__main__":
    parameters()
    iteration()
    tests()
    assert min(stats.values())>0
    print(dict(stats))
