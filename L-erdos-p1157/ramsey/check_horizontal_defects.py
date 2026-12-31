"""Exact checks for horizontal-defects.md. No enumeration of ovoids is assumed."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb

from check_horizontal_residual import bound


def masks(p):
    """Finite conic point counts, including the tangent parameters."""
    sq = {a*a % p for a in range(1, p)}
    def values(a, b):
        for x in range(p):
            y = ((x-a)**2-b) % p
            yield 1 if not y else 2 if y in sq else 0
    return [tuple(values(a, b)) for a in range(p) for b in range(1, p)]


def costs(p):
    mm = masks(p)
    # Check all pairs, without the common affine normalization.
    least = 2*p
    sec = p
    for i, x in enumerate(mm):
        for j in range(i+1):
            y = mm[j]
            least = min(least, sum(map(min, x, y)))
            sec = min(sec, sum(a == b == 2 for a, b in zip(x, y)))
    return least, sec


def maximum_key(t, cost, sec):
    """All nondecreasing deficit lists passing the necessary counts."""
    best = []
    assert sec > 0
    for k in range(1, 2*comb(t-1, 2)//sec + 2):
        def valid(ds):
            for j in range(2, k+1):
                if ds[0]+ds[1] < cost+2:
                    return False
                if sum((d-1)**2 for d in ds[:j]) < cost*comb(j, 2):
                    return False
                if sum(comb(d-1, 2) for d in ds[:j]) < sec*comb(j, 2):
                    return False
            return True
        options = [sum(t+1-d for d in ds)
                   for ds in combinations_with_replacement(range(1, t+1), k)
                   if valid(ds)]
        if not options:
            break
        best.append(max(options))
    return best


def geometry(p, b, t, cost, sec):
    """The inputs on planar arcs, Kakeya and pencil forms are separate."""
    n = p*p+1-b
    N = p**3+p+b
    K = n*(p+1)
    S1 = (p+1)**2*b
    S2 = (p+1)*b*(2*p+b)
    H = (p+1)*comb(b, 2)
    assert 2*p <= b < 3*p
    A = Q((p+2)//3-1, t)
    h0 = (p-1)//2
    assert (1-A*(t+1)/h0)*(3*p+1-b) >= Q(p, p+1)
    assert all((p+2)//3-d >= A*(t+1-d) for d in range(1, t+1))
    seq = maximum_key(t, cost, sec)
    lower = (p+1)*(t+1)*N-(p+t+2)*S1+S2-(p+1-Q(b-p, p+1))*H/A
    margin = lower-max(seq)*K
    assert margin > 0, (p, b, t, seq, margin)
    print("spatial",p,b,t,"cost/sec",cost,sec,"key",seq,"A",A,"gap",margin)


def centered(p, x, cap):
    """cap already excludes the origin and infinity."""
    r = Q(1, p)
    C = 1/(1-r)
    L = ((p*p+1)*x-1)*r*C
    N = r*r*(1-x-L)
    M = C-p*x
    assert C/2 >= p*x and M >= p*(C*r/2)
    val = bound(p,x,cap)
    assert val is not None
    return val - (M-C/2)*(r*r*(1-x+N)/2-r*N)


def direct_affine(p, x, cap):
    """Expand the comparison in sigma,V with the new tail from the outset."""
    r = Q(1,p)
    C = Q(p,p-1)
    h = C*r
    P = C+r
    L = ((p*p+1)*x-1)*h
    a = (C-r)/(2*P)
    E = C-(p-r)*x
    B = E/(P+x*h*h/(C*(1-p*x)))
    eta = (C-r+x*(C*C-1)/(C*(1-p*x)))*L-C/4
    x1 = min(h/2, (1+(p-1)*B)/(p*p+1))
    m = (B-L)/(1+2*h)
    t = x1*(h*B+(C+1)*m/2)/(C*(1-p*x1))
    N = r*r*(1-x-L)
    upper = Q(p*p*cap,(p*p-1)*(p-1))-p*p*x
    midpoint_tail = C*r*r*(1-x+N)/4+(C/2-p*x)*r*N
    def excess(sigma, V):
        delta = (sigma+eta*V)/E
        U = B-delta
        lhs = r*(1+r)*(B*(B-x1)-(2*B-x1)*delta)-r*V
        lhs -= r*r*((B+a*m)*V+(V+sigma/P)/2)
        j = U-(1-r)*V-p*x
        rhs = C*(B*j+delta*max(0,p*x-L)+(a*V+t)*max(0,B-p*x))
        rhs += t*(N+r*V)+(1-a)*C*r*V/2-r*(C-p*x1)*V
        rhs += upper*r*r*(1-x-U-V)+midpoint_tail
        return rhs-lhs
    v = excess(0,0)
    cs = v-excess(1,0)
    cv = v-excess(0,1)
    assert cs>0 and cv>0
    return v+C*N/(4*cs)+(1-a)**2*C*C*N/(16*cv)


def trial(p, b, c):
    x = Q(1, 2*p)-Q(c)/p**3
    val = centered(p,x,p*p-b-2)
    assert val == direct_affine(p,x,p*p-b-2)
    assert val < 0, (p, b, c, val)
    print("trial",p,b,c,"scaled",float(p*p*val),"palettes",
          [1//x**j for j in (1,2,3)])


if __name__ == "__main__":
    for p,b,t,c in [(17,38,4,Q(1,128)),(19,46,4,Q(1,12)),(23,56,3,Q(1,12)),
                    (23,61,4,Q(1,5))]:
        geometry(p,b,t,*costs(p))
        trial(p,b,c)
