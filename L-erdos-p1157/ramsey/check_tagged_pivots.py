"""Finite arithmetic for the three tags, offset pullback and wrap comparison."""
from collections import Counter
from cmath import exp, pi
from itertools import product
from math import gcd
from random import Random

MODULI = (3, 9, 15, 21, 27, 45)
SEED = 11571174


def wedge(x, y):
    return x[0]*y[1]-x[1]*y[0]


def add(x, y, t=1):
    return tuple(a+t*b for a,b in zip(x,y))


def mul(t, x):
    return tuple(t*a for a in x)


def tags(m):
    count = 0
    for n in (m, 3*m):
        seen = Counter()
        single = [Counter() for _ in range(3)]
        for i,j in product(range(3*n), repeat=2):
            c,a,b = (i+j)%(3*n), (i-2*j)%(3*n), (j-2*i)%(3*n)
            f = c % 3
            assert a%3 == b%3 == f
            u,v,w = ((c-f)//3+f)%n, ((a-f)//3)%n, ((b+2*f)//3-f)%n
            assert (u+v+w)%n == (i-j-u-2*v)%m == 0
            seen[f,u,v] += 1
            for cnt,q in zip(single,(c,a,b)):
                cnt[q,(i-j)%m] += 1
            count += 1
        assert set(seen.values()) == {3} and len(seen) == 3*n*n
        assert all(len(u) == 3*n*m and set(u.values()) == {3*n//m} for u in single)
    return count


def pullback(m, rng):
    half = pow(2,-1,m)
    def centres():
        a,b = rng.randrange(m),rng.randrange(m)
        return (2*(a+b)%m, half*(a-2*b)%m, half*(b-2*a)%m)

    def xy(n=m):
        return rng.randrange(n),rng.randrange(n)

    wrong = edges = 0
    for _ in range(600):
        n = 3*m
        u,v = xy(n),xy(n)
        w = mul(-1,add(u,v))
        i0,j0 = xy(n),xy(n)
        L = xy(),xy()
        beta = add(i0,j0,-1)
        def project(r):
            return add(mul(r[0], L[0]), L[1], r[1])
        i = add(i0,project(add(mul(2,u),v)))
        j = add(j0,project(add(u,v,-1)))
        r = add(u,v,2)
        assert add(i,j,-1) == add(beta,project(r))
        for t,(a,b) in zip((u,v,w),((1,1),(1,-2),(-2,1))):
            assert add(mul(a,i),j,b) == add(add(mul(a,i0),j0,b),project(t),3)
        z,base = centres(),centres()
        shifts = (-9*wedge(beta,project(u)), -9*half*wedge(beta,project(v)), 0)
        def new(d,x,y):
            return (base[d]+wedge(*L)*y+wedge(beta,project(x))+shifts[d])%m
        c,a,b = [new(d,r,y) for d,y in enumerate(z)]
        assert (c+4*a+4*b)%m == 0 and c%3 == a%3 == b%3
        wrong += (c+4*a+4*b-shifts[0]-4*shifts[1])%m != 0
        for d in range(3):
            s = xy()
            while gcd(m,*add(s,r,-1)) != 1:
                s = xy()
            y = (z[d]+wedge(r,s))%m
            val = new(d,s,y)
            assert (val-new(d,r,z[d])-wedge(add(beta,project(r)),add(beta,project(s))))%m == 0
            # Reconstruct the entire tag lookup from one projected state.
            recovered = add(add(beta,project(r)),project(r),-1)
            offset = new(d,r,z[d])-wedge(*L)*z[d]-wedge(recovered,project(r))
            assert (val-offset-wedge(*L)*y-wedge(recovered,project(s)))%m == 0
            edges += 1
    if m not in (3,9):
        assert wrong
    return edges,wrong


def carry_check(rng):
    tests = errors = 0
    for m,h in ((3,7),(3,9),(9,5),(15,8)):
        n,small = m*h,3*m
        for _ in range(32):
            d = 1+m*rng.randrange(1,7)
            f,g,l = [[rng.randrange(2) for _ in range(n)] for _ in range(3)]
            total = corrected = 0
            for u,v in product(range(small),repeat=2):
                w = (-u-v)%small
                carry = d*(u+v+w)
                assert carry%(d*small) == 0 and carry//(d*small) in (0,1,2)
                x0,y0 = d*u%n,d*v%n
                diff = [l[(-x0-y0+m*j+carry)%n]-l[(-x0-y0+m*j)%n] for j in range(h)]
                val = sum(f[(x0+m*i)%n]*g[(y0+m*j)%n]*diff[(-i-j)%h]
                          for i,j in product(range(h), repeat=2))
                freq = max(abs(sum(diff[t]*exp(2j*pi*t*k/h) for t in range(h))) for k in range(h))
                assert abs(val) <= h*freq + 1e-8
                errors += val != 0
                total += val
                corrected += sum(f[(d*u+m*i)%n]*g[(d*v+m*j)%n]*
                                 l[(d*w-m*i-m*j-carry)%n] for i,j in product(range(h),repeat=2))
                tests += 1
            base = sum(f[i]*g[j]*l[(-i-j)%n] for i,j in product(range(n),repeat=2))
            assert corrected*n*n == base*small*small*h*h
    assert errors
    return tests, errors


if __name__ == "__main__":
    rng = Random(SEED)
    print("lifts",sum(tags(m) for m in MODULI))
    results = [pullback(m,rng) for m in MODULI]
    print("edges, missing-correction failures",tuple(map(sum,zip(*results))))
    print("Fourier checks, nonzero carry effects",carry_check(rng))

