"""Exact interval proof of matching-quarter.md. Run with python3 -B.
The polytope intersection and hull subdivision are from check_arm_dual.
"""
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
from math import gcd
from check_arm_dual import (intersection, verify_hull, stats, BASIS, IJ,
                            Q, plus, DEN, value)

from check_arc_supports import principal_test

LAM, TAU, TAN, ODD = (Q(v,1000) for v in (616,117,487,-32))
BUDGET = Q(121,1000)
RT, LB, ADJ = Q(88,10), Q(94,1000), Q(1323,1000)
A0 = -Q(1,2)+16/(4+TAN)**2
C1 = Q(3,20)+A0+4*TAN*TAN/(4+TAN)**2
K = (1-LAM-BUDGET)/3
E, GAP = Q(1,4), Q(1,1000)
DATA = Path(__file__).with_name('matching_quarter_prices.txt')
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
    pA,pg,pm,pJ,shift,price,conjugate = ps
    return ((C1-LAM)*U*t+Q(3,20)*sgn*(g-m)*t+ODD*m*w
            -sgn*shift*t*t-price*om*(t-m)*t+conjugate*t*t
            +(t-m)*(LAM*g+om*((LAM-A0)*U-LAM*g-TAU*t))-K*cost
            -pA*(t*A-U*U)-pg*g*t-pm*m*t-pJ*(m*A+g*g)
            +(TAU*E-(1-LAM)*(Q(1,3)-E)+GAP)*t*t)


@lru_cache(None)
def coefficients(*args):
    maps = []
    for ps in [(0,)*7]+[tuple(int(i==j) for i in range(7)) for j in range(7)]:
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


def conjugate(price):
    assert 0<=price<=BUDGET
    if 3*price<=BUDGET:
        return price/4
    return (BUDGET+3*price)**2/(48*BUDGET)


def verify_band(lo, hi, prices, method=principal_test):
    assert len(prices)==6
    c = conjugate(Q(prices[-1],DEN))
    cov = tuple(x*c.denominator for x in (DEN,)+prices)+(c.numerator*DEN,)
    for region in product(range(3),(-1,1),(0,1),range(len(SLABS))):
        vs = vertices(lo,hi,*region)
        if not vs:
            continue
        for ends in product((0,1),(0,1),(-1,1)):
            maps = coefficients(*region,*ends)
            p = [sum(x*y for x,y in zip(col,cov)) for col in zip(*maps)]
            if not method(vs,p):
                return False
            stats['polynomials'] += 1
    stats['bands'] += 1
    return True


def subdivision(vs,p,depth=0):
    # Discard vectors with all incident cross terms nonpositive after
    # verifying their diagonals. A positive witness survives this operation.
    diag=[value(v,p) for v in vs]
    assert max(diag)<=0, ('positive diagonal',vs[diag.index(max(diag))])
    required=set()
    worst=0
    pair=None
    for i,j in combinations(range(len(vs)),2):
        vi,vj=vs[i],vs[j]
        b=value(plus(vi,vj),p)-diag[i]-diag[j]
        if b>0:
            required.update((i,j))
            if b>worst*vi[0]*vj[0]:
                worst=Q(b,vi[0]*vj[0])
                pair=i,j
    if pair is None:
        stats['certified hulls']+=1
        stats['max depth']=max(stats['max depth'],depth)
        return True
    if len(required)>4:
        # In the affine chart every point is a convex combination of at
        # most four vertices by elimination of affine dependencies.
        return all(subdivision(tuple(vs[k] for k in S),p,depth)
                   for S in combinations(sorted(required),4))
    assert depth<50, 'depth limit'
    i,j=pair
    vi,vj=vs[i],vs[j]
    v=[x*vj[0]+y*vi[0] for x,y in zip(vi,vj)]
    h=gcd(*v)
    mid=tuple(x//h for x in v)
    for k in pair:
        child=tuple(vs[l] for l in sorted(required) if l!=k)+(mid,)
        if not subdivision(child,p,depth+1):
            return False
    return True


def checks():
    assert 1-LAM+TAU==Q(501,1000)
    for e,k,r in [(Q(15,100),Q(6,100),2100),(Q(20,100),Q(325,10000),7200),
                  (Q(225,1000),Q(17,1000),25000), (Q(24,100),Q(78,10000),125000),
                  (E,Q(1,760),4300000), (Q(251,1000),Q(1,1510),17000000),
                  (Q(25195,100000),Q(1,36000),10**10),
                  (Q(25199,100000),Q(1,250000),5*10**11)]:
        budget = GAP-(1-LAM+TAU)*(e-E)
        assert k*(1-e)<budget and (1-e)**2*Q(2738,1000)**2<budget**2*r
        stats['examples']+=1
    for e,r,h in [(Q(250019,10**6),4300000,2738),(Q(250015,10**6),4700000,2867)]:
        cap=(GAP-(1-LAM+TAU)*(e-E))/(1-e)
        assert cap>Q(1,760) and cap**2*r>Q(h,1000)**2
        stats['reserve tests']+=1
    cap=Q(1321,10**6)
    assert cap>Q(1,760) and cap**2*4300000>Q(2738,1000)**2
    assert 2*K==Q(526,3000) and Q(501,1000)-cap>2*K
    for e,c,v in [(Q(26,100),Q(89,100),Q(4049,150000000)),
                  (Q(28,100),Q(69,100),Q(4459,18750000)),
                  (Q(3,10),Q(1,2),Q(13253,10000000)),
                  (Q(1,3),Q(1,4),Q(413,187500)),
                  (Q(3,8),Q(1,20),Q(19,1600000))]:
        assert Q(12625,100000)-cap-(Q(501,1000)-cap)*e+2*K*e*(1-c)==v>0
        stats['score budgets']+=1
    d0=Q(893,10000)
    assert 3*d0-2*d0*d0<Q(25199,100000)
    def charge(d):
        return d-Q(1,3)+max(max(Q(0),1-2*d)**2,1-3*d)/3
    for i in range(121):
        p=BUDGET*Q(i,120)
        d0=max(Q(1,4),(1+3*p/BUDGET)/8)
        assert conjugate(p)==p*d0-BUDGET*charge(d0)
        for j in range(101):
            d=Q(j,100)
            assert conjugate(p)>=p*d-BUDGET*charge(d)
            stats['conjugate checks']+=1
    # Compare the explicit scalar expression to the polynomial on its full
    # branch, including the median shift and both price regimes.
    from random import Random
    rng=Random(1157694)
    for _ in range(2000):
        U=Q(rng.randrange(61),60)
        z=Q(rng.randint(0,int(60*min(U/2,1-U))),60)
        m=Q(rng.randint(int(60*(z-U)),int(60*(U-3*z))),60)
        w=abs(m)
        g=rng.choice((-1,1))*z
        part=0 if m>=0 else (1 if w>=z else 2)
        high,om=(rng.randrange(2) for _ in range(2))
        A=U-z if high else max(w,m+2*z)
        f=U+2*w-1-g
        slab=next(l for l,(a,b) in enumerate(SLABS) if a<=w<=b)
        def H(m):
            return min(1-m,max(0,RT*abs(m)-LB-ADJ*m))
        transfer=(H(-m)*(U+g-w)+H(m)*(f+om*(1-U+g))
                  +(1-m-H(m))*((1-om)*max(0,f)+2*om*w))
        shift=Q(rng.randint(-6,6),100)
        p=BUDGET*Q(rng.randint(0,20),20)
        a=Q(3,20)*(g-m)-shift
        h=(1-m)*om
        upper=C1*U+abs(a)-A0*h*U
        lower=(LAM*(U-h*U-(1-m-h)*g)+(1-LAM)*(Q(1,3)-E)
               +K*transfer+p*h-conjugate(p))
        ps=(Q(3,10), Q(5,6), -Q(1,4), Q(7,8),shift,p,conjugate(p))
        residual=upper-lower+TAU*(E-h)+ODD*m*w+GAP
        residual-=sum(x*y for x,y in zip(ps,(A-U**2,g,m,m*A+g*g)))
        args=(part,1 if g>=0 else -1,int(f>=0),slab,high,om,1 if a>=0 else -1)
        v=(60,int(60*U),int(60*z),int(60*w))
        assert form(v,ps,*args)==residual*3600
        stats['direct tests']+=1
    for _ in range(1000):
        # The signed first product can select only half the probe rows.
        x=[rng.randint(-90,90) for _ in range(24)]
        b=rng.randint(-100,100)
        assert 2*sum(sorted(x)[12:])<=sum(x)+sum(abs(v-b) for v in x)
        stats['signed caps']+=1


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are enabled")
    import sys
    assert sys.argv[1:] in ([], ['--subdivide'])
    method = subdivision if sys.argv[1:] else principal_test
    checks()
    lo = Q(0)
    for line in DATA.read_text().splitlines():
        if line.startswith('#') or not line.strip():
            continue
        v, *ps = line.split()
        hi = Q(v)
        assert lo<hi<=1 and len(ps)==6
        assert verify_band(lo,hi,tuple(map(int,ps)),method), (lo,hi)
        lo=hi
    assert lo==1
    print(dict(stats))
    print("margin",GAP)


if __name__ == '__main__':
    main()

