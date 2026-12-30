"""Finite accounting for diffuse trilinear tests and group restrictions."""
from collections import Counter
from itertools import product, permutations
from math import prod, sinh, exp
from random import Random

rng = Random(1157514)
count = Counter()


def board(power, complete):
    # Characters on an elementary abelian group. Partitions given by bits.
    n = 2**power
    I = range(n)
    pairs = list(product(I,repeat=2))
    E = [(x,y,x^y) for x,y in pairs if complete or rng.randrange(5)]
    def dot(f,h):
        return sum(a*b for a,b in zip(f,h))
    def t(f,g,h):
        return sum(f[x]*g[y]*h[z] for x,y,z in E)
    def bes(seq,den):
        for _ in range(20):
            a = [rng.randrange(-5,6) for x in I]
            assert sum(dot(a,h)**2 for h in seq) <= n*den**2*dot(a,a)
            count["Bessel"] += 1
    # All n characters give an initial Bessel family.
    U,V,W = [],[],[]
    for i in I:
        u = [(-1)**(bin(i&x).count("1")) for x in I]
        v = [0]*n
        w = [0]*n
        for x,y,z in E:
            v[y] += u[x]*u[z]
        for x,y,z in E:
            w[z] += u[x]*v[y]
        assert t(u,u,u) == len(E)
        assert t(u,v,u) == dot(v,v)
        assert t(u,v,w) == dot(w,w)
        assert n*dot(v,v) >= len(E)**2
        assert n*dot(w,w) >= dot(v,v)**2
        count["responses"] += 1
        U.append(u)
        V.append(v)
        W.append(w)
    bes(U,1)
    bes(V,n)
    bes(W,n*n)
    for p in permutations(range(3)):
        u,v,w = [(U,V,W)[i] for i in p]
        d,e,bound = [(1,n,n*n)[i] for i in p]
        M = [[] for _ in I]
        for h in E:
            x,y,z = [h[i] for i in p]
            M[z].append((x,y))
        g = {(x,y):[a[x]*b[y] for a,b in zip(u,v)] for x,y in pairs}
        scale = n*(d*e)**2
        K = {(a,b):dot(g[a],g[b]) for a,b in product(pairs, repeat=2)}
        assert sum(z*z for z in K.values()) <= n**3*scale**2
        for same in (0,1):
            assert sum(z*z for (a,b),z in K.items()
                       if a[same] == b[same]) <= n*n*scale**2
        count["corner"] += 3
        data = [K[(x,y1),(x1,y)] for cells in M
                for (x,y),(x1,y1) in product(cells,repeat=2)]
        for k in (1,2,3):
            lhs = sum(z**k for z in data)
            rhs = sum(sum(prod(u[i][x]*v[i][y] for i in ii)
                          for x,y in cells)**2
                      for ii in product(I,repeat=k) for cells in M)
            assert lhs == rhs
            count["powers"] += 1
        assert sum(sinh(z/scale) for z in data)+1e-8 >= sum(data)/scale
        count["sinh"] += 1
        # The independent position bound, including missing moves.
        for x,y in pairs:
            xs = [a for cells in M for a,b in cells if b==y]
            ys = [b for cells in M for a,b in cells if a==x]
            assert len(set(product(xs,ys))) == len(xs)*len(ys)
            count["dominated"] += 1
        # Direct Gaussian characteristic formula, comparing two expansions.
        for q in (2,4,8):
            cells = rng.choices(pairs,k=q)
            perms = list(product((-1,1), repeat=q))
            lhs = exp(sum(K[a,a]/scale-1 for a in cells)/2)*sum(
                prod(sign)*exp(-sum(sum(sign[j]*g[a][i] for j,a in
                    enumerate(cells))**2 for i in I)/(2*scale))
                for sign in perms)
            terms = [sum(sign[i]*sign[j]*K[cells[i],cells[j]]/scale
                         for i in range(q) for j in range(i))
                     for sign in perms]
            rhs = exp(-q/2)*sum(prod(s)*exp(-z) for s,z in zip(perms,terms))
            assert abs(lhs-rhs)<1e-8
            if q>=4:
                assert abs(sum(prod(s)*(1-z) for s,z in zip(perms,terms)))<1e-8
            else:
                assert abs(-rhs/4-exp(-1)*sinh(K[tuple(cells)]/scale))<1e-9
            count["Gaussian"] += 1


def s3():
    G = list(permutations(range(3)))
    I = range(6)
    def sign(a):
        return (-1)**sum(G[a][i]<G[a][j] for i in range(3) for j in range(i))
    M = [[next(y for y in I if tuple(G[x][v] for v in G[y])==G[s])
          for x in I] for s in I]
    inv = [[row.index(y) for y in I] for row in M]
    def box(f):
        return sum(sum(f[x][y]*f[v][y] for y in I)**2 for x,v in product(I,repeat=2))
    for _ in range(64):
        f = [[rng.randrange(-1,2) for y in I] for x in I]
        Z = {}
        for s,t in product(I,repeat=2):
            h = [[f[x][y]*f[inv[t][y]][M[s][x]] for y in I] for x in I]
            a,b = rng.sample(list(I),2)
            v = [[z*(x!=a and y!=b) for y,z in enumerate(row)]
                 for x,row in enumerate(h)]
            assert 0<=box(v)<=box(h)
            Z[s,t] = box(h)
            count["restriction"] += 1
        err = 6*sum(Z[s,s] for s in I)-sum(
            (1+sign(s)*sign(t))*Z[s,t] for s,t in Z)
        assert abs(err)*2 <= 6**6
        count["projection"] += 1


for d in (1,2,3):
    for full in (True,False):
        board(d,full)
s3()
print(dict(count))
