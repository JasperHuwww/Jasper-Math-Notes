"""Arithmetic checks for the covariance, moment and counting steps of lift-covariance.md."""
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157655)


def mean(a):
    t = list(a)
    return sum(t, Q(0))/len(t)


def scalar():
    count = 0
    for b in range(1, 25):
        # Counts of ++, +-, -+, -- in one actual row fibre.
        for a in range(b+1):
            for c in range(b-a+1):
                for h in range(b-a-c+1):
                    u = Q(2*(a+c), b)-1
                    t = Q(2*(a+h), b)-1
                    d = abs(u-t)
                    cov = 1-Q(2*(c+h), b)-u*t
                    assert cov <= 1-d-u*t
                    assert u*t <= 1-d
                    assert (3+u*t)*d*d <= 4*d
                    e = (u*u+t*t-2*u*u*t*t)/4
                    cross = u*t*(2-u*u-t*t)/4
                    assert 1-(3+u*t)*d*d/4-u*t == 1-(u*u+t*t)/2-e+cross
                    count += 1
    return count


def sample(m, b):
    # Independent random signs with matching column means, unrelated within each fibre.
    I, W = range(m), range(b)
    rows = list(product(I, W))
    def signs():
        return [rng.choice((-1, 1)) for _ in W]
    F = [[signs() for v in W] for i in I]
    G = [[rng.sample(F[i][v], b) for v in W] for i in I]
    r = [[mean(F[i][v]) for v in W] for i in I]
    for i, v in rows:
        assert mean(G[i][v]) == r[i][v]
    def residual(F):
        return {(i, x): [F[i][v][x]-r[i][v] for v in W] for i, x in rows}
    f, g = residual(F), residual(G)
    a = [mean(q*q for q in row) for row in r]
    T = [mean(r[i][v]**2 for i in I) for v in W]
    tau = mean(a)
    assert mean(T) == tau
    cov = loss = l2 = Q(0)
    for v, w in product(W, repeat=2):
        C = mean(f[p][v]*f[p][w] for p in rows)
        D = mean(g[p][v]*g[p][w] for p in rows)
        U, V = T[v], T[w]
        J = mean((r[i][v]*r[i][w])**2 for i in I)
        L = 1-(U+V)/2
        e = Q(1, 4)*(U+V-2*J)
        assert 0 <= e <= Q(1, 4) and e <= L/2
        assert (L-e)**2 <= L*L-(Q(7, 4)-U-V)*e
        # The finite form retains the absolute correlation error.
        error = abs(mean(r[i][v]*r[i][w]*(r[i][v]**2+r[i][w]**2-2) for i in I))/4
        assert max(abs(C), abs(D)) <= L-e+error
        cov += C*D
        loss += (Q(7, 4)-U-V)*e
        l2 += L*L
    assert l2/(b*b) == 1-2*tau+tau*tau/2+mean(t*t for t in T)/2
    K2 = {(p,q): mean(f[p][v]*g[q][v] for v in W)**2 for p in rows for q in rows}
    assert mean(K2.values()) == cov/(b*b)
    for i,k in product(I,repeat=2):
        assert mean(K2[(i,x),(k,z)] for x,z in product(W,repeat=2)) <= (1-a[i])*(1-a[k])
    fourth = mean(a[i]*r[i][w]**2*T[w] for i,w in rows)
    assert fourth >= tau**3
    if tau >= Q(9,25):
        assert fourth >= tau**3 + Q(4,25)*(mean(t*t for t in T)-tau*tau)
    # Retain exact excess in T over 1-tau before using the limiting estimate.
    extra = mean((1-a[i])*r[i][w]**2*(1-tau-T[w]) for i,w in rows)
    cost = Q(1,2)*((Q(3,4)+tau)*mean(t*(1-t) for t in a)-tau*tau+fourth+extra)
    assert cost == loss/(b*b)
    return b*b, m*m, len(K2)


def budgets():
    # Exhaustive two-by-two profiles on a common rational grid for (5)-(7).
    grid = [Q(t,12) for t in range(13)]
    count = 0
    for a,b,c,d in product(grid, repeat=4):
        p0,p1 = (a+b)/2,(c+d)/2
        s0,s1 = (a+c)/2,(b+d)/2
        if p0 > (1-s0)*(1-a) or p0 > (1-s1)*(1-b):
            continue
        if p1 > (1-s0)*(1-c) or p1 > (1-s1)*(1-d):
            continue
        t = (p0+p1)/2
        assert t <= min((1-s0)**2, (1-s1)**2)
        assert t*t <= (1-t)*mean(x*(1-x) for x in (a,b,c,d))
        count += 1
    return count


if __name__ == "__main__":
    print("signed histograms", scalar())
    print("feasible budgets", budgets())
    samples = [sample(m, b) for m in (1, 2, 4, 6) for b in (1, 2, 4, 7) for _ in range(5)]
    print("arrays, covariance pairs, base pairs, full pairs", len(samples), *map(sum, zip(*samples)))
    v, t = Q(3,5), Q(37,100)
    assert v*v < t and 3*v**3/4 > Q(4,25)
    # Evaluate from the two separate terms before collecting coefficients.
    source = 1-2*t+(t*(1-v)+t*(1-t))/2
    W = t**3 + Q(4,25)*(t*(1-t)-t*t)
    loss = Q(1,2)*((Q(3,4)+t)*t*t/(1-t)-t*(1-v)+W)
    print("endpoint upper minus target", source-loss-t)
    assert source-loss-t == Q(-581,3600000)
