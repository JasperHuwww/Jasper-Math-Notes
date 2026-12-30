"""Finite checks for the two-digit slicing notes, independent of the proofs.

This tests arithmetic and analytic normalizations. In particular it does
not infer that any integer set is close to an extremizer.
"""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from math import erfc, exp, fsum, log, pi, sqrt
from random import Random

C = log(3*sqrt(3)/4)
A = C/2
K = (1+log(pi))/2-log(4)
M = 8/11
GAMMA = 11/7


def tail(u):
    b = A/u
    lo, hi = 1., 2*sqrt(log(u))
    for _ in range(90):
        d = (lo+hi)/2
        if 2*d*exp(-d*d)/sqrt(pi)>b:
            lo = d
        else:
            hi = d
    assert abs(2*d*exp(-d*d)/sqrt(pi)/b-1)<2e-13
    return d, log(d)+erfc(d)/b


def gaussian_energy(d, beta, radius):
    # The midpoint cells fill [-d,d] exactly. Remove s^beta analytically.
    s = (radius+.5)/d
    data = [exp(-(x/s)**2) for x in range(-radius,radius+1)]
    total = fsum(data)
    alpha = (3-beta)/4
    f = [(v/total)**alpha for v in data]
    conv = [0.]*(2*len(data)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(f):
            conv[i+j] += x*y
    result = log(fsum(v*v for v in conv))-beta*log(s)
    full = (1.5-2*alpha)*log(pi)-log(2)-1.5*log(alpha)
    return (full-result)/erfc(d)


def grid():
    ratios = []
    for u in (100,1000,10000,100000,1000000):
        d,p = tail(u)
        beta = C/(2*u+K-p)
        ratios.append(gaussian_energy(d,beta,400))
        # The net loss should approach one full tail, after normalizing.
        assert abs(ratios[-1]-1)<2/sqrt(u)+.001
    assert abs(ratios[-1]-1)<.001
    return ratios


def asymptotics():
    n = 0
    for u in (1e3,1e6,1e12,1e25,1e50,1e100,1e200):
        t = log(u)
        v = log(t)
        J = log(4/(C*sqrt(pi)))
        d,p = tail(u)
        approx = v/2+(v/4+(1+J)/2)/t
        assert abs(p-approx) < 3*(1+v)**2/t**2
        b = A/u
        for z in (.9*d,.99*d,1.01*d,1.1*d):
            assert log(z)+erfc(z)/b > p
        derivative = (tail(u*1.00001)[1]-tail(u*.99999)[1])/.00002
        assert abs(derivative-u*erfc(d)/A)<1.e-9
        n+=1
    return n


def arcs():
    count = 0
    for p in (3,5,7,11,13,17,19,23,29,31,37,43):
        q = p*p
        # The arc may have negative radius at a tiny prime and is then empty.
        for b in range(p):
            first = Counter(x%p for x in range(q)
                            if 4*abs((x-b+q//2)%q-q//2)<=q-4*p)
            assert max(first.values(),default=0) <= (p-1)//2
            count += 1
    return count


def double_count():
    rng = Random(231109)
    count = 0
    for _ in range(500):
        n = rng.randrange(3,60)
        rows = [set(rng.sample(range(50),rng.randrange(6))) for _ in range(n)]
        w = [rng.randrange(100) for _ in range(n)]
        if sum(w)==0:
            w[0] = 1
        z = sum(w)
        threshold = F(rng.randrange(1,10),10)
        miss = [sum(t for t,row in zip(w,rows) if p in row) for p in range(50)]
        nb = sum(x >= threshold*z for x in miss)
        assert nb*threshold <= max(map(len,rows))
        count += 1
    return count


def adaptive():
    def w(t): return -A*log(t)
    def b(t,r): return GAMMA*w(t)-(GAMMA-1)*w(t+r/GAMMA)
    def primitive(t): return t*(A+w(t))
    def U(t,r): return M*GAMMA*(primitive(t+r/GAMMA)-primitive(t))
    n = 0
    for path in ((1,),(2,),(2,1,1),(1,2,2,1,2)):
        prev = 1
        for slices in (1000,2000,4000,8000):
            t,r,h = .05,1,1/slices
            error = 0.
            i = 0
            while r>h/2:
                d = path[i%len(path)]
                cost = 2*(d-1)*(b(t,r)-w(t))
                assert b(t+h,r-d*h)<b(t,r)+1.e-12
                error += abs(h*(cost-d*M*b(t,r))+U(t,r)-U(t+h,r-d*h))
                t,r,i = t+h,r-d*h,i+1
            assert error < .6*prev
            prev = error
            n += 1
    return n


def expansion():
    with localcontext() as ctx:
        ctx.prec = 70
        c = (3*D(3).sqrt()/4).ln()
        k = (1+D('3.1415926535897932384626433832795028841971693993751').ln())/2-D(4).ln()
        for gamma in (D(11)/7,D(2)):
            gain = 2*c/121*(2*(1+gamma.ln())-k-c/11)
            print("coefficient for",str(gamma)[:8],str(gain)[:23])
            for j in (3,4,6,8,10,12):
                ell = D(10)**j
                P = D(str(tail(float(ell))[1]))
                beta = c/(2*ell+k-P)
                m = D(8)/11
                exact = (8-m*c/2*(1+gamma.ln())/ell**2)/(11+beta)
                approx = m-4*c/(121*ell)-(2*c*P/121+gain)/ell**2
                assert abs(exact-approx)*ell**3 < 1+P**2
    return 12


if __name__ == "__main__":
    print("short arc cases",arcs(),"weighted failures",double_count())
    print("adaptive meshes",adaptive(),"profile scales",asymptotics())
    print("normalized Gaussian tail ratios",grid())
    print("expansion cases",expansion())
