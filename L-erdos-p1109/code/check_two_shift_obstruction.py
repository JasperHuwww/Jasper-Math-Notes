"""Finite verifications of the two-shift obstruction and cube normalization.

The simulation uses the limiting cosine modulation after averaging the
hidden coordinate. It is not a test of the extremal integer problem.
"""
from cmath import exp as cexp
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import cos, pi, sqrt
from random import Random


def expansion():
    n = 0
    survivors = []
    for c in product((-1,0,1), repeat=4):
        if sum(c)==0 and c[1]+c[3]==0 and c[2]+c[3]==0:
            survivors.append(c)
    assert set(survivors)=={(0,0,0,0),(1,-1,-1,1),(-1,1,1,-1)}
    for R in (11,17,29):
        chars = [cexp(2j*pi*i/R) for i in range(R)]
        for a,b in product(range(-4,5),range(R)):
            g = sum(chars[(a*j*j+b*j)%R] for j in range(R))/R
            target = 1/sqrt(R) if a else float(b==0)
            assert abs(abs(g)-target)<1.e-12
            n+=1
        for u,v in product(range(R),repeat=2):
            # For a generic pair only the two parallelogram patterns
            # have zero linear and quadratic terms.
            if any(sum(c)==0 and ((c[1]+c[3])*u+(c[2]+c[3])*v)%R==0
                   and c not in survivors for c in product((-1,0,1),repeat=4)):
                continue
            t = (0,u,v,u+v)
            for c in survivors:
                assert sum(x*y*y for x,y in zip(c,t))==2*c[3]*u*v
                n+=1
    return n


def cube():
    rng = Random(822)
    n = 0
    for _ in range(25):
        f = {x:rng.randrange(1,11) for x in rng.sample(range(21),11)}
        q = rng.randrange(3,9)
        R = Counter()
        for x,y in product(f,repeat=2):
            R[x-y]+=f[x]*f[y]
        total = sum(v*v for v in R.values())
        mass = Counter()
        lhs = F()
        rhs = F()
        for h,k in product(R,repeat=2):
            g = {x:f[x]*f[x+h]*f[x+k]*f[x+h+k] for x in f
                 if x+h in f and x+k in f and x+h+k in f}
            T = sum(g.values())
            if not T:
                continue
            mass[h]+=T
            projected = Counter()
            for x in g:
                projected[x%q]+=g[x]
            lhs += F(q*sum(g[x]*g[y] for x,y in product(g,repeat=2)
                           if (y-x)%q==0),T*total)
            rhs += F(T,total)*sum(q*F(v,T)**2 for v in projected.values())
            n += 1
        assert lhs==rhs and rhs>=1
        assert {k:v*v for k,v in R.items()}==mass
    return n


def masked_witness():
    # Exact finite-field reduction by orthogonality. Compare every
    # pattern of the four sign selectors, before using any optimizer.
    errors = []
    for R in (101,401,1601):
        assert all(R%k for k in range(2,int(sqrt(R))+1))
        chars = [cexp(2j*pi*i/R) for i in range(R)]
        masks = {s:[i for i in range(R) if (chars[(i*i)%R].real>0)==(s>0)]
                 for s in (-1,1)}
        spectra = {}
        for s in masks:
            for phase in (0,1):
                spectra[s,phase] = [sum(chars[(phase*i*i-j*i)%R]
                    for i in masks[s])/R for j in range(R)]
        def form(signs,phase):
            a,b,c,d = [spectra[s,phase] for s in signs]
            return sum(a[i]*(b[i]*c[i]).conjugate()*d[i] for i in range(R))
        error = 0.
        for signs in product((-1,1),repeat=4):
            x,y,z,w = signs
            mass = form(signs,0).real
            expected = x*y*z*w*form(signs,1).real/mass
            error = max(error,abs(expected-(2/pi)**4))
        errors.append(error)
    assert errors[-1]<.04
    return errors


def encoding():
    rng = Random(323)
    n = 0
    for p,R in ((7,19),(11,43),(17,73)):
        q = p*p
        last = 2*(q//4)-1
        for _ in range(2000):
            i = [rng.randint(1,last) for _ in range(3)]
            i.append(i[1]+i[2]-i[0])
            if not (1<=i[3]<=last):
                continue
            y = [rng.randrange(R) for _ in range(3)]
            y.append((y[1]+y[2]-y[0])%R)
            carry = (y[1]+y[2]-y[0]-y[3])//R
            assert carry in (-1,0,1)
            z = [rng.randrange(R) for _ in range(3)]
            z.append(z[1]+z[2]-z[0]+carry)
            if not (0<=z[-1]<R):
                continue
            a = [i[j]+q*(y[j]+R*z[j]) for j in range(4)]
            assert a[0]+a[3]==a[1]+a[2]
            for j in (1,2):
                h = a[j]-a[0]
                d = (h+q//2)%q-q//2
                assert d==i[j]-i[0] and ((h-d)//q-(y[j]-y[0]))%R==0
            n+=1
    return n


def bias():
    rng = Random(1109322)
    p,R = 401,10009
    bits = [rng.choice((-1,1)) for _ in range(p)]
    tv,chi,z = 0.,0.,0.
    for _ in range(4000):
        a,b = rng.randrange(p),rng.randrange(p)
        u,v = rng.randrange(R),rng.randrange(R)
        t = cos(2*pi*((2*u*v)%R)/R)/8
        m = sum(bits[j]*bits[(j+a)%p]*bits[(j+b)%p]*bits[(j+a+b)%p]
                for j in range(p))/p
        # The normalized likelihood is (1+t*sign)/(1+t*m).
        tv += abs(t)*(1-m*m)/2
        chi += t*t*(1-m*m)/(1+t*m)
        z += 1+t*m
    assert abs(tv/z-1/(8*pi))<.002
    assert abs(chi/z-1/128)<.0006
    return tv/z,chi/z


if __name__=="__main__":
    print("character checks",expansion(),"exact cube cases",cube())
    print("modulation TV and chi-square",bias())
    print("integer encoding",encoding(),"worst witness errors",masked_witness())

