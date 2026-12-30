"""Exact finite tests for weighted supports and the shared slicing law."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import gcd
from cmath import exp, pi


def affine_test(rng):
    tests = fail = 0
    for m in (5, 7, 11, 25):
        w = [exp(2j*pi*i/m) for i in range(m)]
        for _ in range(80):
            x = [rng.randrange(3) for y in range(m)]
            g = [F(1) if i == 1 else -F(1,3) if i == 2 else F(0) for i in x]
            u,v = [[rng.randrange(2) for j in range(m)] for b in range(2)]
            H = [sum(u[y]*v[(-y-z)%m] for y in range(m)) for z in range(m)]
            true = sum(g[i]*H[i] for i in range(m))/(m*m)
            unconditioned = max(F(0),sum(g)/m)
            fail += true > unconditioned
            eps = F(rng.randrange(2, 8), 50)
            freq = [k for k in range(m) if abs(sum(g[j]*w[k*j % m] for j in range(m))/m) > float(eps)]
            h = gcd(m,*freq)
            q = m//h
            proj = [sum(g[(i+q*j)%m] for j in range(h))/h for i in range(m)]
            assert true <= eps+sum(max(0,t) for t in proj)/m
            tests += 1
    print("triple truncation, failures with only the overall mean",tests,fail)


def one_slice():
    # A perfect matching on two exceptional cells. Either column is independent.
    # An adaptive choice of the second coordinate can destroy both cross tests.
    X = [[1,0],[0,1]]
    assert all(X[0][j]*X[1][j]==0 for j in range(2))
    assert X[0][0]*X[1][1] == 1
    print("adaptive representatives fail on a two-cell matching")


def allocation(rng):
    tests = 0
    for n in (3,5,7,9,15):
        for _ in range(150):
            l = rng.randint(2,7)
            # M,N are symmetric regular non-normalized cycle walks.
            rows = range(n)
            cols = range(l)
            cells = list(product(rows,cols))
            f = {a:rng.randrange(2) for a in cells}
            m1 = {(i,j):sum(f[(i+s)%n,j] for s in (-1,1)) for i,j in cells}
            n1 = {(i,j):sum(f[i,(j+s)%l] for s in (-1,1)) for i,j in cells}
            z = {a:int(m1[a]<=n1[a]) for a in cells}
            X = {a:z[a]*f[a] for a in cells}
            Y = {a:(1-z[a])*f[a] for a in cells}
            W = {a:X[a]+(1-z[a])*(1-f[a]) for a in cells}
            T = {a:1-W[a] for a in cells}
            first = sum(X[i,j]*(X[(i+s)%n,j]+2*T[(i+s)%n,j])
                        for i,j in cells for s in (-1,1))
            second = sum(Y[i,j]*(Y[i,(j+s)%l]+2*W[i,(j+s)%l])
                         for i,j in cells for s in (-1,1))
            assert first+second <= 2*sum(min(m1[a],n1[a]) for a in cells)
            assert all(X[a]+T[a]<=1 and Y[a]<=T[a] for a in cells)
            tests += 1
    print("weighted split costs",tests)


def pressure():
    # Every mask on a small cyclic graph with three vertical copies per residue.
    # Cayley adjacency ensures uniform translates are admissible.
    n = 15
    masks = []
    for mask in product((0,1), repeat=n):
        if any(mask[i]*mask[(i+1)%n] for i in range(n)):
            continue
        T = [int(not any(mask[(i+j)%n] for j in (-1,0,1))) for i in range(n)]
        x,y = [[sum(row[i::5]) for i in range(5)] for row in (mask,T)]
        masks.append((sum(mask),sum(a*a for a in x),sum(a*b for a,b in zip(x,y)),sum(b*b for b in y)))
    a = F(max(t[0] for t in masks),n)
    L = F(max(t[1] for t in masks),45)
    prev, ratio = F(0),None
    for t in [F(i,30) for i in range(31)]:
        M = max((x+2*t*b+t*t*y)/45 for _,x,b,y in masks)
        assert prev <= M and max(L,t*t) <= M <= max(a,t*t)
        if t <= a:
            assert M == L
        if t*t >= a:
            assert M == t*t
        if ratio is not None:
            assert M/(t*t) <= ratio
        prev, ratio = M, M/(t*t) if t else None
    print("transitive toy masks, a, L",len(masks),a,L)


def coset():
    group = list(product(range(3),repeat=2))
    tested = 0
    for u,v in group[1:]:
        for c in range(3):
            B = [z for z in group if (z[0]*u+z[1]*v-c)%3 == 0]
            assert all(((-x[0]-y[0])%3,(-x[1]-y[1])%3) in B for x,y in product(B,repeat=2))
            tested += len(B)**2
    assert (1+4*1+4*1)%9==0 and (1+4*1+4*1)%27 != 0
    print("mod 9 coset completions",tested)


if __name__ == "__main__":
    rng = Random(11571169)
    affine_test(rng)
    one_slice()
    allocation(rng)
    pressure()
    coset()
