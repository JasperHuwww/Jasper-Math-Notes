"""Rational proof of the continuous inequality in arm-dual.md.

All polytope coordinates are homogeneous integers (d,dU,dz,dw), z=|g|.
The prices in arm_dual_prices.txt are data, not executable expressions.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import gcd
from pathlib import Path

LAM, PRICE, TAN = Q(636,1000), Q(198,1000), Q(48,100)
MU, ODD, MIX = Q(45,1000), Q(124,1000), Q(61,100)
A = -Q(1,2)+16/(4+TAN)**2
C = Q(3,20)+A+4*TAN*TAN/(4+TAN)**2
K = (1-LAM-3*MU)/3
E = Q(21,100)
GAP = Q(1,1000)
DEN = 10**6
assert K>0 and 0<MIX<1 and 0<MU<1 and 0<LAM<1
DATA = Path(__file__).with_name('arm_dual_prices.txt')
stats = Counter()


def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            +a[1]*(b[2]*c[0]-b[0]*c[2])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def intersection(rows):
    # Cofactor null vector of three planes, normalize to d > 0.
    v = [(-1)**i * det(*(r[:i]+r[i+1:] for r in rows)) for i in range(4)]
    if not v[0]:
        return None
    h = gcd(*v)*(1 if v[0]>0 else -1)
    return tuple(a//h for a in v)


@lru_cache(None)
def vertices(lo, hi, part, cut):
    # All rows represent homogeneous inequalities >=0.
    rows = [(-lo.numerator,lo.denominator,0,0),
            (hi.numerator,-hi.denominator,0,0),
            (0,0,1,0),(0,0,0,1),(1,-1,-1,0)]
    if part==0:  # m=w, A_min=w+2z
        rows.append((0,1,-3,-1))
    elif part==1:  # m=-w, w>=z, A_min=w
        rows += [(0,0,-1,1),(0,1,-1,-1)]
    else:  # m=-w, w<=z, A_min=2z-w
        rows += [(0,0,1,-1),(0,1,-3,1)]
    if cut==0:  # U+2w-1<=-z
        rows.append((1,-1,-1,-2))
    elif cut==1:  # -z<=U+2w-1<=z
        rows += [(-1,1,1,2),(1,-1,1,-2)]
    else:  # U+2w-1>=z
        rows.append((-1,1,-1,2))
    verts = set()
    for triple in combinations(rows,3):
        v = intersection(triple)
        if v and all(sum(a*b for a,b in zip(r,v))>=0 for r in rows):
            verts.add(v)
    return tuple(sorted(verts))


def form(v, prices, part, cut, sign, high, om, sgn):
    """Homogenized quadratic on a fixed region, before clearing denominators."""
    t,U,z,w = v
    g = sign*z
    m = w if part==0 else -w
    H = U-z if high else (w+2*z,w,2*z-w)[part]
    v0 = U+2*w-t
    fwd = v0-g if cut==2 or (cut==1 and sign<0) else 0
    rev = v0+g if cut==2 or (cut==1 and sign>0) else 0
    pA,pg,pm,pJ = prices
    return ((C-LAM)*U*t + Q(3,20)*sgn*(g-m)*t + ODD*m*w
            +(t-m)*(LAM*g + om*((LAM-A)*U-LAM*g-PRICE*t-2*MU*w))
            - K*(MIX*(t-m)*fwd+(1-MIX)*(t+m)*rev)
            -pA*(t*H-U*U)-pg*g*t-pm*m*t-pJ*(m*H+g*g)
            + (PRICE*E-(1-LAM)*(Q(1,3)-E)+GAP)*t*t)


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


BASIS = [tuple(int(i==j) for i in range(4)) for j in range(4)]
IJ = list(combinations(range(4),2))


@lru_cache(None)
def coefficients(part,cut,sign,high,om,sgn):
    # Resolve form once as an affine function of the price vector.
    maps = []
    for ps in [(0,0,0,0)]+BASIS:
        val = [form(v,ps,part,cut,sign,high,om,sgn) for v in BASIS]
        diag = val[:]
        for i,j in IJ:
            val.append(form(plus(BASIS[i],BASIS[j]),ps,part,cut,sign,high,om,sgn)
                       -diag[i]-diag[j])
        if maps:
            val = [a-b for a,b in zip(val,maps[0])]
        maps.append(val)
    den = 1
    for row in maps:
        for x in row:
            den *= x.denominator//gcd(den,x.denominator)
    return tuple(tuple(int(x*den) for x in row) for row in maps)


def value(v, p):
    t,u,z,w = v
    return (p[0]*t*t+p[1]*u*u+p[2]*z*z+p[3]*w*w+
            p[4]*t*u+p[5]*t*z+p[6]*t*w+p[7]*u*z+p[8]*u*w+p[9]*z*w)


def verify_hull(vs, p, depth=0):
    """If the polarized matrix is nonpositive, the whole convex hull is safe.
    Otherwise subdivide by replacing one end of a pair by its midpoint.
    """
    diag = [value(v,p) for v in vs]
    if max(diag)>0:
        return False
    worst = 0
    pair = None
    for i,j in combinations(range(len(vs)),2):
        vi,vj = vs[i],vs[j]
        b = value(plus(vi,vj),p)-diag[i]-diag[j]
        if b>0 and b>worst*vi[0]*vj[0]:
            worst = Q(b,vi[0]*vj[0])
            pair = i,j
    if pair is None:
        stats['certified hulls'] += 1
        stats['max depth'] = max(stats['max depth'],depth)
        return True
    if depth>=24:
        return False
    i,j = pair
    vi,vj = vs[i],vs[j]
    v = [x*vj[0]+y*vi[0] for x,y in zip(vi,vj)]
    h = gcd(*v)
    mid = tuple(x//h for x in v)
    if value(mid,p)>0:
        return False
    for b in (i,j):
        child = vs[:b]+(mid,)+vs[b+1:]
        if not verify_hull(child,p,depth+1):
            return False
    return True


def verify_band(lo, hi, prices):
    for part,cut in product(range(3), repeat=2):
        vs = vertices(lo,hi,part,cut)
        if not vs:
            continue
        for sign,high,om,sgn in product((-1,1),(0,1),(0,1),(-1,1)):
            maps = coefficients(part,cut,sign,high,om,sgn)
            p = [sum(x*y for x,y in zip(col,(DEN,)+prices)) for col in zip(*maps)]
            if not verify_hull(vs,p):
                return False
            stats['polynomials'] += 1
    stats['bands'] += 1
    return True


def examples():
    # Compare both disjoint contributions to the available budget.
    assert 1-LAM+PRICE == Q(562,1000)
    for e,k,r in [(Q(15,100),Q(4,100),4700), (Q(18,100),Q(21,1000),17000),
                  (Q(20,100),Q(1,125),120000), (E,Q(1,800),4800000),
                  (Q(2117,10000),Q(1,20000),3000000000),
                  (Q(21174,100000),Q(1,36000),10**10)]:
        budget = GAP-(1-LAM+PRICE)*(e-E)
        assert (1-e)*k < budget
        assert (1-e)**2*Q(2738,1000)**2 < budget**2*r
        stats['examples'] += 1


def sample_branches():
    # Direct comparison to (3),(5),(6),(8) without using their expansion.
    prices = (Q(3,10), Q(5,6), -Q(1,4), Q(7,8))
    t = 9
    for i,j,k in product(range(t+1),range(-t,t+1),range(-t,t+1)):
        U,g,m = Q(i,t),Q(j,t),Q(k,t)
        w,z = abs(m),abs(g)
        if z>1-U or max(w,m+2*z)>U-z:
            continue
        part = 0 if m>=0 else (1 if w>=z else 2)
        cut = 0 if U+2*w<=1-z else (2 if U+2*w>=1+z else 1)
        L = MIX*(1-m)*max(0,U-g+2*w-1)+(1-MIX)*(1+m)*max(0,U+g+2*w-1)
        for high,om in product((0,1),repeat=2):
            H = U-z if high else max(w,m+2*z)
            h = (1-m)*om
            upper = C*U+Q(3,20)*abs(g-m)-A*h*U
            lower = (LAM*(U-h*U-(1-m-h)*g)
                     +(1-LAM)*(Q(1,3)-E)+K*L+2*MU*h*w)
            residual = upper-lower+PRICE*(E-h)+ODD*m*w+GAP
            residual -= sum(x*y for x,y in zip(prices,(H-U**2,g,m,m*H+g*g)))
            args = (part,cut,1 if g>=0 else -1,high,om,1 if g>=m else -1)
            v = (t,i,abs(j),abs(k))
            assert form(v, prices, *args)==residual*t*t
            stats['direct tests'] += 1


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are enabled")
    examples()
    sample_branches()
    lo=Q(0)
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

