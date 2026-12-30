"""Small independent checks for three notes on crossed horizontal readings."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, pi
from cmath import exp
from random import Random

MODULI = (3, 5, 7, 9, 15, 25, 27, 45, 81)
SEED = 11571165


def charts(rng):
    readings = pairs = bad = shifted = lifted = 0
    for m in MODULI:
        def add(a, b):
            return tuple((x+y) % m for x, y in zip(a, b))

        def mul(t, a):
            return tuple((t*x) % m for x in a)

        def wedge(a, b):
            return a[0]*b[1]-a[1]*b[0]

        def prod(x, y):
            a, b = x[0], y[0]
            return add(a, b), (x[1]+y[1]+wedge(a, b)) % m

        def inv(x):
            return mul(-1, x[0]), -x[1] % m

        def sample():
            return (rng.randrange(m), rng.randrange(m)), rng.randrange(m)

        half = pow(2, -1, m)

        def align(d, x, y):
            q = add(x[0], y[0])
            r = add(x[0], mul(-1, y[0]))
            z = 2*(x[1]+y[1]) % m
            if d:
                t = mul(2*d-3, q)
                r, z = prod((t, 0), (r, z))
                r, z = mul(-half, r), half**2*z % m
            return q, r, z

        for _ in range(500):
            A, B, g = sample(), sample(), sample()
            C = inv(prod(A, B))
            (_, u), (_, v) = A, inv(B)
            r = add(A[0], B[0])
            z = [2*(u+v), half*(u-2*v), half*(v-2*u)]
            for d, (x, y) in enumerate(((A, inv(B)), (B, inv(C)), (C, inv(A)))):
                q, r0, z0 = align(d, x, y)
                assert r0 == r and z0 == z[d] % m
                q1, r1, z1 = align(d, prod(x, g), prod(y, inv(g)))
                assert q == q1 and (z1-z0-wedge(r0, r1)) % m == 0
                shifted += 1

        counts = [Counter() for _ in range(3)]
        n = gcd(m, 3)
        for u, v in product(range(m), repeat=2):
            c, a, b = z = (2*(u+v) % m, half*(u-2*v) % m, half*(v-2*u) % m)
            assert (c+4*a+4*b) % m == 0 and c % n == a % n == b % n
            bad += (4*c+a+b) % m != 0
            for cnt, pair in zip(counts, combinations(z, 2)):
                cnt[pair] += 1
            readings += 1
        for cnt in counts:
            assert len(cnt) == m*m//n and set(cnt.values()) == {n}
            pairs += len(cnt)

        # Check the exterior map after projection away from any extra radical.
        for _ in range(200):
            d, c = sample()
            L = [sample()[0] for i in range(2)]
            dx = rng.choice([x for x in range(m) if gcd(x, m) == 1])
            (r, z), delta = sample(), (dx, rng.randrange(m))
            s = add(r, delta)
            w = (z+wedge(r, s)) % m

            def project(x, y):
                a = add(mul(x[0], L[0]), mul(x[1], L[1]))
                return add(a, d), (c+wedge(d, a)+wedge(*L)*y) % m

            rx, zx = project(r, z)
            sx, wx = project(s, w)
            assert (wx-zx-wedge(rx, sx)) % m == 0
            # Keep d and the starting residue fixed and average over central translates.
            H = range(0, m, n)
            T = [rng.randrange(2) for i in range(m)]
            av = [sum(T[(zx+t+wedge(*L)*b) % m] for b in H) for t in H]
            assert sum(av) == len(H)*sum(T[(zx+t) % m] for t in H)
            assert len(H)*sum(a*a for a in av) >= sum(av)**2
            lifted += 1
    assert bad > 0
    print("horizontal transitions, triples, pair atoms, wrong coefficient failures, pullbacks",
          shifted, readings, pairs, bad, lifted)


def finite_graph():
    # Dimension one, then the nontrivial ternary field graph in dimension two.
    # Also test the two-centre graph on the horizontal line r=(a,0), m=9.
    for m, k, allowed, expected in ((3, 2, range(3), 6), (9, 1, range(9), 3)):
        rows = list(product(allowed, repeat=k))
        if k == 1:
            rows = [(x[0], 0) for x in rows]
        vertices = list(product(rows, range(m)))
        copies = [(r, x, y) for r, x in vertices for y in range(m) if (x-y) % 3 == 0]

        def independent_number(verts):
            # Maximum clique in the complement using integer bitsets.
            mask = [0]*len(verts)
            for i, (r, *labels) in enumerate(verts):
                for j, (s, *others) in enumerate(verts[:i]):
                    shift = r[0]*s[1]-r[1]*s[0]
                    if (all((a-b) % 3 == 0 for a,b in zip(r,s)) or
                        all((y-x-shift) % m != 0 for x,y in zip(labels,others))):
                        mask[i] |= 1 << j
                        mask[j] |= 1 << i
            best = 0

            def search(active, depth):
                nonlocal best
                best = max(best, depth)
                while active and depth+bin(active).count("1") > best:
                    j = active.bit_length()-1
                    active ^= 1 << j
                    search(active & mask[j], depth+1)
            search((1 << len(verts))-1, 0)
            return best
        if k == 2:
            a = independent_number(vertices)
            # Use a second computation on all subsets containing the origin.
            # After that pin only 16 vertices are allowed, by transitivity.
            possible = [(r,x) for r,x in vertices if x or r == (0,0)]
            possible.remove(((0,0),0))
            def valid(t):
                return all((y-x-r[0]*s[1]+r[1]*s[0]) % m or r==s
                           for (r,x),(s,y) in combinations(t,2))
            assert any(valid(t) for t in combinations(possible, a-1))
            assert not any(valid(t) for t in combinations(possible, a))
            assert a == expected and copies == [(r,x,x) for r,x in vertices]
            print("ternary dimension two independence", a, len(vertices))
        else:
            # At fixed residue and two distinct row classes all labels in the first
            # projections must be disjoint, and the same for the second projections.
            # Enumerate four assignments (one row class or unused) for each lift.
            H = list(range(3))
            options = [tuple(a.count(t) for t in H) for a in product(range(4), repeat=3)]
            left = max(sum(i*i for i in a) for a in options)
            right = max(sum(i*j for i,j in zip(a,b)) for a,b in product(options,repeat=2))
            assert left == right == 9
            assert len(copies) == 243 and len(copies) == expected*3*3*right
            print("mod 9 line, optimum at one residue across row classes", left, right)


def odd_transform(rng):
    tests = 0
    for m in MODULI:
        def phase(x):
            return abs(x)*(x/abs(x))**m if abs(x) else 0
        for _ in range(300):
            x = rng.random()*exp(2j*pi*rng.random())
            y = rng.random()*exp(2j*pi*rng.random())
            rho = exp(2j*pi*rng.randrange(m)/m)
            assert abs(phase(x)+phase(-x*rho)) < 1e-10
            assert abs(phase(x)-phase(y)) <= m*abs(x-y)+1e-10
            tests += 1
    assert abs(1+(-1)**4) == 2
    print("odd phase checks", tests)


def scalar():
    tests = 0
    for a in range(0, 51):
        lam = F(a, 200)
        for i in range(101):
            h = F(i, 100)
            b = min(h, 1-h)
            # Integrate the two threshold sets by midpoints of intervals of length 1/100.
            total = sum((h > t)+lam*(1-t <= h <= t)
                        for t in [F(2*j+1, 200) for j in range(50,100)])/50
            assert total == max(0, 2*h-1)+2*lam*b
            assert h*(1-h) == b/2+b*(F(1,2)-b)
            tests += 1
    print("rational scalar grid", tests)


if __name__ == "__main__":
    rng = Random(SEED)
    charts(rng)
    finite_graph()
    odd_transform(rng)
    scalar()
