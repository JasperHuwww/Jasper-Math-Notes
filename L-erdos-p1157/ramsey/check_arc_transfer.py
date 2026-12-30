"""Exact interval proof of arc-transfer.md. Run with python3 -B.
The polytope intersection and hull subdivision are from check_arm_dual.
"""
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
from math import gcd
from check_arm_dual import (intersection, verify_hull, stats, BASIS, IJ,
                            Q, plus, DEN, value)

LAM, TAU, TAN, ODD = (Q(v,1000) for v in (598,181,365,31))
RT, LB, ADJ = Q(73,10), Q(623,1000), Q(716,1000)
A0 = -Q(1,2)+16/(4+TAN)**2
C1 = Q(3,20)+A0+4*TAN*TAN/(4+TAN)**2
K = (1-LAM)/3
E, GAP = Q(225,1000), Q(2,1000)
DATA = Path(__file__).with_name('arc_transfer_prices.txt')
CUTS = sorted({Q(0), Q(1)} | {
    v for s in (-1,1) for v in (LB/(RT-s*ADJ),(1+LB)/(RT+s*(1-ADJ)))})
SLABS = tuple(zip(CUTS,CUTS[1:]))
assert len(CUTS)==6 and CUTS[0]==0 and CUTS[-1]==1 and K>0


def vertices(lo,hi,part,sign,active,slab):
    a,b = SLABS[slab]
    if a>hi:
        return ()
    rows = [(-lo.numerator,lo.denominator,0,0),
            (hi.numerator,-hi.denominator,0,0),
            (0,0,1,0),(1,-1,-1,0),
            (-a.numerator,0,0,a.denominator),(b.numerator,0,0,-b.denominator)]
    if part==0:
        rows.append((0,1,-3,-1))
    elif part==1:
        rows += [(0,0,-1,1),(0,1,-1,-1)]
    else:
        rows += [(0,0,1,-1),(0,1,-3,1)]
    rows.append((-1,1,-sign,2) if active else (1,-1,sign,-2))
    vs = set()
    for triple in combinations(rows,3):
        v = intersection(triple)
        if v and all(sum(x*y for x,y in zip(r,v))>=0 for r in rows):
            vs.add(v)
    return tuple(sorted(vs))


@lru_cache(None)
def branch(s,slab):
    # Return coefficients on t,w for the homogeneous version of H(s*w).
    a,b = SLABS[slab]
    slope = RT-s*ADJ
    if slope*b<=LB:
        return 0,0
    if (slope+s)*a>=1+LB:
        return 1,-s
    assert slope*a>=LB and (slope+s)*b<=1+LB
    return -LB,slope


def form(v,ps,part,sign,active,slab,high,om,sgn):
    t,U,z,w = v
    s = 1 if part==0 else -1
    m,g = s*w,sign*z
    A = U-z if high else (w+2*z,w,2*z-w)[part]
    a,b = branch(s,slab)
    h = a*t+b*w
    a,b = branch(-s,slab)
    rev = a*t+b*w
    f = U+2*w-t-g
    hinge = f if active else 0
    cost = (h*(f+om*(t-U+g))+rev*(U+g-w)
            +(t-m-h)*((1-om)*hinge+2*om*w))
    pA,pg,pm,pJ = ps
    return ((C1-LAM)*U*t+Q(3,20)*sgn*(g-m)*t+ODD*m*w
            +(t-m)*(LAM*g+om*((LAM-A0)*U-LAM*g-TAU*t))-K*cost
            -pA*(t*A-U*U)-pg*g*t-pm*m*t-pJ*(m*A+g*g)
            +(TAU*E-(1-LAM)*(Q(1,3)-E)+GAP)*t*t)


@lru_cache(None)
def coefficients(*args):
    maps = []
    for ps in [(0,0,0,0)]+BASIS:
        val = [form(v,ps,*args) for v in BASIS]
        diag = val[:]
        for i,j in IJ:
            val.append(form(plus(BASIS[i],BASIS[j]),ps,*args)-diag[i]-diag[j])
        if maps:
            val = [a-b for a,b in zip(val,maps[0])]
        maps.append(val)
    den = 1
    for row in maps:
        for x in row:
            den *= x.denominator//gcd(den,x.denominator)
    return tuple(tuple(int(x*den) for x in row) for row in maps)


def verify_band(lo, hi, prices):
    for region in product(range(3),(-1,1),(0,1),range(len(SLABS))):
        vs = vertices(lo,hi,*region)
        if not vs:
            continue
        for ends in product((0,1),(0,1),(-1,1)):
            maps = coefficients(*region,*ends)
            p = [sum(x*y for x,y in zip(col,(DEN,)+prices)) for col in zip(*maps)]
            if not verify_hull(vs,p):
                return False
            stats['polynomials'] += 1
    stats['bands'] += 1
    return True


def H(m):
    return min(1-m,max(0,RT*abs(m)-LB-ADJ*m))


def tests():
    assert 1-LAM+TAU == Q(583,1000)
    for e,k,r in [(Q(15,100),Q(53,1000),2700), (Q(20,100),Q(1,50),18000),
                  (Q(21,100),Q(133,10000),43000), (E,Q(1,400),1200000),
                  (Q(228,1000),Q(1,3200),80000000),
                  (Q(22838,100000),Q(1,30000),7000000000)]:
        budget = GAP-(1-LAM+TAU)*(e-E)
        assert k*(1-e)<budget and (1-e)**2*Q(2738,1000)**2 < budget**2*r
        stats['examples'] += 1
    # Compare against a direct two-orientation payment before transposition.
    def local(U,g,V,h,m,o):
        w = abs(m)
        ell = U+V+w-1-g+h
        P = (1-m)*((1-o)*max(0,ell)+o*(V+h+w))
        f = U+2*w-1-g
        X = H(m)*(f+o*(1-U+g))+H(-m)*(U+g-w)
        return P, X+(1-m-H(m))*((1-o)*max(0,f)+2*o*w)
    from random import Random
    rng = Random(1157692)
    for _ in range(5000):
        m = Q(rng.randint(-48,48),48)
        w = abs(m)
        def pair():
            U = Q(rng.randint(int(48*w),48),48)
            z = int(48*min(U-w,1-U))
            return U,Q(rng.randint(-z,z),48)
        U,g=pair()
        V,h=pair()
        p,x=local(U,g,V,h,m,Q(rng.randint(0,6),6))
        q,y=local(V,h,U,g,-m,Q(rng.randint(0,6),6))
        assert x+y<=p+q
        stats['paired tests'] += 1
    ps = (Q(3,10), Q(5,6), -Q(1,4), Q(7,8))
    t=10
    for i,j,k in product(range(t+1),range(-t,t+1),range(-t,t+1)):
        U,g,m = Q(i,t),Q(j,t),Q(k,t)
        w,z = abs(m),abs(g)
        if z>1-U or max(w,m+2*z)>U-z:
            continue
        part = 0 if m>=0 else (1 if w>=z else 2)
        active = int(U+2*w>=1+g)
        slab = next(l for l,(a,b) in enumerate(SLABS) if a<=w<=b)
        for high,om in product((0,1),repeat=2):
            A = U-z if high else max(w,m+2*z)
            h = (1-m)*om
            upper = C1*U+Q(3,20)*abs(g-m)-A0*h*U
            lower = (LAM*(U-h*U-(1-m-h)*g)
                     +(1-LAM)*(Q(1,3)-E)+K*local(U,g,w,0,m,om)[1])
            residual = upper-lower+TAU*(E-h)+ODD*m*w+GAP
            residual -= sum(x*y for x,y in zip(ps,(A-U**2,g,m,m*A+g*g)))
            args = (part,1 if g>=0 else -1,active,slab,high,om,1 if g>=m else -1)
            v = (t,i,abs(j),abs(k))
            assert form(v,ps,*args)==residual*t*t
            stats['direct tests'] += 1


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are enabled")
    tests()
    lo = Q(0)
    for line in DATA.read_text().splitlines():
        if line.startswith('#') or not line.strip():
            continue
        v, *ps = line.split()
        hi = Q(v)
        assert lo<hi<=1 and len(ps)==4
        assert verify_band(lo,hi,tuple(map(int,ps))), (lo,hi)
        lo=hi
    assert lo==1
    print(dict(stats))
    print('margin',GAP)


if __name__ == '__main__':
    main()
