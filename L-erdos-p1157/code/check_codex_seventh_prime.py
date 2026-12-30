"""Finite checks for seventh-prime.md. Only the orbit test is numerical."""
from fractions import Fraction as Q
import cmath
from itertools import product
from random import Random

rng = Random(1157642)


def scalar():
    tangent = -4 * 2 * (1 - 2*Q(1,16))**3 - Q(3,2) + 6*Q(1,16)
    assert tangent == -Q(415,64)
    assert 12 - 4*tangent == Q(607,16)
    assert Q(5,56) + tangent/112 == Q(225,7168)
    assert -tangent * Q(5,28) == Q(2075,1792)
    assert (Q(17,4096)-Q(5,28*50)-Q(2075,1792*2500)
            == Q(83,716800) > Q(607,16)*Q(3,10**6))
    for j in range(1001):
        e = Q(j,1000)
        assert ((1-2*e)**4 - (1+3*e-6*e*e)/2
                >= Q(17,4096)+tangent*(e-Q(1,16)))


def heisenberg(p):
    pts = list(product(range(p),repeat=3))
    def mul(g,h):
        x,y,z = g
        a,b,c = h
        return ((x+a)%p,(y+b)%p,(z+c+x*b)%p)
    oi = {v:i for i,v in enumerate(pts)}
    return [[oi[mul(g,h)] for h in pts] for g in pts]


def square_test(mul, central):
    n = len(mul)
    G = range(n)
    F = [[rng.choice([-1,1]) for _ in G] for _ in G]
    k = len(central)
    cosets = sorted(set(tuple(sorted(mul[s][x] for s in central)) for x in G))
    def row_cor(f):
        mu = 0
        ux = 0
        for y in G:
            for z in G:
                t = [r[y]*r[z] for r in f]
                a = sum(sum(t[x] for x in c)**2 for c in cosets)
                b = sum(sum(t[x]*t[mul[s][x]] for x in G)**2 for s in central)
                assert 2*b <= n*n*k+n*a
                mu += a
                ux += b
        m2 = sum(sum(f[x][y]*f[w][y] for y in G)**2
                 for c in cosets for x in c for w in c)
        assert mu == m2
        return Q(mu,n**3*k),Q(ux,n**4*k)
    m1,u1 = row_cor(F)
    m2,u2 = row_cor(list(zip(*F)))
    joint = solo = 0
    for s in central:
        for t in central:
            rows = [[F[x][y]*F[mul[s][x]][mul[t][y]] for y in G] for x in G]
            c4 = sum(sum(i*j for i,j in zip(u,v))**2 for u in rows for v in rows)
            joint += c4
            if t==0:
                solo += c4
    u = Q(joint,k*k*n**4)
    assert Q(solo,k*n**4) == u1 and u<=min(u1,u2)
    assert 2-m1-m2<=4*(1-u)
    return 2*n*n


def orbit_test(p,shape):
    # Central K in UT_3(p). For nonzero central frequency j the corresponding
    # right factors have degree p. Test the larger whole coupled frequency.
    m = p*p
    V = range(p)
    root = cmath.exp(-2j*cmath.pi/p)
    W = [[root**(j*z) for z in V] for j in V]
    def make(i,axis):
        if shape==0:
            return [1 if z%2 else -1 for z in V]
        if shape==1:
            return [1 if (z*(1+(i+axis)%(p-1)))%p<p//2 else -1 for z in V]
        return [rng.choice([-1,1]) for z in V]
    def transform(v):
        return [sum(a*b for a,b in zip(r,v))/p for r in W]
    left = [transform(make(i,0)) for i in range(m)]
    right = [transform(make(i,1)) for i in range(m)]
    budget = [0.0]*p
    test = [0j]*p
    mass = [0.0]*p
    for i,ui in enumerate(left):
        for j,vj in enumerate(right):
            c = rng.choice([-1,1])
            f0 = [c*s*t for s,t in zip(ui,vj)]
            if shape==0:
                h = f0
            else:
                h = transform(make(i*m+j,2))
            for o in V:
                budget[o] += abs(f0[o])**2/m**2
                test[o] += h[o].conjugate()*f0[o]/m**2
                mass[o] += abs(h[o])**2/m**2
    for o in V:
        assert abs(budget[o]-sum(abs(v[o])**2 for v in left)
                   *sum(abs(w[o])**2 for w in right)/m**2)<1e-10
    assert sum(t**.5 for t in budget)<=1+1e-10
    assert sum(abs(t) for t in test)<=max(mass)**.5+1e-10
    return m*m


def run():
    scalar()
    pair_count = 0
    for p,boards in [(3,6),(5,1)]:
        T = heisenberg(p)
        for _ in range(boards):
            pair_count += square_test(T,range(p))
    print("moment comparisons",pair_count)
    print("orbit coset pairs",sum(orbit_test(p,s) for p in (3,5,7) for s in range(3)))
    # A sign character would invalidate the moment comparison.
    t = [1,-1]
    assert sum(t)==0 and sum(sum(t[x]*t[x^s] for x in range(2))**2 for s in range(2))==8
    print("1001 tangent tests and C2 negative control passed")


if __name__ == "__main__":
    run()
