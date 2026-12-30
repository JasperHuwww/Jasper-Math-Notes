"""Finite regressions for spectral progressions, product contractions and lifts."""
from cmath import exp, pi
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd, prod
from random import Random

rng = Random(1109)


def char(x):
    return exp(2j*pi*(float(x) % 1))


def near(z, w):
    assert abs(z-w) < 1e-8*(1+abs(z)+abs(w)), (z, w)


def curve_checks():
    repeated = 0
    for _ in range(500):
        g = rng.choice((1, 2, 3, 5))
        d = rng.sample(range(3, 22), 4)
        g *= gcd(*d)
        m = [x//gcd(*d) for x in d]
        ns = [rng.randrange(1, g*g*j*j) if g*j>1 else 0 for j in m]
        rows = sorted((Q(a, g*g*v*v), a, v) for a, v in zip(ns, m))
        if len(set(t[0] for t in rows)) < 4:
            continue
        a, b = [t[1] for t in rows], [t[2] for t in rows]
        h, u, w, v, z, k = (a[j]*b[i]**2-a[i]*b[j]**2 for i, j in combinations(range(4), 2))
        assert u*z-v*w == h*k
        x = Q(u*w*b[1]**2, b[0]**2)
        y = Q(u*w*h*prod(b[1:]), b[0]**3)
        assert y*y == x*(x-v*w)*(x-u*z)
        copies = [t for t in range(-g*g, g*g+1)
                  if all(0 <= i+t*j*j < g*g*j*j for i, j in zip(a, b))]
        assert len(copies) <= g*g
        repeated += 1
    print("elliptic identities", repeated, "including noncoprime bases")


def tensor_checks(A, p, q):
    assert all((u+v) % r**2 for u, v in product(A, repeat=2) for r in (p, q))
    m = len(A)
    def table(r):
        r2 = r*r
        R = {x % r2 for x in A}
        C = [0]+[sum(char(Q(-a*x, r2))-char(Q(a*x, r2)) for x in R)/r2
                 for a in range(1, r2)]
        near(sum(abs(x)**2 for x in C), 2*len(R)/r2)
        E = [[char(Q(a*x, r2)) for x in A] for a in range(r2)]
        F = [sum(row)/m for row in E]
        near(sum(z*z for z in F[1:]), -1)
        w = [z.imag/sum(t.imag**2 for t in F)**0.5 for z in F]
        g = [-1j*sum(E[a][i]*w[a] for a in range(1, r2)) for i in range(m)]
        assert all(abs(z.imag)<1e-8 for z in g)
        assert (sum(g)/m).real >= 1-1e-8
        return C, E, F, w, g
    cp, ep, fp, wp, gp = table(p)
    cq, eq, fq, wq, gq = table(q)
    col, row, cut = Counter(), Counter(), Counter()
    z = ct = err = gram = 0
    for i, j in product(range(1, p*p), range(1, q*q)):
        W = sum(x*y for x, y in zip(ep[i], eq[j]))/m
        col[j] += cp[i]*W
        row[i] += cq[j]*W
        z += W*W
        ct += cp[i]*cq[j]*W
        gram -= wp[i]*wq[j]*W.real
        if rng.randrange(3):
            cut[i] += cq[j]*W
        else:
            err += abs(W)**2
    near(z, 1)
    near(ct, 1)
    near(gram, sum(a*b for a, b in zip(gp, gq))/m)
    for i in row:
        near(row[i], fp[i])
    for j in col:
        near(col[j], fq[j])
    assert sum(abs(cut[i]-fp[i])**2 for i in row) <= err+1e-8


def progression_checks():
    for _ in range(120):
        n = rng.randrange(12, 72)
        A = {x for x in range(1, n+1) if rng.randrange(4) == 1} or {1}
        h = rng.randrange(2, n//2+1)
        q = rng.randrange(1, n//h+1)
        beta = Q(rng.randrange(1, 100), 100)
        g = Counter()
        mult = Counter()
        for x in A:
            for j in range(h):
                g[x+q*j] += char(-j*q*beta)/h
                mult[x+q*j] += 1
        assert sum(abs(x)**2 for x in g.values()) <= len(A)*max(mult.values())/h+1e-8
        for a in range(0, n, 3):
            alpha = Q(a, n)
            lhs = sum(c*char(i*alpha) for i, c in g.items())
            f = sum(char(i*alpha) for i in A)
            rhs = sum(char(j*q*(alpha-beta)) for j in range(h))*f/h
            near(lhs, rhs)
            if abs(q*(alpha-beta)-round(q*(alpha-beta))) <= Q(1, 8*h):
                assert 2*abs(lhs)**2 >= abs(f)**2-1e-8
    print("translated progression filters", 120)


def profile_checks():
    n = 0
    # Unit of exponents = u/60, squared magnitude exponent given by b2.
    for v in (1, 6, 9, 15):
        for a in range(v, 81):
            for c in range(241-3*a):
                for b2 in range(max(0, v+c-a), c+1):
                    for e in {v+c-b2, a}:
                        assert 0 <= 2*b2+e-c-v <= 240-3*v
                        n += 1
    print("profile endpoints", n)


if __name__ == "__main__":
    curve_checks()
    progression_checks()
    profile_checks()
    for p, q in [(3, 5), (3, 7), (5, 7), (7, 11)]:
        for _ in range(6):
            def signs(t):
                return {i if rng.randrange(2) else t*t-i for i in range(1, (t*t+1)//2)}
            P, Q0 = signs(p), signs(q)
            S = [i for i in range(1, 200) if i % p**2 in P and i % q**2 in Q0]
            tensor_checks(S[:18], p, q)
    print("signed product contractions and Gram checks", 24)

