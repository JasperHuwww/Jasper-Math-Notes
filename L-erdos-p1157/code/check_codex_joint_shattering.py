"""Exact finite tests for product projection, moving queries and shared probes."""

from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from math import prod
from random import Random

rng = Random(1157503)
stats = Counter()


def product_shatter(shape, words):
    # Multiply the probability in (1) by the full population.
    mass = 0
    for bitmask in product((False, True), repeat=len(shape)):
        cols = [i for i, t in enumerate(bitmask) if t]
        trace = {tuple(w[j] for j in cols) for w in words}
        if len(trace) == prod(shape[i] for i in cols):
            mass += prod(k-1 for k, chosen in zip(shape, bitmask) if not chosen)
    assert mass >= len(words)
    stats['heterogeneous projections'] += 1


for shape in [(2, 3), (3, 4), (2, 2, 3)]:
    cells = list(product(*(range(k) for k in shape)))
    for mask in range(2**len(cells)):
        product_shatter(shape, [w for i, w in enumerate(cells) if (mask >> i) & 1])
for _ in range(120):
    shape = [rng.randrange(2, 5) for i in range(5)]
    p = rng.random()
    words = [w for w in product(*(range(k) for k in shape)) if rng.random() < p]
    product_shatter(shape, words)


def rotate(e, perm):
    return tuple(e[i] for i in perm)


def audit(E0, n):
    V = range(n)
    A0 = {e for e in E0 if rng.randrange(5)}
    bad = {frozenset(edges) for edges in combinations(E0, 4)
           if sum(map(lambda t: len(set(t)), zip(*edges))) <= 7}
    defects = Counter()
    for perm in permutations(range(3)):
        E = {rotate(e, perm) for e in E0}
        A = {rotate(e, perm) for e in A0}
        S = {e for e in A if rng.randrange(4)}
        g = {(x, b): y for x,y,b in E}
        h = {(y, b): x for x,y,b in E}
        f = {(x, y): b for x,y,b in E}
        ag = {(x,b) for x,y,b in A}
        ah = {(y,b) for x,y,b in A}
        af = {(x,y) for x,y,b in A}
        assert len(af) == len(A)
        unrotate = tuple(perm.index(i) for i in range(3))
        positive = 0
        for x,y,z in A:
            for b in V:
                if (x,b) not in ag or (y,b) not in ah:
                    continue
                positive += 1
                if b == z:
                    continue
                u,v = h[y,b], g[x,b]
                assert u != x and v != y
                triangle = {(x,y,z), (x,v,b), (u,y,b)}
                assert triangle <= A and len(triangle) == 3
                stats['marked triangles'] += 1
                other = set()
                if (u,v) in f:
                    other.add((u,v,f[u,v]))
                if (u,z) in g:
                    other.add((u,g[u,z],z))
                if (v,z) in h:
                    other.add((h[v,z],v,z))
                assert other.isdisjoint(triangle)
                for extra in other:
                    image = frozenset(rotate(e,unrotate) for e in triangle | {extra})
                    assert image in bad
                    defects[image] += 1
                    stats['defect charges'] += 1
        assert positive == sum((x,y) in af and (x,b) in ag and (y,b) in ah
                               for x,y,b in product(V,repeat=3))
        C = n*n+4*len(bad)
        neigh = defaultdict(set)
        for x,y,z in S:
            neigh[x].add(y)
        for _ in range(30):
            B = {b for b in V if rng.randrange(4)}
            hist = Counter()
            for x,y,z in S:
                for b in B:
                    i = 1 if (x,b) in ag else 0 if (x,b) not in g else -1
                    j = 1 if (y,b) in ah else 0 if (y,b) not in h else -1
                    hist[i,j] += 1
            for sign in (-1, 0, 1):
                # -1 here denotes a fully arbitrary moving test.
                vol = holes = 0
                for x in neigh:
                    if sign == -1:
                        D = {b for b in V if rng.randrange(3)}
                    elif sign:
                        D = {b for b in B if (x,b) in ag}
                    else:
                        D = {b for b in B if (x,b) not in g}
                    Y = neigh[x]
                    dy = len(Y)
                    total = dy*len(D)
                    bins = Counter(h[y,b] for y,b in product(Y,D) if (y,b) in h)
                    miss = total - sum(bins.values())
                    pairs = sum(a*a for a in bins.values())
                    assert (total-miss)**2 <= n*pairs
                    assert pairs <= C + 2*dy*miss
                    assert total**2 <= n*C + 4*n*dy*miss
                    vol += total
                    holes += miss
                    stats['moving subrectangles'] += 1
                # vol <= 2 sqrt(n |S| holes) + n sqrt(n C)
                lhs = 4*n*len(S)*holes
                rhs = n**3*C
                assert max(0,vol**2-lhs-rhs)**2 <= 4*lhs*rhs
                if sign != -1:
                    assert hist[sign,0] == holes
                    assert hist[sign,1] <= vol
                stats['one-sided sums'] += 1
    # Four ways to choose the generating triple and six permutations of axes.
    # Within one permutation the XY centre is fixed by the intersections.
    assert max(defects.values(), default=0) <= 24
    stats['defective four-sets'] += len(defects)
    stats['boards'] += 1


for n in (3,4,5,6,7,8,9):
    for density in (.48,.68,.82,1):
        audit({(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)
               if rng.random() < density},n)
for n in (4,8):
    for density in (.6,.9,1):
        audit({(x,y,x^y) for x,y in product(range(n),repeat=2)
               if rng.random() < density},n)
print(dict(stats))
