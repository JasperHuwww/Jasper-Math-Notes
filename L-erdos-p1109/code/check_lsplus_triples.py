"""Finite CRT, Fejer and exponent checks for lsplus-triples.md.

No imports beyond the standard library. The exact exponent checks include
all extreme points of the linear program for positive G at delta = 0.
The complex exponential checks use floating point arithmetic.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, pi, prod
from cmath import exp


def crt(residues, moduli):
    r, m = 0, 1
    for s, n in zip(residues, moduli):
        g = gcd(m, n)
        if (s-r) % g:
            return None
        w = (s-r)//g * pow(m//g, -1, n//g) % (n//g)
        r, m = r+m*w, m*(n//g)
    return r, m


def crt_checks():
    counts = Counter()
    for b in product(range(2, 9), repeat=3):
        m = [v*v for v in b]
        for h, g in combinations(range(1, 10), 2):
            gaps = (h, g, g-h)
            gs = [gcd(i, j) for i, j in combinations(m, 2)]
            found = crt((0, -h, -g), m)
            assert bool(found) == all(gap % divisor == 0 for gap, divisor in zip(gaps, gs))
            counts["crt"] += 1
            if not found:
                continue
            k, big = found
            assert big == lcm(*m) and big*prod(gs) >= prod(m)
            assert k % m[0] == (k+h) % m[1] == (k+g) % m[2] == 0
            counts["compatible"] += 1
            if max(gs) > 1:
                counts["noncoprime"] += 1
            for d in (3, 5, 11, 13):
                if gcd(d, big) > 1:
                    continue
                n = (k*d*d) % big
                assert all((n+offset*d*d) % mod == 0 for offset, mod in zip((0, h, g), m))
                counts["triple"] += 1
            for f, q in product((1, 3), (1, 2, 5)):
                a = round(F(2*f*q*k, big))
                w = 2*f*q*k-a*big
                u, rem = divmod(w, m[0])
                assert rem == 0 and abs(w)*2 <= big
                left, right = m[0]*u+2*f*q*h, m[0]*u+2*f*q*g
                assert left % m[1] == right % m[2] == 0
                if 2*f*q*g < m[0]:
                    assert left and right
                counts["inverse_numerator"] += 1
    return counts


def analytic_checks():
    counts = Counter()
    for k, m in ((5, 161), (11, 189), (7, 45), (9, 15), (103, 10609)):
        for size in (10, 20, 50, 100):
            for j in (2, 3, 5, 7, 11):
                e = lambda r: exp(2j*pi*(r % m)/m)
                points = list(range(size, 2*size))
                r = [k*d*d % m for d in points]
                kernel = [abs(sum(e(f*v) for f in range(1, j+1)))**2 for v in r]
                assert all(val*4 >= j*j-1e-8 for val, v in zip(kernel, r)
                           if 8*j*min(v, m-v) <= m)
                expanded = j*size
                for f in range(1, j):
                    s = sum(e(f*v) for v in r)
                    expanded += 2*(j-f)*s.real
                    differenced = size + 2*sum(
                        sum(e(f*k*(2*d*h+h*h)) for d in range(size, 2*size-h)).real
                        for h in range(1, size))
                    assert abs(abs(s)**2-differenced) < 1e-7
                    counts["weyl"] += 1
                assert abs(sum(kernel)-expanded) < 1e-7
                counts["fejer"] += 1
    return counts


def vertices(planes):
    # Intersect triples of planes a*rho + b*t + c*z + d = 0.
    ans = set()
    for subset in combinations(planes, 3):
        mat = [list(map(F, (a, b, c, -d))) for a, b, c, d in subset]
        for j in range(3):
            pivot = next((i for i in range(j, 3) if mat[i][j]), None)
            if pivot is None:
                break
            mat[j], mat[pivot] = mat[pivot], mat[j]
            mat[j] = [v/mat[j][j] for v in mat[j]]
            for i in range(3):
                if i != j:
                    mat[i] = [v-mat[i][j]*w for v, w in zip(mat[i], mat[j])]
        else:
            pt = tuple(row[3] for row in mat)
            if all(a*pt[0]+b*pt[1]+c*pt[2]+d >= 0 for a,b,c,d in planes):
                ans.add(pt)
    return sorted(ans)


def exponent_checks():
    p = lambda n: F(n, 1000)
    assert 1+2*p(398)-3*p(599) == -p(1)
    assert 1+p(401)-p(204)-2*p(599) == -p(1)
    assert 6*p(198)-3*p(4) == p(1176)
    assert 6*p(204)-2*p(398)+p(56)-2*p(198) == p(88)
    main = 2*p(4)+3*p(204)+p(401)-p(28)
    major = 2*p(4)+p(204)+p(88)+p(28)+p(56)+p(401)
    assert (main, major) == (p(993), p(785))
    assert max(main, major)-p(198)-2*p(398) == -p(1)
    planes = [(5,0,0,-2), (-22,0,0,9), (0,1,0,0),
              (2,-1,1,-1), (3,-1,-1,-1), (1,2,3,-1)]
    active = []
    pts = vertices(planes)
    for rho, t, z in pts:
        x = rho - t
        v = 3*z+rho+2*t-1
        assert v >= 0 and 6*z-3*t-1 > v and x > 2*v and 2*z > 3*v+t
        for extra in (0, 4*z-2*x+2*v):
            lhs = 2*t+z+2*v+extra+x-v
            assert lhs <= 1-t
            if lhs == 1-t:
                active.append((rho, t, z, v))
    assert active == [(F(9,22), F(0), F(5,22), F(1,11))]
    return {"vertices": len(pts), "active": tuple(map(str, active[0]))}


if __name__ == "__main__":
    for check in (crt_checks, analytic_checks, exponent_checks):
        print(dict(check()))

