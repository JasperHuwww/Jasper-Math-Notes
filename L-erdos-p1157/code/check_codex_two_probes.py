"""Finite accounting for the two lifts, mixed diagonals and bin estimates."""

from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from math import lcm
from random import Random

rng = Random(1157506)
stats = Counter()
axes = range(3)
pairs = list(combinations(axes,2))
slots = list(permutations(axes,2))
words = [set(i for i,(u,v) in enumerate(pairs) if 0 in w[2*i:2*i+2])
         for w in product((0,1), repeat=6)]
assert sum(bool(w) for w in words) == 63
assert all(sum(bool(w & {i,j}) for w in words) == 60 for i,j in pairs)


def check_orientation():
    # Order H(yr,ze), G(xr,ze), H(ye,zr), G(xe,zr), F( ... ), F( ... ).
    zero = [set(i for i in range(6) if j >> i & 1) for j in range(1,64)]
    X,Y,Z = {0,2},{1,3},{4,5}
    for exempt in (set(),{2},{2,3}):
        def can(a,b):
            return ((a & (X|Y) and b & (X|Y)) or
                    (a & Z and b & Z) or
                    (a & ({0,1}|exempt) and b & Z) or
                    (b & ({0,1}|exempt) and a & Z))
        misses = [(a,b) for a,b in product(zero,repeat=2) if not can(a,b)]
        assert all((a <= Z and b <= {2,3}-exempt) or
                   (b <= Z and a <= {2,3}-exempt) for a,b in misses)
        assert len(misses) == [18,6,0][len(exempt)]
        stats['word checks'] += len(zero)**2


check_orientation()


def check_load(rows):
    for drop in range(4):
        keys = set(row[:drop]+row[drop+1:] for row in rows)
        assert len(keys) == len(rows)
        stats['diagonal faces'] += len(keys)


def audit(n,A):
    V = range(n)
    B = {(i,j): {(u[i],u[j]) for u in A} for i,j in slots}
    def hits(e,r,u):
        return all((e[i],r[j]) in B[i,j] for i,j in slots if u in (i,j))
    P = [{(e,r) for e in A for r in A if hits(e,r,u)} for u in axes]
    K = {(e,t) for e in A for t in A if rng.randrange(3)}
    first,second = defaultdict(list),defaultdict(list)
    cnt = 0
    for e,r in P[0]:
        for t in A:
            if (r,t) in P[1] and (e,t) in K and e[0] == r[0]:
                second[t].append((e[1],e[2],r[1],r[2]))
                if r[1] == t[1]:
                    first[e[2]].append((r[0],r[2],t[0],t[2]))
                    cnt += 1
    assert cnt == sum((e[0],t[1]) in B[0,1] for e,t in K)
    for rows in list(first.values())+list(second.values()):
        check_load(rows)

    def partition():
        bins = [rng.randrange(1+n//2) for x in V]
        return [[v for v in V if bins[v] == bins[u]] for u in V]
    I,J = partition(),partition()
    D = [e for e in A if rng.randrange(5)]
    # Integer weights, strip the common factor 1/n^2 from the two masses.
    L = lcm(*range(1,n+1))**2
    field = [{(u,v): rng.randrange(31) for u,v in product(V,repeat=2)}
             for k in axes]
    fld = [I,J,J]
    def discrepancy(k,x,y):
        S = fld[k][x]
        return L//len(S)*abs(len(S)*field[k][x,y] - sum(field[k][z,y] for z in S))
    budget = [2*sum(discrepancy(k,x,y) for x,y in product(V,repeat=2))
              for k in axes]
    sums = [0]*5
    charged = [Counter() for k in range(5)]
    XY = {(e[0],e[1]):e[2] for e in A}
    for (x,y,z),(a,b,c) in product(D,repeat=2):
        if a not in I[x] or b not in J[y]:
            continue
        w = L//(len(I[x])*len(J[y]))
        def book(j,k,u,v,r):
            sums[j] += w*abs(field[k][u,r]-field[k][v,r])
            charged[j][u,r] += w
        book(0,2,y,b,x)
        if (x,b) not in XY:
            continue
        t = XY[x,b]
        book(1,1,b,y,t)
        book(2,1,y,b,z)
        book(3,0,x,a,t)
        book(4,0,a,x,c)
        stats['weighted diagonal terms'] += 1
    for i,k in enumerate([2,1,1,0,0]):
        assert sums[i] <= budget[k]
        assert max(charged[i].values(),default=0) <= L
        stats['bin checks'] += 1

    # Compare (5) with unnormalized counting measures. Use a random
    # positive integer score on the four-hit supports for this identity.
    U = [{e: {r:rng.randrange(1,4) for r in A if (e,r) in R} for e in D}
         for R in P]
    bins = defaultdict(list)
    for e in D:
        bins[I[e[0]][0],J[e[1]][0]].append(e)
    for group in bins.values():
        gram = 0
        for e,t in product(group,repeat=2):
            prod = 1
            for G in U:
                prod *= sum(u * G[t].get(r,0) for r,u in G[e].items())
            gram += prod
        mass = sum(sum(U[0][e].values())*sum(U[1][e].values())*
                   sum(U[2][e].values()) for e in group)
        assert n**6 * gram >= mass**2
        stats['gram checks'] += 1
    # The exact comparison in (15) before dropping either mark.
    from fractions import Fraction
    rho = Fraction(1,19)
    G = {(x,z):y for x,y,z in A}
    data = {}
    def local(x,y,z):
        key = I[x][0],J[y][0],z
        if key not in data:
            data[key] = (Fraction(sum(G.get((a,z)) in J[y] for a in I[x]),
                                  len(I[x])), Fraction(rng.randrange(16),15))
        return data[key]
    def phi(e,v):
        return (3*e[1]+2*e[2]+v[1]+v[2])%5
    lhs = mid = rhs = err = 0
    for e in A:
        x,y,z = e
        for a,b,c in A:
            if a in I[x] and b in J[y] and G.get((x,c)) in J[y]:
                v = x,G[x,c],c
                d,h = local(x,y,c)
                lhs += phi(e,v)/(len(I[x])*len(J[y])*(h+rho))
        for v in A:
            if v[0] == x and v[1] in J[y]:
                d,h = local(x,y,v[2])
                mid += phi(e,v)*d/(len(J[y])*(h+rho))
                rhs += Fraction(phi(e,v),len(J[y]))
                err += phi(e,v)*abs(d-h)/(rho*len(J[y]))
    assert lhs == mid and mid <= rhs+err
    stats['column returns'] += 1
    stats['oriented boards'] += 1


for n in range(3,10):
    for density in (.48,.7,.87,1):
        E = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)
             if rng.random() < density]
        for perm in permutations(axes):
            audit(n,[tuple(e[i] for i in perm) for e in E])
print(dict(stats))
