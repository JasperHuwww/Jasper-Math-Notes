"""Arithmetic and finite posterior identities for noisy-anchors.md."""
from fractions import Fraction as F
from itertools import product
from math import log, sqrt
from random import Random


def chords(a, b):
    loss = slope = 0
    for j in range(8):
        x = a+(1-a)*j/8
        y = x+(1-a)/8
        nxt = ((y-a)*(y+b)/(1+y)-(x-a)*(x+b)/(1+x))/(y-x)
        assert nxt >= slope
        loss += (nxt-slope)*(1-x)**2
        slope = nxt
    return loss


a, b = F(3, 40), F(27, 40)
L = F(449, 1000)
bound = a*b+chords(a, b)/2+chords(b, a)
assert bound == F(7775581754078185991607948476693,
                  17321911408688719578527344640000)
assert bound < L
for nu, delta in [(F(0), F(1, 234)), (F(1, 128), F(1, 240))]:
    assert delta*2 < F(1, 2)-nu
    assert delta*(1-L)**2 < (F(1, 2)-nu)*(F(1, 2)-L)**2
print("Exact chord and exponent comparisons passed", float(bound))


def kl(x, y):
    return sum((1+s*x)/2*log((1+s*x)/(1+s*y)) for s in (-1, 1))


def near(x, y):
    assert abs(x-y) < 1e-10, (x, y)


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))/len(u)


def ave(w, vectors):
    return [sum(t*u for t, u in zip(w, col)) for col in zip(*vectors)]


def info(P):
    x = [sum(row) for row in P]
    y = [sum(col) for col in zip(*P)]
    return sum(q*log(q/(x[i]*y[j])) for i, row in enumerate(P)
               for j, q in enumerate(row) if q)


rng = Random(2319)
steps = branches = leaves = 0


def run(P, U, V, eps, target, depth):
    global steps, branches, leaves
    dim = len(U[0])
    x = [sum(row) for row in P]
    y = [sum(col) for col in zip(*P)]
    u = ave(x, U)
    v = ave(y, V)
    A, B = dot(u, u), dot(v, v)
    if depth == 0 or target <= 0:
        leaves += 1
        return info(P), 0.
    steps += 1
    cov = [[sum(m*(s[p]-u[p])*(s[q]-u[q]) for m, s in zip(x, U))
            for q in range(dim)] for p in range(dim)]
    hs2 = sum(t*t for row in cov for t in row)/dim**2
    cond = [ave([t/y[j] for t in col], U) if y[j] else u
            for j, col in enumerate(zip(*P))]
    J = sum(m*(dot(w, w)-A) for m, w in zip(y, cond))
    corr = sum(t*dot(w, z) for row, w in zip(P, U)
               for t, z in zip(row, V))
    assert corr <= sqrt(A*B)+sqrt(max(0, J*(1-B)))+1e-10
    charge = eps**2/(2*(1-eps**2))
    qkl = iuv = jump = end = gain = 0.
    for p in range(dim):
        qkl += sum(m*kl(eps*w[p], eps*u[p]) for m, w in zip(x, U))/dim
        iuv += sum(m*kl(eps*w[p], eps*u[p]) for m, w in zip(y, cond))/dim
        for sign in (-1, 1):
            branches += 1
            den = 1+sign*eps*u[p]
            prob = den/(2*dim)
            child = [[t*(1+sign*eps*s[p])/den for t in row]
                     for s, row in zip(U, P)]
            near(sum(map(sum, child)), 1)
            cu = ave([sum(row) for row in child], U)
            for k, val in enumerate(cu):
                near(val-u[k], sign*eps*cov[p][k]/den)
            jump += prob*(dot(cu, cu)-A)
            post, extra = run(child, U, V, eps, target-charge*(1-A), depth-1)
            end += prob*post
            gain += prob*extra
    assert jump >= eps**2*hs2-1e-10
    assert qkl <= charge*(1-A)+1e-10
    assert iuv >= eps**2*J/2-1e-10
    near(info(P), end+gain+iuv)
    return end, gain+iuv


for k in range(50):
    d = 2+k % 3
    vectors = list(product((-1, 1), repeat=d))
    U = rng.sample(vectors, 4)
    V = rng.sample(vectors, 4)
    P = [[rng.randrange(6) for _ in V] for _ in U]
    norm = sum(map(sum, P))
    run([[t/norm for t in row] for row in P], U, V, .15+.08*(k % 5),
        .01*(1+k % 9), 4)
print("Posterior steps, branches, terminal histories", steps, branches, leaves)

