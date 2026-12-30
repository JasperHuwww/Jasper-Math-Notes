"""Exact parameter checks and finite tests of cross-probes.md. Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random

params = [
    (100000,141850,327004,248000,479627,739842,35821,46098,949625,73636,141817),
    (1000,140100,324987,246000,485576,742266,35763,46053,1041534,72692,140058),
    (200,132940,316436,239000,509906,754990,35463,45853,1567131,68839,132913),
    (100,123930,306344,227000,533543,766905,35443,45678,1632394,64014,123892),
    (50,105400,297905,181000,545931,773520,37692,43344,1456999,54167,105332),
]
stats = Counter()


def verify(root,*data,tilt=F('2.867')):
    e,k,q,z,y,g1,g2,r,u,goal = (F(i,10**6) for i in data)
    assert 0<q<k<1 and k**2<e<1 and 0<z<1 and 0<y<1 and r>0
    d = (e-k*k)/(1-k*k)
    assert 0<d<q and e-k*k+k*k*q<=q*q and (e/k)**2<=q
    g = (g1+g2)/2
    sigma = 32/(4+y)**2-1
    J = 8*y*y/(4+y)**2
    alpha = (sigma-g)*(1-z)**2/2
    assert 0<alpha<=F('.10') and 0<g1<=g2<=2*min(F('.04'),alpha)
    assert sigma-2*alpha>g and 2*g<=z*(sigma-2*alpha)
    assert (sigma-2*alpha-g)/(2-z)==z*(sigma-g)
    B,C = F('.2072'),F('.2432')
    b = F('.60')-alpha
    W = b+F('.20')
    a = F('.6525')*(1-W)
    l = 2*a*C
    assert 0<=b/6-l<=F('.26')*(W-b) and 2*a*C*C/B<b
    km = a*C*C/b**2
    kp = max(25*(W/6-l)**2/(4*a), (1+r)*km*b*b/(F('.36')-2*alpha))
    L = (1+1/r)*km/4
    E = B-kp/2
    c = F('.08')
    assert E>=2*L*b
    def budget(x):
        return c*(E-L*c*x)
    lo = F(isqrt(int(e*10**24)),10**12)
    hi = lo+F(1,10**12)
    assert lo**2<=e<hi**2
    for gj,lam0,lam1,strong in ((g,k,k,False),(g1,lo,hi,False),(g2,q,q,True)):
        t = min(gj,F('.04'),alpha)
        assert gj*lam1<=budget(e/lam0) and c*e/lam0<b
        if strong:
            assert 2*(gj-t)+(2*t-gj)*d<=budget(d)
        else:
            assert 0<u<lam0
            assert 2*(gj-t)+(2*t-gj)*u<=budget(u)
            assert (gj-t)*e/u+t*u<=budget(u)
            assert (gj-t)*e/lam0+t*lam1<=budget(lam1)
        for i in range(501):
            x = b*i/(500*c)
            if strong:
                m = min(x,e,max(e-k*k+k*k*x,(e/k)**2*x))
                cost = 2*(gj-t)*m+(2*t-gj)*min(x*x,m)
            else:
                h = min(x*x,lam1*x,e)
                cost = min(2*(gj-t)*x+(2*t-gj)*h,(gj-t)*e+t*h)
            assert cost<=x*budget(x)
            stats["prices"] += 1
    b0 = tilt/root
    den = 1+z*(sigma-g)+J-b0
    assert den>0
    bound = min(e,(F(1,3)-B*b+a*(C*C-F('.0485'))-alpha/2-b0)/den)
    print(root,"bound",float(bound),"margin",float(bound-goal))
    assert bound>goal+F(1,10**7)
    stats['certificates'] += 1
    return e,k,q


def model(e,k,q,rng):
    # All triples independent, the four coordinates may be dependent.
    for n in (5,8,11,13):
        tuples = [(a,r,t,(r+t-a)%n) for a,r,t in product(range(n),repeat=3)]
        for idx in range(16):
            vals = list(range(n))
            rng.shuffle(vals)
            w = [F(i<k*n) for i in vals]
            if idx%3==2:
                w = [F(rng.randrange(8),7) for _ in vals]
            x = sum(w)/n
            priority = [w[a]*w[r] for a,r,t,c in tuples]
            s = e*n**3
            mask = [0]*n**3
            order = list(range(n**3))
            rng.shuffle(order)
            if idx%4:
                order.sort(key=lambda i:-priority[i])
            for i in order:
                mask[i] = min(1,s)
                s -= mask[i]
                if not s:
                    break
            mass = sum(a*b for a,b in zip(priority,mask))/n**3
            assert sum(priority)==x*x*n**3 and mass<=min(e,x*x)
            for _ in range(6):
                h = [F(rng.randrange(6),5) for _ in vals]
                y = sum(h)/n
                pairs = [h[t]*h[c] for a,r,t,c in tuples]
                marg = [(h[t]+h[c])/2 for a,r,t,c in tuples]
                assert sum(pairs)==n**3*y*y
                assert sum(a*b for a,b in zip(priority,marg))==n**3*x*x*y
                avg = sum(a*b for a,b in zip(mask,marg))/n**3
                assert avg+mass<=e+x*x*y
                stats['common-mask tests'] += 1
                if mass>k*x:
                    assert k<x<e/k and avg<=max(e-k*k+k*k*y,(e/k)**2*y)
                    assert y<q or avg<=q*y
                    stats['concentrated tests'] += 1


if __name__ == '__main__':
    rng = Random(1157675)
    for par in params:
        model(*verify(*par),rng)
    print(stats)
