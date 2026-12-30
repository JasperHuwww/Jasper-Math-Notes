"""Enumeration of the projections and charges for a loose-triangle centre."""

from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

rng = Random(1157505)
stats = Counter()


def rotate(edge, perm):
    return tuple(edge[i] for i in perm)


def audit(E0, n):
    V = range(n)
    A0 = {edge for edge in E0 if rng.randrange(6)}
    # (internal,private) in each of the three parts, from graph triangles
    F0 = {(x,y): z for x,y,z in A0}
    G0 = {(x,z): y for x,y,z in A0}
    H0 = {(y,z): x for x,y,z in A0}
    centres = []
    for x,y,t in product(V, repeat=3):
        if (x,y) in F0 and (x,t) in G0 and (y,t) in H0 and F0[x,y] != t:
            r,j,c = H0[y,t],G0[x,t],F0[x,y]
            assert x != r and j != y and c != t
            centres.append(((x,r),(y,j),(t,c)))
    bad = {frozenset(edges) for edges in combinations(E0, 4)
           if sum(len(set(part)) for part in zip(*edges)) <= 7}
    for perm in [(0,1,2), (2,0,1), (1,2,0)]:
        E = {rotate(edge,perm) for edge in E0}
        A = {rotate(edge,perm) for edge in A0}
        back = tuple(perm.index(i) for i in range(3))
        F = {(x,y): z for x,y,z in E}
        G = {(x,z): y for x,y,z in E}
        H = {(y,z): x for x,y,z in E}
        g = {(x,z) for x,y,z in A}
        h = {(y,z) for x,y,z in A}
        rows = []
        charges = Counter()
        for centre in centres:
            (x,r),(y,j),(t,c) = rotate(centre,perm)
            tri = [(x,y,c),(x,j,t),(r,y,t)]
            assert set(tri) <= A
            rows.append((x,r,y,j))
            for b in V:
                if b in (t,c):
                    continue
                four = (x,b) in g and (r,b) in g and (y,b) in h and (j,b) in h
                assert four == all((i,b) in g and (v,b) in h for i,v,a in tri)
                stats['four activation tests'] += 1
                for i,v,a in tri:
                    if (i,b) not in g or (v,b) not in h:
                        continue
                    u,w = H[v,b],G[i,b]
                    made = {(i,v,a),(i,w,b),(u,v,b)}
                    assert made <= A and len(made) == 3
                    extra = set()
                    if (u,w) in F:
                        extra.add((u,w,F[u,w]))
                    if (u,a) in G:
                        extra.add((u,G[u,a],a))
                    if (w,a) in H:
                        extra.add((H[w,a],w,a))
                    for other in extra:
                        image = frozenset(rotate(e,back) for e in made | {other})
                        assert image in bad
                        charges[image] += 1
        assert max(charges.values(),default=0) <= 12*n
        stats['opposite pair charges'] += sum(charges.values())
        for trip in combinations(range(4),3):
            assert len({tuple(row[i] for i in trip) for row in rows}) == len(rows)
            stats['three-coordinate records'] += len(rows)
        subset = [row for row in rows if rng.randrange(3)]
        for leader,u,v,target in permutations(range(4)):
            fibres = defaultdict(dict)
            for row in subset:
                table = fibres[row[leader]]
                assert (row[u],row[v]) not in table
                table[row[u],row[v]] = row[target]
            for table in fibres.values():
                for coord in (0,1):
                    assert len({(e[coord],out) for e,out in table.items()}) == len(table)
                stats['partial Latin fibres'] += 1
        for target in range(4):
            shadow = G if target < 2 else H
            for u,v in combinations([q for q in range(4) if q != target],2):
                counts = defaultdict(set)
                for row in subset:
                    counts[row[u],row[v]].add(row[target])
                volume = holes = 0
                for vertices in counts.values():
                    B = {b for b in V if rng.randrange(3)}
                    vol = len(B)*len(vertices)
                    hole = sum((r,b) not in shadow for r,b in product(vertices,B))
                    assert vol**2 <= n*(n*n+4*len(bad))+4*n*len(vertices)*hole
                    volume += vol
                    holes += hole
                x2 = 4*n*len(subset)*holes
                y2 = n**5*(n*n+4*len(bad))
                assert max(0,volume**2-x2-y2)**2 <= 4*x2*y2
                stats['grouped estimates'] += 1
    stats['centres'] += len(centres)
    stats['boards'] += 1


for n in range(3,10):
    for density in (.48,.7,.87,1):
        audit({(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)
               if rng.random() < density},n)
for n in (4,8):
    for density in (.6,.88,1):
        audit({(x,y,x^y) for x,y in product(range(n),repeat=2)
               if rng.random() < density},n)
print(dict(stats))
