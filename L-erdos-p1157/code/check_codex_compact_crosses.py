"""Normalized rational checks of two-bin sampling and role replacement."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import prod
from random import Random

rng = Random(1157517)
stats = Counter()


def board(n, j):
    I = range(n)
    pairs = list(product(I,repeat=2))
    E = {(x,y,(x+y)%n) for x,y in pairs if rng.randrange(8)}
    mark = {e for e in E if rng.randrange(6)}
    bins = []
    for i in range(3):
        part = [rng.randrange(1+(i+j)%3) for _ in I]
        bins.append([tuple(b for b in I if part[b]==part[a]) for a in I])
    partpairs = list((i,l) for i in range(3) for l in range(i+1,3))
    real,pred = {},{}
    for a,b in partpairs:
        cells = {(e[a],e[b]) for e in E}
        real[a,b] = {p:int(p in cells) for p in pairs}
        pred[a,b] = {(x,y):Q(sum(real[a,b][p] for p in
                    product(bins[a][x],bins[b][y])), len(bins[a][x])*len(bins[b][y]))
                    for x,y in pairs}
    blocks = defaultdict(set)
    for x,y,z in mark:
        blocks[bins[0][x],bins[1][y]].add((x,y,z))
    for h in (2,3,5,11):
        mass = Q()
        totals = Counter()
        for (u,v),cells in blocks.items():
            size = len(u)*len(v)
            m = len(cells)
            mass += Q(m,n*n)*Q(m,size)**(h-1)
            for e in cells:
                for a,g in enumerate((u,v)):
                    for x in g:
                        count = sum(f[a]==x for f in cells)
                        marginal = Q(count*m**(h-2),size**(h-1))
                        assert marginal <= Q(1,len(g))
                        stats["marginal"] += 1
                        for axis,B in pred.items():
                            if axis[0]!=a:
                                continue
                            b = axis[1]
                            totals[axis] += marginal*abs(B[e[a],e[b]]-B[x,e[b]])/(n*n)
        assert Q(len(mark),n*n)**h <= mass <= Q(len(mark),n*n)
        for (a,b),B in pred.items():
            full = sum(Q(1,len(bins[a][x]))*abs(B[x,y]-B[x1,y])
                       for x,y in pairs for x1 in bins[a][x])/(n*n)
            assert totals[a,b]<=full
            stats["predictor"] += 1
    if n>5:
        return
    # Multiply role densities by lcm of bin volumes, then divide only at the end.
    from math import lcm
    D = lcm(*(len(g) for L in bins for g in L))**3
    cells = list(product(I,repeat=3))
    r0 = {e:int(e in E)*D*n for e in cells}
    r1 = {}
    for e in cells:
        W = [bins[i][e[i]] for i in range(3)]
        r1[e] = sum(r0[v] for v in product(*W))//prod(map(len,W))
    assert sum(r0.values())==sum(r1.values())
    def evaluate(r,s):
        return sum(r[e]*s[f] for e,f in product(cells,repeat=2)
                   if r[e] and s[f] and all(
                       B[e[a],f[b]]*B[f[a],e[b]]
                       for (a,b),B in real.items()))
    # Exact cut against indicator boxes via two subsets and a best response.
    ans = 0
    subsets = [tuple(x for x in I if (v>>x)&1) for v in range(1<<n)]
    for V,W in product(subsets,repeat=2):
        z = [sum(r0[x,y,w]-r1[x,y,w] for y,w in product(V,W)) for x in I]
        ans = max(ans, sum(max(0,t) for t in z),sum(max(0,-t) for t in z))
    for s in (r0,r1):
        assert abs(evaluate(r0,s)-evaluate(r1,s))<=ans*sum(s.values())
        stats["role"] += 1


for n in range(3,10):
    for j in range(7):
        board(n,j)
print(dict(stats))
