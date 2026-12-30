"""Finite checks for the absolute Fourier cube and deletion penalties."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt
from random import Random

SEED = 11571168
CSTAR = .75-4/pi**3-sqrt(2)*(.25-2/pi**2)**1.5
TOL = 1e-10


def transform(n):
    w = [exp(-2j*pi*i/n)/n for i in range(n)]
    mat = [[w[i*j % n] for i in range(n)] for j in range(n)]

    def fourier(g):
        return [sum(x*y for x,y in zip(row,g)) for row in mat]
    return fourier


def bound_constants():
    # Bound pi via Machin's identity with alternating series remainders.
    def arctan(q):
        s = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(10))
        return s, s+F(1,21*q**21)

    x, y = arctan(5), arctan(239)
    a, b = 16*x[0]-4*y[1], 16*x[1]-4*y[0]
    assert F(314159,100000) < a < b < F(314160,100000)
    lo = F(3,4)-4/a**3-F(6064,10000)
    hi = F(3,4)-4/b**3-F(6065,10000)
    assert lo > 0 and lo*lo > 2*(F(1,4)-2/b**2)**3
    assert hi > 0 and hi*hi < 2*(F(1,4)-2/a**2)**3
    print("rational enclosure 0.6064 < c* < 0.6065", CSTAR)


def fourier_inequalities():
    tested = cosets = 0
    for n in range(1, 16, 2):
        ft = transform(n)
        for mask in product((0,1), repeat=n):
            h = sum(mask)/n
            m = min(h, 1-h)
            a = list(map(abs, ft(mask)))
            assert max(a[1:] or [0]) < min(m, 1/3, sqrt(pi**-2+(h-.5)**2))+TOL
            z = sum(x**3 for x in a)
            assert z <= min(h*h, h-CSTAR*m, (h*h+h-2*m/3)/2)+TOL
            filled = [i for i,t in enumerate(mask) if t]
            if filled:
                root = filled[0]
                is_coset = all(mask[(i+j-root) % n] for i in filled for j in filled)
                assert is_coset == (abs(z-h*h) < TOL)
                cosets += is_coset
            tested += 1
    print("all cyclic odd subsets through order 15, nonempty equality cosets", tested, cosets)


def conditional(rng):
    tests = wrong = strict = 0
    for n in (3, 5, 9, 15, 21, 27):
        ft = transform(n)
        for _ in range(80):
            d = rng.randrange(n)
            # Survival at each source point may depend on the unused translate b.
            v = [[rng.randrange(2) for i in range(n)] for b in range(n)]
            u = [sum(v[(y-d*i) % n][i] for i in range(n))/n for y in range(n)]
            left = ft(u)
            rows = [ft(row) for row in v]
            right = [ft([row[d*k % n] for row in rows])[k] for k in range(n)]
            assert max(abs(a-b) for a,b in zip(left,right)) < TOL
            a = sum(abs(x)**3 for x in left)
            b = sum(abs(x)**3 for row in rows for x in row)/n
            assert a <= b+TOL
            strict += a < b-TOL
            naive = [sum(row[d*k % n] for row in rows)/n for k in range(n)]
            wrong += sum(abs(t)**3 for t in naive) > b+TOL
            tests += 1
    assert wrong and strict
    print("conditional Fourier identities, strict cubes, missing phase failures",
          tests, strict, wrong)


def triple(rng):
    total = wrong = 0
    for n in (3,5,7,9,15,27):
        ft = transform(n)
        for _ in range(150):
            g,h,k = [[rng.randrange(2) for i in range(n)] for a in range(3)]
            s = rng.randrange(n)
            t = sum(g[x]*h[y]*k[(s-pow(4,-1,n)*x-y) % n]
                    for x,y in product(range(n),repeat=2))
            f = [sum(abs(a)**3 for a in ft(mask)) for mask in (g,h,k)]
            assert t/n**2 <= sum(f)/3+TOL
            wrong += t*n > sum(g)*sum(h)*sum(k)
            total += 1
    print("affine triple probabilities, independent-product upper failures", total, wrong)


def remove(rng):
    tested = 0
    for n in range(2, 20):
        for _ in range(120):
            p = [rng.randrange(30) for i in range(n)]
            edges = [(i,j) for i in range(n) for j in range(i) if rng.randrange(3) == 1]
            bad = {min((i,j), key=lambda x:(p[x],x)) for i,j in edges}
            assert all(i in bad or j in bad for i,j in edges)
            assert sum(p[i]**2 for i in bad) <= sum(p[i]*p[j] for i,j in edges)
            assert sum(p[i] for i in bad)**2 <= n*sum(p[i]*p[j] for i,j in edges)
            tested += 1
    print("exact deletion tests", tested)


def envelope():
    count = 0
    grid = [F(i,12) for i in range(13)]
    for x,w,a,c in product(grid,repeat=4):
        if x > w:
            continue
        val = (x+c*(1-w))**2
        assert val <= x+c*c*(1-w)
        assert val <= (x+a*(1-w))**2+2*max(0,c-a)*(1-w)
        count += 1
    print("exact allocation tests", count)


if __name__ == "__main__":
    rng = Random(SEED)
    bound_constants()
    fourier_inequalities()
    conditional(rng)
    triple(rng)
    remove(rng)
    envelope()
