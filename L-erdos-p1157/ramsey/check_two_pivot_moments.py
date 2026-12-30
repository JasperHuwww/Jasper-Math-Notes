"""Finite component checks for two-pivot-moments.md."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import isqrt
from check_two_pivots import vector, multiply, line, reduced_coordinates


def orders():
    count = 0
    for n in range(3, 10):
        p = 1 << (n-1)
        lines = list(range(1, p, 2))
        lines.sort(key=lambda t: format(t, '0%db' % (n-1))[::-1])
        for a,b in combinations(lines,2):
            assert reduced_coordinates([p,a,b]) == [4,1,3]
            count += 1
    print("prefix comparisons", count)


def directions():
    # Ignore global signs, which have no effect on a zero dot product.
    fam = [set(s) for j in (1,2) for s in combinations((1,2,3),j)]
    count = prod_count = wrong = 0
    for R12,R21,R13,R31,R23,R32 in product(fam,repeat=6):
        if R12 & R21 or R13 & R31 or R23 & R32:
            continue
        count += 1
        if len(R13)==1:
            target = next(iter(R13))
            # The failure at 12 implies a same-line type change.
            assert all(x!=y for x,y in product(R12-{target},R13))
            second = True
        else:
            P, = R31
            if R21==R31:
                second=False
                target=P
                assert all(x!=y for x,y in product(R32-{target},R31))
            else:
                C = min(R21-{P})
                assert C in R13 and C not in R12
                target, = R13-{C}
                assert (R13-{target}).isdisjoint(R12)
                assert (R12-{target}).isdisjoint(R13)
                second=True
        sy,ty,sz,tz = (R23,R23,R12,R13) if second else (R32,R21,R32,R31)
        good = lambda a,b,c,d:(c==d==target if second else a==b==c==d==target)
        for y,z,a,b,c,d in product(R23,R32,sy,ty,sz,tz):
            dot=sum(multiply(*map(vector,(y,z,a,b,c,d))))
            if good(a,b,c,d):
                assert dot==0
                prod_count+=1
            elif dot:
                wrong+=1
    assert wrong>0
    print("direction families",count,"good products",prod_count,"nonzero exceptions",wrong)


def moment():
    # For a binary m by n board with k ones, the required inequality
    # after cancelling dimensions is sum sqrt(rows) * sum sqrt(cols) >= k sqrt(k).
    scale = 10**12
    count=exact=0
    for m,n in [(2,3),(3,3),(3,4),(4,4)]:
        for H in product([0,1],repeat=m*n):
            k = sum(H)
            a = [sum(H[i*n:i*n+n]) for i in range(m)]
            b = [sum(H[j::n]) for j in range(n)]
            if sum(x>0 for x in a)*sum(y>0 for y in b)==k:
                # A rectangle gives equality identically.
                assert all(x==0 or x==sum(y>0 for y in b) for x in a)
                exact+=1
            else:
                A,B=(sum(isqrt(x*scale*scale) for x in R) for R in [a,b])
                assert (A*B)**2 > k**3*scale**4
            count+=1
    print("indicator boards",count,"rectangles",exact)


def scalar():
    z=Q(24,25)
    slope=3*z/2
    constant=-z**3/4
    alpha=Q(12,25)
    w=Q(3,2)*alpha/(1-alpha)
    r=1-slope/(2*w)
    minimum=slope*r+constant+w*(1-r)**2
    upper=Q(3,4)+1/alpha-2
    assert minimum==Q(13194,15625) and upper==Q(5,6)
    assert minimum-upper==Q(1039,93750)
    # The tangent is in r. Remainder equals (sqrt(2r)-z)^2(2sqrt(2r)+z)/4.
    for i in range(151):
        v=Q(i,100)
        assert v**3/2-slope*v*v/2-constant==(v-z)**2*(2*v+z)/4
    print("lower",minimum,"upper",upper,"gap",minimum-upper)


if __name__=="__main__":
    orders()
    directions()
    moment()
    scalar()

