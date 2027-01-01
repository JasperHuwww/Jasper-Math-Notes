"""Numerical controls for approximate chart transport, using independent seeds."""
from cmath import exp
from collections import Counter
from itertools import product
from math import pi
from random import Random

rng = Random(843195)
out = Counter()


def avg(values):
    seq = list(values)
    return sum(seq) / len(seq)


def unit():
    return exp(2j*pi*rng.random())


def check_charts(n):
    rows = range(n)
    e = [exp(2j*pi*h/n) for h in rows]
    for _ in range(5):
        exponents = [rng.randrange(n) for x in rows]
        second = [rng.randrange(n) for y in rows]
        p, q = [unit() for x in rows], [unit() for y in rows]
        # Triple phases (a*chi(x), b*chi(y), (ab)^-1*conj(chi(z))).
        for x, u, z in product(rows, repeat=3):
            y, v = (z-x) % n, (z-u) % n
            i, j = exponents[x], second[y]
            # theta has frequency i-j and trivial gauge.  Use gauges
            # (p,q) at row x and (q,p) at column y.
            source = q[x]*e[i*v % n]
            target = (q[y]*e[j*u % n]).conjugate()
            C = (p[x]*q[x]*e[i*z % n]).conjugate()
            omega = p[x]*q[y].conjugate()
            multiplier = (C*omega*e[(i-j)*u % n]).conjugate()
            assert abs(source-multiplier*target) < 1.e-10
            out["ratio transports"] += 1
            if u == x:
                out["diagonal transports"] += 1
            wrong = C*(omega*e[(i-j)*u % n]).conjugate()
            out["wrong conjugation fails"] += abs(source-wrong*target) > 1.e-6
        for h in rows:
            a0, b0 = unit(), unit()
            c0 = (a0*b0).conjugate()
            phases = [[t*exp(1j*rng.uniform(-.1, .1)) for _ in rows]
                      for t in (a0, b0, c0)]
            phases[0][h] *= -1
            A, B, C = phases
            for x in rows:
                ys = [y for y in rows if rng.random() < .55]
                if len(ys)*4 < n:
                    continue
                residual = sum(abs(A[x]*B[y]*C[(x+y)%n]-1) for y in ys)/n
                err = avg(abs(t-b0) for t in B)+avg(abs(t-c0) for t in C)
                assert abs(A[x]-a0) <= 4*(residual+err)+1.e-12
                out["degree bounds"] += 1


def check_split(n, m):
    rows = range(n)
    tags = range(m)
    e = [exp(2j*pi*h/m) for h in tags]
    for _ in range(8):
        # Deliberately nonuniform labels, including collisions.
        t = [rng.choice((0, 0, rng.randrange(m))) for y in rows]
        f = [[rng.choice((-1, 1)) for y in rows] for x in rows]
        U, V, W = [[[unit() for i in tags] for x in rows] for _ in range(3)]
        lhs = avg(f[x][y]*U[x][p]*V[x][(t[y]-p)%m]*W[y][p]
                  for x, y, p in product(rows, rows, tags))
        upper = 0.
        for x, a in product(rows, repeat=2):
            A = [U[x][p]*U[a][p].conjugate() for p in tags]
            B = [V[x][p]*V[a][p].conjugate() for p in tags]
            coeff = [avg(A[p]*e[(-k*p)%m] for p in tags) *
                     avg(B[p]*e[(-k*p)%m] for p in tags) for k in tags]
            assert sum(map(abs, coeff)) <= 1+1.e-10
            vals = [avg(f[x][y]*f[a][y]*e[k*t[y]%m] for y in rows) for k in tags]
            real = avg(f[x][y]*f[a][y]*A[p]*B[(t[y]-p)%m] for y, p in product(rows, tags))
            assert abs(real-sum(c*v for c, v in zip(coeff, vals))) < 1.e-10
            upper += max(map(abs, vals))/n**2
            out["nonuniform convolutions"] += 1
        assert abs(lhs)**2 <= upper+1.e-10
        out["split inequalities"] += 1


if __name__ == "__main__":
    for n in (3, 5, 8, 11, 16):
        check_charts(n)
    for n, m in ((5, 3), (6, 8), (9, 17), (4, 37)):
        check_split(n, m)
    assert out["wrong conjugation fails"] > 0
    for key in sorted(out):
        print(key, out[key])
