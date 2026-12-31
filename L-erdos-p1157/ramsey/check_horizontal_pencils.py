"""Integer bounds on the pole deficits and the two lists of ordinary secants."""
from math import isqrt
from fractions import Fraction as Q
import check_horizontal_residual as residual


def primes(lo, hi):
    return [p for p in range(lo, hi + 1)
            if all(p % k for k in range(2, isqrt(p) + 1))]


def common_secants(p):
    sq = {a*a % p for a in range(1, p)}
    def mask(a, b):
        return sum(1 << x for x in range(p) if ((x-a)**2 - b) % p in sq)
    first = [mask(0, 1), mask(0, min(set(range(1, p))-sq))]
    masks = [mask(a,b) for a in range(p) for b in range(1, p)]
    return min(bin(f & m).count("1") for f in first for m in masks)


def trial(p):
    return Q(1,2*p)-Q(1,12*p**3)


def threshold(p):
    for d in range(p, 3*p + 1):
        err = residual.bound(p, trial(p), p*p-d)
        if err is not None and err < 0:
            return d
    raise ValueError(p)


def local(p,b,D,h,u):
    # Lower bound for W*(h-bin(D,2))+u*(g-h), where u is an integer.
    m = p+1-D
    pairs = m*(m-1)//2
    n = p*p+1-b
    L = p*p-p*m+pairs-h
    g0 = max(0, 2*h-b-D*D+2*D)
    v = h-D*(D-1)//2
    if v < 0:
        return v*min(p*p,pairs-h+(n-m)//2)+u*(g0-h)
    B = max(0,pairs-3*h)
    K = n-m-L
    def val(g):
        return (B+max(0,K-2*g))*v+u*(g-h)
    return min(val(g0), val(max(g0,K//2)), val(max(g0,(K+1)//2)))


def minima(p,b,t,u):
    minimum = []
    conics = []
    for D in range(p+2):
        m = p+1-D
        r = [local(p,b,D,h,u) for h in range(max(1,(p+2)//3-D),m*(m-1)//2+1)]
        if D > t:
            r.append(local(p,b,D,0,u))
        else:
            conics.append(local(p,b,D,0,u))
        assert r
        minimum.append(min(r))
    return minimum, conics


def certificate(p):
    # Disprove the exact cardinality n. Any larger example has an n-subset.
    b = threshold(p)-1
    n = p*p+1-b
    N = p**3+p+b
    S1 = (p+1)**2*b
    S2 = (p+1)*b*(2*p+b)
    assert p+2-4 > 25
    hits = common_secants(p)
    assert hits >= 3
    t, u = 4, p*p//10
    low, good = minima(p,b,t,u)
    A = min((low[D]+p*p*(D*(D-1)//2))//(5-D) for D in range(5))
    C = min([A]+[(low[D]+p*p*(D*(D-1)//2)-A*(5-D))//D for D in range(1,p+2)])
    assert A > 0 and 0 <= C <= A
    for D,v in enumerate(low):
        assert v+p*p*(D*(D-1)//2) >= A*(5-D)+C*D
    for D,v in enumerate(good):
        assert v+p*p*(D*(D-1)//2) >= A*(5-D)+C*D-5*A
    assert (S2-S1)%2 == 0
    margin = (A*(5*N-S1)+C*S1-p*p*((S2-S1)//2))*(p-3)-5*A*n*(p+1)
    assert margin > 0, (p,b,A,margin)
    assert residual.bound(p,trial(p),n-2) < 0
    print(p,b+1,hits,u,A,C,margin)


def large_prime_costs():
    a = Q("2.7")
    assert Q("1.01")*a*(Q(".58")+Q(".54")*a) < Q("5.57")
    assert Q("1.01")**2*a/6 < Q(".46")
    assert 1-Q(".46")-Q("5.57")/11 > Q(".03")
    assert Q(".03")*96 > Q("1.0001")*Q("1.01")
    assert Q(".43")*Q(".28")-3*Q(".28")**2/100 > Q(".11")
    assert Q(".43")*10-3*10**2/100 > Q(".11")
    r = Q(".01")
    assert (Q(1,1)/(1-r)/(1-r*r)-1)/r+r/12 < Q("1.03")
    assert Q(".51")*Q("1.184") < Q(".604")
    assert Q(".265")+(a-Q("1.03"))*r/2 < Q(".275")
    cost = sum(map(Q,(".604",".275",".256",".001",".013")))
    cost += Q(".72")**2/Q("3.6")+Q(".19")**2/Q("1.8")
    assert cost < Q("1.314") < a/2
    print("large prime scalar cost",cost)


if __name__=="__main__":
    large_prime_costs()
    print("p  chart_deficiency  joint_secants  u  A  C  margin")
    for p in primes(29,99):
        certificate(p)
