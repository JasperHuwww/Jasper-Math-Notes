"""Finite seed, capacity, normalization and compact test estimates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


rng = Random(1157292)
stats = Counter()


def mean(xs):
    a = list(xs)
    return Q(sum(a), len(a))


def test(n):
    S = range(n)
    pairs = list(product(S,repeat=2))
    q = {(i,k):rng.choice([-1,1]) for i,k in pairs}
    B = {(y,z):int(rng.random()<.54) for y,z in pairs}
    b = [mean(B[y,z] for z in S) for y in S]
    b0 = Q(1,4)
    Y = [y for y in S if b[y]>=b0 and rng.random()<.75]
    C = Q(2,b0**2)
    # A local Latin chart at t,u. A seed row is indexed by j,
    # and each column i has its own eligible set of such rows.
    l = rng.sample(S,n)
    H = {(i,y): int(rng.random()<.66) for i,y in pairs}
    chi = {(i,k):q[i,k]*q[l[i],k] for i,k in pairs}
    direct = lower = 0
    for y in S:
        m = sum(H[i,y] for i in S)
        mk = [sum(H[i,y]*int(q[i,k]==q[l[i],k]==1) for i in S) for k in S]
        weighted = mean(B[y,z]*mk[(y+z)%n] for z in S)
        er = weighted-b[y]*m/4
        rho = mean(B[y,z]*mk[(y+z)%n]**2 for z in S)
        assert rho >= b[y]*m*m/16 + er*m/2
        direct += 16*rho - b[y]*m*m
        lower += 8*er*m
        stats['seed tangents'] += 1
    assert direct >= lower
    expanded = 0
    for i,o in pairs:
        U = [rng.choice([-1,1]) for _ in S]
        V = [rng.choice([-1,1]) for _ in S]
        Qio = {(y,z):chi[i,(y+z)%n]*chi[o,(y+z)%n] for y,z in pairs}
        for y in S:
            if H[i,y]*H[o,y]:
                expanded += mean(B[y,z]*(prod(1+q[j,(y+z)%n] for j in (i,o,l[i],l[o]))-1)
                                 for z in S)
        f = [sum(B[y,z]*U[y]/b[y] for y in Y)/Q(n) for z in S]
        h = [sum(B[y,z]*Qio[y,z]/b[y] for y in Y)/Q(n) for z in S]
        e = mean(abs(h[z]-V[z]*f[z]) for z in S)
        t = [sum(B[y,z] for y in Y)/Q(n) for z in S]
        assert sum(f)==sum(U[y] for y in Y)
        assert all(abs(f[z])*b0<=t[z] for z in S)
        Ts = []
        for y in S:
            a = mean(B[y,z]*V[z] for z in S)
            d = mean(B[y,z]*Qio[y,z] for z in S)
            cost = mean(B[y,z]*(1+Qio[y,z])*int(U[y]!=V[z]) for z in S)
            mismatch = mean(B[y,z]*int(Qio[y,z]!=U[y]*V[z]) for z in S)
            assert mismatch == (U[y]*a-d)/2+cost
            assert d-U[y]*a <= cost
            T = mean(B[y,z]*f[z]**2 for z in S)
            L = mean(B[y,z]*Qio[y,z]*f[z]*h[z] for z in S)
            Ts.append(T)
            penalty = C*(e+abs(d)+abs(a))
            assert abs(L-U[y]*T) <= penalty + C*cost
            testval = max(0,L-penalty)
            if U[y] < 0:
                assert testval <= C*cost
            else:
                assert T <= testval+2*penalty+C*cost
            stats['integrated test bounds'] += 1
            stats['positive conditional tests'] += int(testval>0)
        assert sum(Ts[y] for y in Y) == sum(t[z]*f[z]**2 for z in S)
        stats['normalizations'] += 1
    assert expanded == direct
    stats['marked tables'] += 1


for n in range(2,8):
    for _ in range(8):
        test(n)
print(dict(stats))
