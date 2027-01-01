"""Exact finite checks for pivot-loads and fractional-pivots. No asymptotic test."""

from fractions import Fraction as Q
from math import log
from random import Random
from collections import Counter

rng = Random(710614)
stats = Counter()


def prob(n, uniform=False):
    a = [1 if uniform else rng.randint(1, 7) for _ in range(n)]
    return [Q(t, sum(a)) for t in a]


def split(n, fine=False):
    p = {}
    for i in range(n):
        p.setdefault(rng.randrange(1 + n // 2), []).append(i)
    old = list(p.values())
    sub = {}
    for i, rows in enumerate(old):
        for x in rows:
            sub.setdefault((i, x if fine else rng.randrange(3)), []).append(x)
    return old, list(sub.values())


def norm1(v):
    return max(sum(max(0, t) for t in v), -sum(min(0, t) for t in v))


def check(mu, nu, rho, w, old, sub):
    X, Y, Z = range(len(mu)), range(len(nu)), range(len(rho))
    f = [[sum(rho[z]*w[z][x][y] for z in Z) for y in Y] for x in X]
    assert all(0 <= t <= 1 for row in f for t in row)
    av = lambda v, p: sum(a*b for a, b in zip(v, p))
    g = [[av(row, nu) for row in table] for table in w]
    L = max(1, max(max(row) for row in g))
    J = max([1]+[sum(mu[x]*w[z][x][y] for x in X) for z in Z for y in Y])
    d = av([av(row, nu) for row in f], mu)
    # Conditional means on the new classes, and the exact cut norm.
    mass = lambda S: sum(mu[x] for x in S)
    child = {x:S for S in sub for x in S}
    mean = lambda S, v: sum(mu[x]*v[x] for x in S)/mass(S)
    fp = [[mean(child[x], [row[y] for row in f]) for y in Y] for x in X]
    cut = max(norm1([nu[y]*sum(mu[x]*(f[x][y]-fp[x][y]) for x in X if (i>>x)&1)
                     for y in Y]) for i in range(1<<len(mu)))
    deficit = sum(mu[x]*nu[y]*max(0,d-fp[x][y]) for x in X for y in Y)
    assert deficit == sum(mu[x]*nu[y]*max(0,fp[x][y]-d) for x in X for y in Y)
    # Q before cutting, calculated on the actual coupled arms.
    q = A = B = B0 = C = lost = heavy = tangent = Q()
    entropy = 0.
    tau = rng.choice([Q(1,64), Q(1,3), Q(3,5)])
    for z in Z:
        arms = [(x,y,mu[x]*nu[y]*w[z][x][y]) for x in X for y in Y if w[z][x][y]]
        def crosses(l):
            return sum(p*r*f[x][t]*f[s][y] for x,y,p in l for s,t,r in l)
        q += rho[z]*crosses(arms)
        for R in old:
            r = mass(R)
            lam = mean(R,g[z])
            if not lam:
                continue
            assert all(set(child[x]) <= set(R) for x in R)
            active = set()
            for S in sub:
                if S[0] not in R:
                    continue
                t = mean(S,g[z])
                factor = rho[z]*mass(S)
                entropy += float(factor*t)*log(float(t/lam)) if t else 0
                tangent += factor*(t-lam)
                if t <= 2*lam:
                    active.update(S)
                else:
                    heavy += factor*t
                    stats['high children'] += 1
            if r < tau/len(old) or lam < tau:
                lost += rho[z]*r*lam
                continue
            zlist = [(x,y,p) for x,y,p in arms if x in active]
            keep = sum(p for x,y,p in zlist)
            lost += rho[z]*(r*lam-keep)
            scale = rho[z]/(lam*r)
            A += scale*keep**2
            C += scale*crosses(zlist)
            B += scale*sum(p*u*f[x][t] for x,y,p in zlist for s,t,u in zlist)
            U = {x:mu[x]*g[z][x] for x in active}
            V = [sum(mu[s]*w[z][s][t] for s in active)*nu[t] for t in Y]
            B0 += scale*sum(U[x]*V[t]*fp[x][t] for x in active for t in Y)
            stats['lists'] += 1
    assert tangent == 0
    assert entropy + 1e-10 >= float(heavy)*(log(2)-.5)
    assert lost <= 2*tau+heavy
    assert A >= d-2*lost
    assert 2*B <= A+C and C <= q*len(old)/tau**2
    assert abs(B-B0) <= cut*L*J*len(old)**2/tau**2
    assert B0 >= d*A-2*deficit
    assert d*A <= A/2+C/2+abs(B-B0)+2*deficit
    stats['phases'] += 1
    if d > Q(1,2):
        stats['above half'] += 1
        D = d-Q(1,2)
        if deficit > D/16:
            candidates = []
            for R in sub:
                if mass(R) < D/(64*len(sub)):
                    continue
                S = [y for y in Y if fp[R[0]][y]>d]
                if not S:
                    continue
                beta = sum(nu[y] for y in S)
                new = sum(nu[y]*fp[R[0]][y] for y in S)/beta-Q(1,2)
                if new >= D*(1+1/(32*beta)):
                    assert new**64*beta >= (D*Q(33,32))**64
                    candidates.append(R)
            assert candidates
            stats['restarts'] += 1
    return q


for i in range(130):
    a,b,c = rng.randint(2,6),rng.randint(2,5),rng.randint(1,5)
    mu,nu,rho = prob(a),prob(b),prob(c)
    w = [[[Q() for y in range(b)] for x in range(a)] for z in range(c)]
    for x in range(a):
        for y in range(b):
            parts = prob(c)
            h = rng.choice([0, Q(1,3), Q(2,3),1,1,1])
            z0 = rng.randrange(c)
            hard = rng.randrange(2)
            for z in range(c):
                w[z][x][y] = h*(int(z0==z) if hard else parts[z])/rho[z]
    check(mu,nu,rho,w,*split(a,i%2))
    stats['fractional laws'] += 1

for i in range(170):
    n = rng.randrange(2,8)
    a,b = rng.randint(2,n),rng.randint(2,n)
    mu,nu,rho = prob(a,True),prob(b,True),prob(n,True)
    p = rng.random()
    I,J = rng.sample(range(n),a),rng.sample(range(n),b)
    cells = [(x,y,(I[x]+J[y])%n) for x in range(a) for y in range(b) if rng.random()<p]
    w = [[[Q() for y in range(b)] for x in range(a)] for z in range(n)]
    for x,y,z in cells:
        w[z][x][y] = Q(n)
    q = check(mu,nu,rho,w,*split(a,i%2))
    shadow = {(x,y) for x,y,z in cells}
    Qz = sum(z==w0 and (x,t) in shadow and (s,y) in shadow
             for x,y,z in cells for s,t,w0 in cells)
    assert q*a*a*b*b == n*Qz
    stats['Latin laws'] += 1
    stats['ordered hits'] += Qz
print(sorted(stats.items()))
