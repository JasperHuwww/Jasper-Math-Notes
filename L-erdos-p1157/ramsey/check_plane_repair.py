"""Rational comparisons and small binary checks for plane-repair.md."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb

P = F(599,2000)
HMIN = (8*P-1)/7
U = F(81,400)
R = 1-2*U
D = F(1131,20000)
A = F(311,1000)

def poly_test(func,left,right,degree=4,depth=0):
    """Certify strict positivity of a polynomial on a closed interval.

    Interpolate the Bernstein coefficients exactly. The degree bound comes
    from the expressions passed below. Subdivide only if needed.
    """
    assert depth < 20 and left < right
    data=[]
    for i in range(degree+1):
        t=F(i,degree)
        assert isinstance(func(left+t*(right-left)),F)
        data.append([comb(degree,k)*t**k*(1-t)**(degree-k)
                     for k in range(degree+1)]+[func(left+t*(right-left))])
    for i in range(degree+1):
        data[i]=[z/data[i][i] for z in data[i]]
        for j in range(degree+1):
            if j!=i:
                data[j]=[z-data[j][i]*w for z,w in zip(data[j],data[i])]
    if min(row[-1] for row in data)>0:
        return 1
    mid=(left+right)/2
    assert min(map(func,[left,mid,right]))>0
    return (poly_test(func,left,mid,degree,depth+1)
            +poly_test(func,mid,right,degree,depth+1))

def spectral():
    # Assume r+s+t <= 5/4 with r >= s >= t the top magnitudes.
    # Convexity reduces the upper bound to two endpoint functions.
    def gap(r,s):
        t=F(5,4)-r-s
        return HMIN-r**4-s**4-t*t*(1-r*r-s*s)
    n=poly_test(lambda r: gap(r,(F(5,4)-r)/2), F(11,25),R)
    n+=poly_test(lambda r:gap(r,r),F(11,25),F(1,2))
    n+=poly_test(lambda r:gap(r,1-r),F(1,2),R)
    def gap2(d):
        lo=F(1,2)-2*d
        return HMIN-4*d*d-sum(x**4-4*d*d*x*x for x in (R,1-R,lo,lo))
    n+=poly_test(gap2,D,F(1,8))
    # Negative and positive rank-two phases, respectively.
    assert F(42,64)*4*D+7*D**2<P
    b=F(42,64)*(4*D)**2
    rank_two=2*(F(42,64)-6*(F(11,32)-P+b)-b)
    assert rank_two>A
    assert 7*U**2<P and F(1,8)+21*U**3<P
    print("spectral pieces",n,"quadratic cost",rank_two,
          "incoherent cap",F(1,8)+21*U**3)

def single(e):
    return 7*e*(1-2*e)*(1-4*e)

def clean(e):
    t=max(F(0),1-4*e)
    return (15+7*t**3+42*t**2-7*max(F(0),4*e-1))/64

def upper(e):
    return clean(e)+F(7,4)*(e**3+3*((2*U-e)**3+2*(e-U)**3))

def prices(A=A):
    n=poly_test(lambda e:single(e)+7*(3-8*e)*e*e/3-A,F(133,1000),F(3,16))
    n+=poly_test(lambda e:7*e*(1-4*e)-A,F(3,16),F(19,100))
    # On [.19,.217] a <= .311 bounds s2 from above.
    # The positive allowance for s2^(3/2) is checked before squaring.
    def margin(e):
        return P-clean(e)-F(7,4)*e**3
    def allowance(e):
        return 42*(1-4*e)
    l,r=F(19,100),F(217,1000)
    n+=poly_test(margin,l,r)
    n+=poly_test(lambda e: A-single(e),l,r)
    n+=poly_test(lambda e:margin(e)**2*allowance(e)**3
                 -F(21,4)**2*(A-single(e))**3,l,r,9)
    n+=poly_test(lambda e:P-upper(e),r,F(1,4))
    n+=poly_test(lambda e:P-upper(e),F(1,4),3*U/2)
    print("price pieces",n,"large error endpoint",upper(3*U/2))
    p=F(3546,10000)
    bound=F(327,1250)
    assert F(9,10)-F(9,5)*p>=bound
    assert p-F(3,10)**2-(p-F(3,10))**2>=bound
    assert 2*P*(1-P)>bound
    print("bound",bound,"normalized",(33+bound)/13122,
          "comparison",(33+bound)*512/17055)

def compress():
    # Every 3-subspace as a 16-bit mask.
    flats={sum(1<<x for x in range(16) if bin(x&u).count("1")%2==0)
           for u in range(1,16)}
    assert len(flats)==15
    vals=[sum(b&x==x for x in flats) for b in range(1<<16)]
    checks=0
    for v in range(1,16):
        pairs=[(1<<x,1<<(x^v)) for x in range(16) if x<x^v]
        for a in range(1<<16):
            b=a
            for i,j in pairs:
                if a&j and not a&i:
                    b^=i|j
            assert vals[a]<=vals[b]
            checks+=1
    print("compression comparisons",checks)

def local():
    # Quadratic model on a fully projecting three-space with kernel 4.
    nonzero=range(1,8)
    q=[int(x&3==3) for x in nonzero]
    for l in range(8):
        u={x for x,y in zip(nonzero,q) if y^(bin(x&l).count("1")%2)}
        assert (any({x,x^4}<=u for x in range(1,4))
                or all(x in u or (x^4) in u for x in range(1,4)))
        z=set(nonzero)-u
        assert z=={4} or len(z)>=3
    ind=[t for t in combinations(nonzero,3) if t[0]^t[1]!=t[2]]
    assert len(ind)==28
    for a,b,c in product(range(4),repeat=3):
        g=[(a if x&1 else 0)^(b if x&2 else 0)^(c if x&4 else 0) for x in range(8)]
        r=[t for t in ind if all(g[x] for x in t)]
        counts=(len(r),sum(len({g[x] for x in t})==1 for t in r))
        assert counts=={1:(0,0),2:(4,4),4:(16,0)}[len(set(g))]
    print("scalar projections and 64 linear restrictions checked")

if __name__=="__main__":
    spectral()
    prices()
    compress()
    local()
