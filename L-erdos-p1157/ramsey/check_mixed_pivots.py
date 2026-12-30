"""Exact local checks for mixed-pivots and ring-charts."""
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random


def scalar():
    tests=wrong=0
    for m in range(1,13):
        for k,r,i,j in product(range(m+1),range(m+1),range(m+1),(2,3)):
            # w=r/m, x<=w, y<=1-w. Enumerate with denominator m.
            if i>r:
                continue
            for y in range(m-r+1):
                lhs=(i+y)**j*m
                bound=i*m**j+k**j*(m-r)
                error=max(0,y*m-k*(m-r))
                assert lhs<=bound+j*error*m**(j-1)
                wrong+=lhs>bound
                tests+=1
    assert wrong
    theta=Fraction(11101,100000)
    assert 730*theta**3==Fraction(998640484209730,10**15)<1<731*theta**3
    print("convexity tests, failures without excess, 730 threshold",tests,wrong,730*theta**3)


def cover(rng):
    # A primary cover of projected modulus n, central modulus m and a C2 factor.
    checked=failed=offset_fails=0
    for p,l in [(3,1),(3,2),(5,1),(5,2),(7,1),(7,2)]:
        m=p**l
        n=m*p

        def draw():
            return rng.randrange(n),rng.randrange(n),rng.randrange(m),rng.randrange(2)

        def inv(a):
            return (-a[0])%n,(-a[1])%n,(-a[2])%m,a[3]

        def prod(a,b):
            return ((a[0]+b[0])%n,(a[1]+b[1])%n,
                    (a[2]+b[2]+a[0]*b[1]-a[1]*b[0])%m,(a[3]+b[3])%2)

        def read(x,y):
            q=((x[0]+y[0])%n,(x[1]+y[1])%n,(x[3]+y[3])%2)
            r=((x[0]-y[0])%n,(x[1]-y[1])%n,x[3])
            return q,r,2*(x[2]+y[2])%m

        for _ in range(800):
            A,B,g=draw(),draw(),draw()
            if p==3:
                A,B,g=(x[:3]+(0,) for x in (A,B,g))
            C=inv(prod(A,B))
            sums=[]
            endpoints=[]
            for a,b,c in [(A,B,C),(B,C,A),(C,A,B)]:
                x,y=a,inv(b)
                h=g if not sums else (prod(prod(inv(a),prev),a))
                prev=h
                q,r,z=read(x,y)
                X,Y=prod(x,h),prod(y,inv(h))
                Q,R,Z=read(X,Y)
                assert q==Q
                assert R==((r[0]+2*h[0])%n,(r[1]+2*h[1])%n,(r[2]+h[3])%2)
                assert Z==(z+r[0]*R[1]-r[1]*R[0])%m
                sums.append((x[2]+y[2])%m)
                endpoints.append((X,inv(Y),prod(Y,inv(X))))
                checked+=1
            assert sum(sums)%m==0
            if p==3:
                offset_fails+=len({s%3 for s in sums})!=1
                offset=A[1]*B[0]-A[0]*B[1]
                assert sums[0]%3==(sums[1]+offset)%3==(sums[2]-offset)%3
                e,f,_=endpoints
                mismatch=(e[1],e[2],e[0])!=f
                assert mismatch==(prod(g,prod(g,g))!=(0,0,0,0))
                failed+=mismatch
    assert failed and offset_fails
    print("crossed endpoint laws, noncoincident ternary examples, omitted offset errors",checked,failed,offset_fails)


def common_shifts():
    cases=bad=0
    for D in (5,9,25,35,45):
        for h in range(1,D):
            if gcd(h,D)!=1:
                continue
            for m in (2,4,6,9,10,14):
                cnt=[0]*m
                for a,b in product(range(m),repeat=2):
                    cnt[(a*h+b*D)%m]+=1
                assert set(cnt)=={m}
                bad+=len({a*h%m for a in range(m)})<m
                cases+=1
    assert bad
    print("augmented primitive laws, failures without padding",cases,bad)


if __name__=="__main__":
    scalar()
    cover(Random(11571160))
    common_shifts()
