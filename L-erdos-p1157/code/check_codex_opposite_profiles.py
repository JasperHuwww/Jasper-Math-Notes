"""Small numerical checks of profile singular estimates using Jacobi rotations."""
import itertools
import math
import random

rng = random.Random(879)
pos = range
tol = 2.e-6
counts = [0]*4


def sv(A):
    n,m = len(A),len(A[0])
    S = [[sum(x*y for x,y in zip(u,v))/(m*n) for v in A] for u in A]
    for _ in pos(100*n*n):
        value,i,j = max((abs(S[i][j]),i,j) for i in pos(n) for j in pos(i))
        if value < 1.e-14:
            break
        angle = math.atan2(2*S[i][j],S[i][i]-S[j][j])/2
        a,b = math.cos(angle),math.sin(angle)
        for k in pos(n):
            S[i][k],S[j][k] = a*S[i][k]+b*S[j][k],a*S[j][k]-b*S[i][k]
        for k in pos(n):
            S[k][i],S[k][j] = a*S[k][i]+b*S[k][j],a*S[k][j]-b*S[k][i]
    assert value < 1.e-14
    return sorted([math.sqrt(max(0,S[i][i])) for i in pos(n)],reverse=True)


def norm(x):
    return math.sqrt(sum(v*v for v in x))


def mat(f):
    return [[f(x,y) for y in I] for x in I]


def test():
    R,C,D = [mat(lambda i,j:rng.randrange(-4,5)/4) for _ in pos(3)]
    A = {(p,b,(p+b)%n) for p,b in itertools.product(I,repeat=2) if rng.random()<.78}
    T = {(b,t):p for p,b,t in A}
    N = {(t,b):p for p,b,t in A}
    u = {(p,b,t,z):rng.choice([-1,1]) for p,b,t in A for z in I}
    v = {(x,s,z,b):rng.choice([-1,1]) for x,s,z in A for b in I}
    J = [[C[x][t]*D[s][t] for x,s in itertools.product(I,repeat=2)] for t in I]
    rho,jota,g,d = map(sv,[R,J,C,D])
    total = bound = 0
    for z in I:
        Q = mat(lambda t,s:C[N[z,s]][t]*D[s][t] if (z,s) in N else 0)
        sigma = sv(Q)
        cost = sum(x*y for x,y in zip(rho,sigma))
        bound += cost/n
        for b in I:
            val = sum(R[p][s]*Q[t][s]*u[p,b,t,z]*v[x,s,z,b]
                      for t in I if (b,t) in T for p in [T[b,t]]
                      for s in I if (z,s) in N for x in [N[z,s]])/n**2
            assert abs(val)<=cost+tol
            total += val/n**2
            counts[0] += 1
    direct = sum(R[p][s]*C[x][t]*D[s][t]*u[p,b,t,z]*v[x,s,z,b]
                 for p,b,t in A for x,s,z in A)/n**4
    assert abs(total-direct)<1.e-10
    counts[1] += 1
    for k in pos(n+1):
        assert bound <= norm(rho[:k])*norm(jota[:k])+norm(rho)*norm(jota[k:])+tol
        counts[2] += 1
        for l in pos(n+1):
            assert norm(jota[k*l:])<=norm(g[k:])+norm(d[l:])+tol
            counts[3] += 1


for n in pos(2,10):
    I = pos(n)
    for _ in pos(15):
        test()
print("conditionings, direct integrals, head bounds, product tails", *counts)
