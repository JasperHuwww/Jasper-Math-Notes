"""Independent finite calculations for the single-prime and integrated constants.

These tests do not establish regularity, uniformity of errors, or sharpness
for sets of integers. All logs are natural.
"""
from collections import defaultdict
from decimal import Decimal as D, localcontext
from itertools import product
from math import exp, log, pi, sqrt, fsum
from random import Random


def log_energy(mu,b):
    f = [x**((3-b)/4) for x in mu]
    conv = [0.]*(2*len(f)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(f):
            conv[i+j] += x*y
    return log(fsum(x*x for x in conv))


def derivative_cases():
    # Fixed positive input. The exact derivative involves the marginal
    # of the energy law, which need not equal the input away from a maximum.
    r = Random(1109)
    n = 0
    for m in range(2,10):
        for b in (0.001,0.01,0.05,0.12):
            data = [r.randrange(1,100) for _ in range(m)]
            mu = [t/sum(data) for t in data]
            eta = defaultdict(float)
            for x,y,z in product(range(m), repeat=3):
                w = x+y-z
                if 0 <= w < m:
                    eta[x] += (mu[x]*mu[y]*mu[z]*mu[w])**((3-b)/4)
            expected = -sum(eta[x]*log(mu[x]) for x in eta)/sum(eta.values())
            step = 1.e-5
            fd = (log_energy(mu,b+step)-log_energy(mu,b-step))/(2*step)
            assert abs(expected-fd)<1.e-9
            assert log_energy(mu,b) <= log_energy(mu,0)+b*expected+1.e-12
            n += 1
    # For a symmetric three-point set use the middle weight as a free
    # variable, and find a stationary law by bisection. This exercises
    # the entropy derivative with genuinely unequal marginal masses.
    for b in (0.12,0.18,0.24,0.30):
        def error(t):
            a,c = ((1-t)/2)**((3-b)/4), t**((3-b)/4)
            energy = 2*a**4+8*a*a*c*c+(2*a*a+c*c)**2
            return (6*a*a*c*c+c**4)/energy-t
        left,right = 1/3,0.65
        assert error(left)>0 and error(right)<0
        for _ in range(70):
            t = (left+right)/2
            if error(t)>0:
                left = t
            else:
                right = t
        mu = [(1-t)/2,t,(1-t)/2]
        fd = (log_energy(mu,b+step)-log_energy(mu,b-step))/(2*step)
        assert abs(error(t))<1.e-12 and abs(fd+sum(x*log(x) for x in mu))<1.e-9
        n += 1
    return n


def gaussian_cases():
    c = log(3*sqrt(3)/4)
    h = (1+log(pi))/2
    n = 0
    for u in (100,300,1000,10000,100000):
        v = log(log(u))
        beta = c/(2*u-v/2+h-log(4))
        a = (3-beta)/4
        exact = (1.5-2*a)*log(pi)-log(2)-1.5*log(a)
        assert 0 < exact+c-beta*h < beta**2
        # Use a small grid to integrate the normalized Gaussian at
        # the proposed cutoff, cancelling s^beta analytically.
        R = sqrt(log(u)+2*v)
        for width in (20,45):
            lim = int(R*width)
            data = [exp(-(x/width)**2) for x in range(-lim,lim+1)]
            mass = fsum(data)
            value = log_energy([x/mass for x in data], beta)-beta*log(width)
            assert abs(value-exact)<8/(u*log(u)**2)
            n += 1
    for j in range(1,101):
        J = j/100
        t = (J/4)**3
        assert 4*t*J-7*exp(-c)*t**(4/3) > J**4/32
    return n


def integration():
    with localcontext() as ctx:
        ctx.prec = 70
        c = (3*D(3).sqrt()/4).ln()
        h = (D("3.1415926535897932384626433832795028841971693993751").ln()+1)/2
        K = h-D(4).ln()
        gain = 2*c/121*(2-K-c/11)
        assert D(".00990342426") < gain < D(".00990342427")
        m = D(8)/11
        n = 0
        for j in (2,4,6,8,10,12):
            ell = D(10)**j
            V = ell.ln().ln()
            beta = c/(2*ell-V/2+K)
            exact = (8-m*c/(2*ell**2))/(11+beta)
            approx = m-4*c/(121*ell)-(c*V/121+gain)/ell**2
            assert abs(exact-approx)*ell**3 < 1+V**2
            for b in (D("-.1"),D(0),D(".1"),D(".3")):
                inv = c/(beta+b/ell**2)
                assert abs(inv-(c/beta-4*b/c))*ell < 100*(1+V)
            n += 1
        for stop in (0.1,0.5,1.0,2.0):
            steps = 20000
            slope = 2/float(c)
            quad = fsum(exp(-slope*(j+0.5)*stop/steps) for j in range(steps))*stop/steps
            assert abs(quad-(1-exp(-slope*stop))/slope)<1.e-8
        print("constant",str(gain)[:23])
        return n


if __name__ == "__main__":
    print("derivative checks", derivative_cases())
    print("Gaussian grid checks", gaussian_cases())
    print("expansion scales", integration())
