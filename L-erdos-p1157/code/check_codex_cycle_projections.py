"""Finite integer and numerical tests of cycle-projections.md."""
from collections import Counter
from itertools import product
from math import pi, sqrt, cos, sin
from random import Random

stats = Counter()
rng = Random(1137)


def word_test(x):
    L = len(x)//2
    v = [(-1)**i*x[i]*(1-2*(x[i-1]==x[i]==x[(i+1)%(2*L)])) for i in range(2*L)]
    s = 0
    for i in range(2*L):
        flip = x[i]==x[i-1] and x[i-2]==x[(i+1)%(2*L)]
        assert flip == (v[i]!=v[i-1])
        s += int(flip)
    assert s%2==0
    U = v[::2]
    D = [(x[2*i]-x[2*i-1])//2 for i in range(L)]
    assert all(a*b == a*a for a,b in zip(D,U))
    assert sum(a!=b for a,b in zip(U,U[1:]+U[:1])) <= s
    if s <= 2:
        assert proj(U,1) >= 5/8-1e-10
        mu = sum(a*a for a in D)/L
        assert sqrt(proj(D,1))+1e-10 >= mu*sqrt(5/8)-sqrt((mu-mu*mu)*3/8)
        stats["two or fewer changes"] += 1
    stats["cyclic words"] += 1
    return s


def proj(D,d):
    L = len(D)
    return sum(abs(sum(t*complex(cos(2*pi*j*h/L),sin(2*pi*j*h/L))
                        for j,t in enumerate(D)))**2
                for h in {a%L for a in range(-d,d+1)})/(L*L)


def smooth():
    for L in range(2,70):
        for r in range(1,L//2+1):
            K2 = [r*r]+[(sin(pi*h*r/L)**2/(r*sin(pi*h/L)**2))**2 for h in range(1,L)]
            assert abs(sum(K2)/L-(2*r*r+1)/(3*r)) < 1e-9
            assert abs(sum(4*sin(pi*h/L)**2*t for h,t in enumerate(K2))/L-2/r)<1e-9
            assert sum(min(h,L-h)*t for h,t in enumerate(K2))/sum(K2)<=L*sqrt(3)/(4*r)
            U = [rng.choice((-1,1)) for _ in range(L)]
            V = [sum(t*U[i-h] for h,t in enumerate(K2))/sum(K2) for i in range(L)]
            s = sum(a!=b for a,b in zip(U,U[1:]+U[:1]))
            assert sum(abs(a-b) for a,b in zip(U,V))/L<=s*sqrt(3)/(2*r)+1e-10
            assert abs(proj(V,2*r-2)-sum(a*a for a in V)/L)<1e-9
            stats["kernels"] += 1


def pair_test(n):
    m = range(n)
    rows = [rng.sample(list(m),n) for _ in range(3)]
    def f(i,j):
        return table[rows[0][i],rows[1][j]]
    def symbol(i,j):
        return rows[2][(rows[0][i]+rows[1][j])%n]
    c = {(x,symbol(x,y)):y for x,y in product(m,repeat=2)}
    for _ in range(12):
        table = {p:rng.choice((-1,1)) for p in product(m,repeat=2)}
        switches = angles = hits = 0
        S = [Counter() for _ in range(3)]
        for x,y in product(m,repeat=2):
            for i,a in enumerate((x,y,symbol(x,y))):
                S[i][a] += f(x,y)
        for x,t in product(m,repeat=2):
            if x==t:
                continue
            left = set(m)
            while left:
                y = min(left)
                X = []
                while y in left:
                    left.remove(y)
                    X += [f(t,y),f(x,y)]
                    y = c[t,symbol(x,y)]
                switches += word_test(X[1:]+X[:1])
            for y in m:
                z = symbol(x,y)
                w = symbol(t,y)
                v = c[t,z]
                a = f(x,y)
                if a==f(t,y) and f(x,c[x,w])==f(t,v):
                    angles += 1
                    hits += a == f(t,v)
                if a==f(t,v) and f(x,v)==f(t,y):
                    angles += 1
                    hits += a == f(t,y)
        sx,sy,sz = (sum(x*x for x in A.values()) for A in S)
        assert switches == angles == 2*n*n + 2*hits - sx - (sy+sz)//2
        stats["tables"] += 1


if __name__ == "__main__":
    for length in range(2,9):
        for X in product((-1,1), repeat=2*length):
            word_test(X)
    for n in range(2,15):
        pair_test(n)
    smooth()
    assert (8-sqrt(2))/(3-1/sqrt(2))<2.873
    print(dict(stats))
