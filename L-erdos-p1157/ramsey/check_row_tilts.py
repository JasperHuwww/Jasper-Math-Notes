"""Finite certificates and accounting tests for row-tilts.md."""
from fractions import Fraction as R
from math import ceil, log, sqrt
from random import Random

XI=R(7,25)


def f(j,x):
    return x*(j-x)/(j+x)


def slope(j,x):
    return 2*j*j/(j+x)**2-1


def exp_lower(x):
    # Positive Taylor terms. No transcendental estimate enters the certificate.
    assert x>0
    v=R(1)
    for i in range(40,0,-1):
        v=1+x*v/i
    return v


def majorant_upper(p):
    assert 0<p<1
    if p>R(1,2):
        return R(833,1000)-(p-R(1,2))/R(833,1000)
    # Floating point only proposes a candidate. Check it with rationals.
    u=R(1+ceil(10000*sqrt(log(1/float(p)))),10000)
    assert exp_lower(u*u)*p>1
    return u


def phi_upper(v):
    return max((1-s*XI)*majorant_upper((1-s*v)/2) for s in (-1,1))


def certificate():
    n=1000
    x,y=R(605,n),R(606,n)
    assert f(2,x)<f(4,1-x) and f(2,y)>f(4,1-y)
    assert slope(2,R(1))+slope(4,R(1))>0
    # Lower bound for log 2 by the positive series for 2 atanh(1/3).
    assert 2*(R(1,3)+R(1,81))>R(83,100)**2
    assert exp_lower(R(833,1000)**2)>2
    for p in (R(1,2),R(16,25)):
        lo=R(83,100)-(p-R(1,2))/R(83,100)
        assert lo>0 and lo*lo>(R(3,2)-p)**2/2
    assert exp_lower(R(301,100)**2-1)>3*n
    total=2*(1+XI)*R(301,100)/n
    cells=0
    for j,end,sign in ((2,606,1),(4,395,-1)):
        assert 1-(R(j,j+1))**2>=R(1,3)
        values=[phi_upper(sign*slope(j,R(i,n))) for i in range(1,end+1)]
        total+=sum(max(a,b) for a,b in zip(values,values[1:]))/n
        cells+=len(values)-1
    rounded=R(ceil(total*10**6),10**6)
    assert total<=rounded<R(141,100)
    beta=((R(1,3)-R(304,1000))/R(282,100))**2
    assert beta==R(484,4473225)>R(1,9300)
    return cells,rounded,beta


def psi(p):
    return (1-p)*sqrt(log((1-p)/p)/(1-2*p)) if p!=.5 else 1/sqrt(2)


def majorant(p):
    c=sqrt(log(2))
    return sqrt(-log(p)) if p<=.5 else c-(p-.5)/c


def phi(v):
    return max((1-s*.28)*majorant((1-s*v)/2) for s in (-1,1))


def shape():
    vals=[]
    for i in range(1,10000):
        v=(i-5000)/5000
        s=1 if i>=6400 else -1
        p=(1-s*v)/2
        assert (1-s*.28)*psi(p)<=phi(v)+1e-10
        vals.append(phi(v))
    assert min(a+c-2*b for a,b,c in zip(vals,vals[1:],vals[2:]))>=-1e-11
    return len(vals)


def kl(p,q):
    return sum(a*log(a/b) for a,b in zip(p,q) if a)


def law(rng):
    a=[rng.randrange(1,25) for _ in range(3)]
    return [x/sum(a) for x in a]


def mix(p,l,r):
    return [p*a+(1-p)*b for a,b in zip(l,r)]


def mean(u):
    return 2*(u[2]-u[1])


def channels(rng):
    count=ties=0
    for rep in range(35):
        for i in range(1,100):
            p=i/100
            t=1-p if i!=50 else .51
            ties+=i==50
            r=rng.random()*.1
            heavy,minus,plus=[law(rng) for _ in range(3)]
            before=mix(r,heavy,mix(p,minus,plus))
            after=mix(r,heavy,mix(t,minus,plus))
            cost=(1-r)*kl([t,1-t],[p,1-p])
            assert kl(after,before)<=cost+1e-12
            change=(1-r)*(t-p)*(mean(minus)-mean(plus))
            assert abs(mean(after)-mean(before)-change)<1e-12
            active=1-after[0]
            x1=mean(after)/(2*active)
            x0=mean(before)/(2*(1-before[0]))
            assert kl(after,before)+1e-12>=active*(x1-x0)**2/2
            if i!=50:
                assert abs((1-p)*sqrt(cost/(1-r))/abs(t-p)-psi(p))<1e-10
            count+=1
    return count,ties


def row_tests(rng):
    # The toy channels test the density identity only, with no Latin assumption.
    count=0
    for rep in range(100):
        n=8
        data=[(rng.randrange(n),rng.randrange(n),rng.randrange(n)) for _ in range(450)]
        bins=[rng.randrange(4) for _ in range(n)]
        for label in set(bins):
            subset=[(a,b*n+c) for a,b,c in data if bins[a]==label and rng.randrange(5)]
            if not subset:
                continue
            from collections import Counter
            atoms=Counter(subset)
            a_marg=Counter(a for a,k in subset)
            k_marg=Counter(k for a,k in subset)
            m=len(subset)
            info=sum(r/m*log(r*m/(a_marg[a]*k_marg[k])) for (a,k),r in atoms.items())
            uniform=sum(r/m*log(r*n**3/m) for r in atoms.values())
            assert info<=uniform+1e-12
            d1=sum(r/m*log(r*n/m) for r in a_marg.values())
            d2=sum(r/m*log(r*n*n/m) for r in k_marg.values())
            assert abs(uniform-info-d1-d2)<1e-11
            count+=1
    return count


if __name__=="__main__":
    cells,bound,beta=certificate()
    print("Non-tail cells / rational bound / numeric / beta",cells,bound,float(bound),beta)
    print("Shifted majorant and convexity grid",shape())
    print("Ternary response channels / ties",channels(Random(1157411)))
    print("Bin information identities",row_tests(Random(1157412)))

