"""Exact finite bookkeeping for weighted six-cycles and reversed lists."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as Q
from random import Random

rnd = Random(1157274)
counts = Counter()
edges = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (0, 2)]
pairs = [(i, j) for i, j in combinations(range(6), 2)
         if all(a != b for a, b in zip(edges[i], edges[j]))]
assert len(pairs) == 9
for i, j in pairs:
    equiv = list(range(6))
    for k in (i, j):
        a, b = edges[k]
        equiv[b+3] = a
    rem = [tuple(sorted((equiv[a], equiv[b+3]))) for k, (a, b) in enumerate(edges)
           if k not in (i, j)]
    assert len(set(rem)) == 4 and all(s != t for s, t in rem)
    assert sorted(Counter(x for uv in rem for x in uv).values()) == [2]*4

def board(n, cycles):
    v = range(n)
    u, w, l = [rnd.sample(list(v), n) for _ in range(3)]
    p = {(x, b): w[(u[x]+l[b]) % n] for x in v for b in v if rnd.randrange(6)}
    H = {(b, z) for (x, b), z in p.items()}
    S = {b for b in v if rnd.randrange(5)}
    B = {(x, z): b for (x, b), z in p.items() if b in S}
    def h(x, z, s):
        return 1 if ((x,s) in p) == ((s,z) in H) else -1
    def xi(a, b):
        return h(*a, B[b])*h(*b, B[a])
    if cycles:
        C = rnd.sample(list(v), rnd.randint(1, n))
        delta = rnd.choice([Q(0), Q(1, 2), Q(2, 3)])
        d = [sum((x, z) in B for x in C) for z in v]
        # All weights written as integers after multiplying by this denominator.
        m = len(C)
        den = 60
        assert m <= 5
        weights = [den*m//a if a and a >= delta*m else 0 for a in d]
        kept = [(x,z) for x,z in B if x in C and weights[z]]
        accumulator = Counter()
        for X in product(C, repeat=3):
            for Z in product(v, repeat=3):
                g = [(X[a], Z[b]) for a,b in edges]
                if all(e in B for e in g):
                    par = 1
                    for i, j in combinations(range(6), 2):
                        par *= xi(g[i], g[j])
                    assert par == 1
                    counts["parity"] += 1
                W = weights[Z[0]]*weights[Z[1]]*weights[Z[2]]
                if W:
                    for i, j in pairs:
                        if g[i] in B and g[j] in B:
                            term = W*xi(g[i],g[j])
                            for k in range(6):
                                if k != i and k != j:
                                    term *= d[g[k][1]]
                            accumulator[i,j] += term
                            counts["weighted_terms"] += 1
        # The independent pair and the remaining column use three copies of |C|n.
        total = sum(xi(a,b) for a,b in product(kept, repeat=2))
        dj = Counter()
        for e in kept:
            for s in S:
                dj[B[e],s] += h(*e, s)
        assert total == sum(dj[b,s]*dj[s,b] for b in S for s in S)
        for ij in pairs:
            assert accumulator[ij] == den**3*m**4*len(kept)*total
            counts["projections"] += 1
    # Test the counting inequality with arbitrary masks, even with bidirected failures.
    D = {(a,b) for a in S for b in S if not rnd.randrange(3)}
    A = {(a,b) for a in S for b in S if (a,b) not in D and (b,a) not in D}
    both = D.intersection((b,a) for a,b in D)
    def hit(r, o, j):
        return (r,o) in p and (j,p[r,o]) in H
    def slots(x,y,r,t):
        return {(B[y,z],B[x,z]) for z in v if (x,z) in B and (y,z) in B
                and (B[y,z],B[x,z]) in A
                and hit(r,B[y,z],B[x,z]) and hit(t,B[x,z],B[y,z])}
    load = Counter()
    forward = reverse = cross = err = 0
    for x,y,r,t in product(v,repeat=4):
        J = slots(x,y,r,t)
        if not J:
            continue
        assert J == {(j,o) for o,j in slots(y,x,t,r)}
        assert len(J) == len({o for o,j in J}) == len({j for o,j in J})
        load.update(J)
        counts["lists"] += 1
        for (o,j),(i,b) in product(J, repeat=2):
            forward += int((i,o) not in D and (o,b) not in D)
            reverse += int((b,j) not in D and (j,i) not in D)
            cross += int((o,b) in A)
            err += int((o,b) in both)
            err += Q(int((i,o) in both)+int((b,j) in both),2)
            counts["ordered_pairs"] += 1
    assert forward == reverse and 2*forward+err >= cross
    assert err <= 2*n**4*len(both)
    assert max(load.values(),default=0) <= n**3
    for o,j in A:
        assert load[o,j] == sum((o,z) in H and (j,z) in H for z in v)**3
    counts["boards"] += 1

for n in range(2, 6):
    for _ in range(8):
        board(n, True)
for n in range(6, 10):
    for _ in range(5):
        board(n, False)
e = Q(118,1000)
assert (1-e)**2 > Q(7,9)
# log(x) <= (x - 1/x)/2 for x >= 1.
x = Q(18,100)/e
Vmax = 21 + 2*(x - 1/x)
assert Q(21,20000)/Vmax/x**2 > Q(1,51000)
print(dict(counts))
