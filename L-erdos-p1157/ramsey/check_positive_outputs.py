"""Exact finite accounting for positive-outputs.md on partial Latin tables.

Keep all failed flips and forced-sign errors. No random table is assumed
to satisfy an asymptotic vanishing reversal or degree hypothesis.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random


def psi(x):
    return (5*x*x+6*x-3)/(21+6*x-3*x*x)


def paired_constants():
    # Work in Q[sqrt(2)] using coefficient pairs. Test the affine
    # majorant at both endpoints as well as the final polynomial.
    for j in range(101):
        a = Q(j,100)
        for r in (0, 1-a):
            gap = (-a+Q(9,8)-a*(1-a+r), (a-1+r)/2)
            if r == 0:
                assert gap == ((a-1)**2+Q(1,8), (a-1)/2)
            else:
                assert gap == (2*(a-Q(3,4))**2, 0)
    for i in range(-1000, 1001):
        x = Q(i,1000)
        y = (1+x)/8
        L = ((2*x*x+21*x-17)/72, (1-x)/9)
        assert L == ((2*y*y+y-Q(9,8)*(Q(1,2)-y))*8/9,
                     ((Q(1,2)-y)/2-y/2)*8/9)
        if x >= Q(1,2):
            lhs = (Q(1,3)-x*x+4*(1+x)*L[0], 4*(1+x)*L[1])
            assert lhs == ((1-x*x)*(-2*x-5-6/(1+x))/18, (1-x*x)*Q(4,9))
            assert -2*x-5-6/(1+x) >= -10
    assert (5+48*Q(1368,100000))**2 < 32


def paired_overlay(reps, a, b, c, A, B, V, p, t, g, n, counts):
    maps = []
    I, J, both, neither = Counter(), Counter(), Counter(), Counter()
    for s,r,z in reps:
        first, second = {}, {}
        for x in A:
            w = p[x,b]
            i, j = (x,s) in p, (s,w) in t
            if g(r,w) == -g(x,z):
                eligible = (g(x,z)==1 and not i) + (g(r,w)==1 and not j)
                assert eligible in (0,1)
                assert eligible == int((not i and not j) or
                                       (i and not j and g(x,z)==-1) or
                                       (j and not i and g(x,z)==1))
                counts["cycle partitions"] += 1
            if x not in V:
                continue
            I[x] += i
            J[x] += j
            both[x] += i and j
            neither[x] += not i and not j
            if i and j:
                u, q = p[x,s], t[s,w]
                if u not in B and q not in A:
                    first[u] = x
                    second[q] = x
        maps.append((s, first, second))
    k = len(maps)
    for x in V:
        assert I[x]+J[x] == k+both[x]-neither[x]
    bound = sum(both[x]*(k-both[x]+neither[x]) for x in V)
    assert bound == sum(both[x]*(2*k-I[x]-J[x]) for x in V)
    # Keep both orientations on the same sublist of 11. Use actual
    # missing-cross charges and pay all repetitions in the upper bound.
    size = sum(len(A1) for _,A1,A2 in maps)
    cost = common = 0
    for (s,A1,A2),(j,B1,B2) in product(maps, repeat=2):
        for u in A1.keys() & B1.keys():
            common += 1
            cost += s==j or ((A1[u],j) in p and (B1[u],s) in p)
        for q in A2.keys() & B2.keys():
            common += 1
            cost += s==j or ((j,p[A2[q],b]) in t and (s,p[B2[q],b]) in t)
    assert 2*size**2 <= (n-len(A))*common
    assert common <= 2*bound+cost
    counts["paired positive mass"] += size


def scalar():
    lo, hi = Q(37979589, 10**8), Q(37979590, 10**8)
    assert psi(lo) < 0 < psi(hi)
    assert hi**2 < Q(144245, 10**6)
    assert (1-3*hi**2)/4 > Q(1418, 10000)
    assert (1-hi**2)/128 > Q(66855, 10**7)
    for i in range(-1000, 1001):
        x = Q(i, 1000)
        A, B = 5*x*x + 6*x - 3, 21+6*x-3*x*x
        assert B >= 12
        assert (10*x+6)*B-A*(6-6*x) == 48*(x+1)*(x+3) >= 0
        w, y = (1-x)/16, (1+x)/8
        v, h = w+y, (1+psi(x))/4
        assert 4*w*w+2*y*y == 2*(v-v*v/h)
    return 2001


def ratio(a, b):
    if b == 0:
        assert a == 0
        return Q(0)
    return Q(a, b)


def board(p, n, counts):
    t = {(b,z): i for (i,b),z in p.items()}
    m = {(i,z): b for (i,b),z in p.items()}
    assert len(p) == len(t) == len(m)
    g = lambda x,z: 2*int((x,z) in m)-1
    groups = defaultdict(list)
    for (r,b),z in p.items():
        for s in range(n):
            if (r,s) not in p or (s,z) not in t:
                continue
            c, a = p[r,s], t[s,z]
            if (a,b) not in p and (a,c) not in m and (b,c) not in t:
                groups[a,b,c].append((s,r,z))
    for (a,b,c), reps in groups.items():
        A = {x for x in range(n) if (x,b) in p}
        B = {z for z in range(n) if (b,z) in t}
        W = {x:g(x,c)*g(a,p[x,b]) for x in A}
        V = {x for x in A if W[x]==1}
        assert 4*len(V) == 2*len(A) + 2*sum(W.values())
        assert len({s for s,_,_ in reps}) == len(reps)
        counts["roots"] += 1
        counts["multiple roots"] += len(reps)>1
        paired_overlay(reps, a, b, c, A, B, V, p, t, g, n, counts)
        for sign in (-1, 1):
            inputs = {z for z in B if g(a,z)==-sign}
            matchings = []
            for s,r,z in reps:
                keep = {}
                for x in A:
                    if (x,s) not in p:
                        continue
                    u, q = p[x,s], p[x,b]
                    second = (s,q) in t
                    center = g(x,z)
                    forced = second or center==sign
                    if not forced:
                        continue
                    counts["forced candidates"] += 1
                    if g(r,q) != -center:
                        counts["failed centre flips"] += 1
                        continue
                    assert (center==sign) or (second and g(r,q)==sign)
                    if W[x]!=1:
                        counts["failed sign comparisons"] += 1
                        continue
                    if ((b,u) in t)==second:
                        counts["failed row flips"] += 1
                        continue
                    if not second and g(a,u)!=-center:
                        counts["failed label flips"] += 1
                        continue
                    assert x in V and t[s,u]==x
                    if second:
                        assert u not in B
                        counts["11 outputs"] += 1
                    else:
                        assert u in inputs and center==sign
                        counts["10 outputs"] += 1
                    keep[u] = x
                assert len(set(keep.values()))==len(keep)
                matchings.append((s,keep))
            overlay(matchings, inputs, B, V, p, n, counts)
    counts["boards"] += 1


def overlay(matchings, inputs, B, V, p, n, counts):
    # Draw labels with replacement, always charge repeats.
    times = len(matchings)
    in_load, out_load = Counter(), Counter()
    for _,board in matchings:
        in_load.update(board.keys())
        out_load.update(board.values())
    w = Q(sum(in_load[u] for u in inputs), n*times)
    y = Q(sum(v for u,v in in_load.items() if u not in B), n*times)
    v = w+y
    assert v == Q(sum(out_load.values()), n*times)
    common = bad = misses = 0
    for (s,A),(j,C) in product(matchings, repeat=2):
        X, Y = set(A.values()), set(C.values())
        misses += len(X-Y)+len(Y-X)
        for u in A.keys() & C.keys():
            common += 1
            if s==j or ((A[u],j) in p and (C[u],s) in p):
                bad += 1
            else:
                assert A[u] not in Y or C[u] not in X
            if s!=j:
                counts["distinct joint inputs"] += 1
    assert common==sum(value**2 for value in in_load.values())
    assert misses==2*sum(value*(times-value) for value in out_load.values())
    denom = n*times**2
    low = ratio(n*w*w, len(inputs))+ratio(n*y*y, n-len(B))
    high = 2*(v-ratio(n*v*v, len(V)))+Q(bad,denom)
    assert low <= Q(common,denom) <= Q(misses+bad,denom) <= high
    counts["overlay inequalities"] += 1


if __name__ == "__main__":
    rng, counts = Random(536), Counter()
    for n in range(4, 17):
        for _ in range(50):
            # Several abelian tables give repeated root representations.
            density = rng.randrange(35, 83)
            binary = n in [4,8,16] and rng.randrange(2)
            cells = {(x,b): (x^b if binary else (x+b)%n)
                     for x,b in product(range(n),repeat=2) if rng.randrange(100)<density}
            board(cells, n, counts)
    counts["scalar identities"] = scalar()
    paired_constants()
    print(dict(counts))
    for key in ("10 outputs", "11 outputs", "multiple roots", "distinct joint inputs"):
        assert counts[key]>0, key

