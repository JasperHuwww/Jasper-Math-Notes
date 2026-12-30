"""Finite accounting checks for agreement-cover.md. No asymptotic tests."""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import decompose, dot, norm2, systems

TOL = 1.e-6


def zeros(n):
    return [[0.] * n for _ in range(n)]


def nuclear(a):
    eig, _, _ = decompose(a)
    return sum(sqrt(max(0., row[j])) for j, row in enumerate(eig))


def grid(n, edges, stat, rng):
    X = range(n)
    pairs = list(product(X, repeat=2))
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for i, b, t in edges:
        assert i not in P[b] and t not in T[b] and g[i][t] < 0
        P[b][i], T[b][t], g[i][t] = t, i, 1
    f = [[2*int(p in P[s])-1 for s in X] for p in X]
    h = [[2*int(z in T[s])-1 for s in X] for z in X]
    tri = {}
    mask = {}
    for b, s in pairs:
        tri[b,s] = [(a, r, t, c) for r, t in P[b].items()
                    if r in P[s] and t in T[s]
                    for a, c in [(T[s][t], P[s][r])]
                    if a not in P[b] and c not in T[b] and g[a][c] == -1]
        assert all(len(set(col)) == len(col) for col in zip(*tri[b,s]))
        mask[b,s] = {p: (int(p in P[s]), int(z in T[s])) for p,z in P[b].items()}
    L = zeros(n)
    marks = [rng.randrange(2) for _ in X]
    syms = [rng.randrange(2) for _ in X]
    direct = 0
    switches = {}
    for b,s in pairs:
        D = [p for p, (i,j) in mask[b,s].items() if i == j]
        C = [c for a,r,t,c in tri[b,s]]
        direct += sum(marks[p] for p in D)*sum(syms[c] for c in C)
        for p,c in product(D,C):
            L[p][c] += 1
        for first, second in product(tri[b,s],tri[s,b]):
            a,r,t,c = first
            k,i,u,w = second
            assert mask[b,s][i] == (1,0) and mask[s,b][a] == (0,1)
            key = b,s,first,i
            assert key not in switches
            switches[key] = s,b,second,a
            if g[i][c] != g[k][t]:
                assert g[i][c] == g[r][u] or g[k][t] == g[r][u]
                stat['switch_failures'] += 1
            stat['switches'] += 1
    rev = set(switches.values())
    assert len(rev) == len(switches)
    assert direct == sum(marks[p]*syms[c]*L[p][c] for p,c in pairs)
    for b,s in pairs:
        for tau,p in product(tri[b,s],P[b]):
            a,r,t,c = tau
            z = P[b][p]
            if mask[b,s][p] == (1,0) and (b,s,tau,p) not in switches:
                u = P[s][p]
                assert u not in T[b] or T[b][u] in P[s] or g[T[b][u]][z] == 1
                stat['unpaired_10'] += 1
            if mask[b,s][p] == (0,1) and (b,s,tau,p) not in rev:
                k = T[s][z]
                assert k not in P[b] or P[b][k] in T[s] or g[p][P[b][k]] == 1
                stat['unpaired_01'] += 1
    K, rows, coeff = decompose(g)
    order = sorted(X,key=lambda a: -K[a][a])
    for ell in sorted(set([1, (n+1)//2, n])):
        U = [[sum(rows[d][p]*coeff[d][c] for d in order[:ell])
              for c in X] for p in X]
        unorm = sqrt(norm2(U))
        tail = sqrt(max(0., K[order[ell]][order[ell]])) if ell < n else 0.
        assert abs(sum(U[p][c]*g[p][c] for p,c in pairs)-unorm**2) < TOL
        accum = Counter()
        lhs = 0.
        for b in X:
            R = zeros(n)
            for s in X:
                part = Counter()
                for tau,p in product(tri[b,s],P[b]):
                    a,r,t,c = tau
                    z = P[b][p]
                    i,j = mask[b,s][p]
                    u1,u2,g1,g2 = U[p][c], U[a][z], g[p][c], g[a][z]
                    R[p][s] += u1*g2/n
                    part[i,j,'left'] += u1*g2
                    part[i,j,'right'] += g1*u2
                    part[i,j,'middle'] += u1*u2
                    part[i,j,'diag'] += g1*u1
                    part[i,j,'sq'] += u1*u1
                    accum['V'] += (i+j-1)*u1*g2
                    accum['f'] += (2*i-1)*u1*g2
                    accum['h'] += (2*j-1)*u1*g2
                    if i == j:
                        accum['V_error'] += u1*((i+j-1)*g2-g1)
                        if i == 0:
                            accum['diff'] += (u1-u2)**2/2
                        accum['balance'] += (i+j-1)*(u1*u1+u2*u2)/2
                        accum['prod'] += (i+j-1)*u1*(g2-u2)
                        if i == 1:
                            accum['pos_diff'] += (u1-u2)**2/2
                    if (i,j) == (1,0):
                        accum['move'] += u1*g2-g1*u2
                        if (b,s,tau,p) not in switches:
                            accum['omitted'] += g1*u2
                        else:
                            _,_,(_,_,_,w),x = switches[b,s,tau,p]
                            assert (a,z) == (x,w)
                            accum['flip'] += (g1-g[switches[b,s,tau,p][2][0]][t])*u2
                    if (i,j) == (0,1) and (b,s,tau,p) not in rev:
                        accum['omitted'] -= u1*g2
                    stat['records'] += 1
                for i,j in product(range(2),repeat=2):
                    for left, right in [('left','middle'),('right','middle'),('diag','sq')]:
                        assert abs(part[i,j,left]-part[i,j,right]) <= sqrt(ell)*unorm*tail+TOL
                        stat['rectangular_bounds'] += 1
                lhs += sum((f[p][s]+h[z][s])*R[p][s]*n/2 for p,z in P[b].items())
            assert norm2(R) <= norm2(U)+TOL
            assert nuclear(R) <= sqrt(ell)*unorm+TOL
            stat['factorizations'] += 1
        assert abs(lhs-accum['V']) < TOL
        assert abs((accum['f']+accum['h'])/2-lhs) < TOL
        assert abs(accum['f']-lhs-sum(accum[t] for t in ('move','omitted','flip'))) < TOL
        assert abs(lhs-accum['V_error']-sum(L[p][c]*U[p][c]*g[p][c] for p,c in pairs)) < TOL
        assert abs(lhs-accum['diff']-accum['balance']-accum['prod']+accum['pos_diff']) < TOL
        stat['cuts'] += 1
    stat['boards'] += 1


if __name__ == '__main__':
    rng = Random(95933)
    stats = Counter()
    for n,E in systems():
        grid(n,E,stats,rng)
    print(dict(stats))
