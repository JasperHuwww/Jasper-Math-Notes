"""Parity and weighted cubic crossing checks, using integer coordinates."""
from fractions import Fraction as F
from itertools import combinations as choose
from random import Random


def side(a, b, p):
    return (b[0]-a[0])*(p[1]-a[1]) - (p[0]-a[0])*(b[1]-a[1])


def cross(a, b, p, q):
    return side(a,b,p)*side(a,b,q) < 0 and side(p,q,a)*side(p,q,b) < 0


def geometry(seed=31085, trials=160):
    rng = Random(seed)
    parities, essential = 0, 0
    for i in range(trials):
        nr, nc = rng.randrange(5, 10), rng.randrange(6, 12)
        if i % 8 == 0:
            nr, nc = 20, 32
        pts = []
        while len(pts) < nr + nc:
            p = rng.randrange(7000), rng.randrange(7000)
            if p not in pts and all(side(i,j,p) for i,j in choose(pts,2)):
                pts.append(p)
        rows, cols = range(nr), range(nr, nr+nc)
        counts = {}
        for a,b in choose(rows,2):
            for p,q in choose(cols,2):
                counts[a,b,p,q] = int(cross(pts[a],pts[p],pts[b],pts[q])) + int(
                    cross(pts[a],pts[q],pts[b],pts[p]))
        for R in choose(rows[:9],3):
            for C in choose(cols[:11],3):
                assert sum(counts[a,b,p,q] for a,b in choose(R,2)
                           for p,q in choose(C,2)) % 2 == 1
                parities += 1
        g = [rng.randrange(2, 6) for p in pts]
        m = {(a,p): rng.randrange(3, 10) for a in rows for p in cols}
        H, E, cost = 0, 0, 0
        for a in rows:
            for b in rows:
                u = {p: g[p]*m[a,p]*m[b,p] for p in cols}
                D = sum(u.values())
                weight = g[a]**2*g[b]**2
                H += weight * D**3
                if a == b:
                    E += weight*D**3
                    continue
                E += weight*(3*D*sum(x*x for x in u.values()) -
                             2*sum(x**3 for x in u.values()))
                X = 2*sum(u[p]*u[q] for p,q in choose(cols,2)
                          if counts[min(a,b),max(a,b),p,q])
                cost += weight * D * X
        assert H <= 3*E + 9*cost
        essential += H > 3*E
    assert essential
    print("odd K33 tests", parities, "cubic tests", trials, "nontrivial", essential)


def powers():
    for v in (F(1,3),F(16,45)):
        r, s = F(1,3)-3*v/4, 1-2*v
        u = F(1,8)
        assert r + max(s/2, s-u, 2*s-F(29,8)*u) - v <= -F(7,192)
        assert 2*r < 4*v-1 and s/2 > u
        target = 6*v + (3*v-1) - r
        errors = [1+2*v+2*r, 1+v+3*r+2*u, 1+2*v+r+max((r+v)/3,r)]
        assert target - max(errors) >= F(1,36)
        assert v + 2*(3*v-1) - 3*r >= F(1,12)
        print("powers", v, "target", target, "margin", target-max(errors))


if __name__ == "__main__":
    powers()
    geometry()
