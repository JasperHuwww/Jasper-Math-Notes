"""Finite tests of the two star roles and (9) in star-growth.md."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from check_star_growth import vertices, verify, adjustments, bfs

rng = Random(202612)
stats = Counter()


def test_moment(n):
    edges = [(i,j,(i-j)%n) for i,j in combinations(range(n),2) if rng.random() < .83]
    # Check the ordered collision decomposition using all samples.
    groups = Counter(len({i,j,a,b}) for i,j,z in edges for a,b,w in edges if z == w)
    assert groups[2] == len(edges) and groups[3] <= 2*len(edges)
    for r in range(4,n):
        total = 0
        for L in combinations(range(n),r):
            marks = Counter(z for i,j,z in edges if i in L and j in L)
            total += sum(m*m for m in marks.values())
            stats['samples'] += 1
        assert total == sum(groups[j]*comb(n-j,r-j) for j in (2,3,4))
        stats['identities'] += 1


def trial(r,n=257):
    def tri(i,j,a):
        return {(a+i,a+(-i)%n,a),(a+j,a+(-j)%n,a),(a+i,a+(-j)%n,a+(i-j)%n)}
    sample = rng.sample(range(n),r)
    edges = {}
    for i,j in combinations(sample,2):
        i,j = (i,j) if rng.getrandbits(1) else (j,i)
        edges[i,(-j)%n,(i-j)%n] = tri(i,j,0)
    loads = Counter(z for i,j,z in edges)
    cutoff = max(1,r*r//n)
    for e in list(edges):
        if loads[e[2]] > cutoff:
            del edges[e]
            stats['trimmed'] += 1
    witnesses = {A:T for T in edges.values() for A in T if A[2] == 0}
    T = [set(y) for y in {frozenset(x) for x in witnesses.values()}]
    U0 = verify(T)
    assert len(U0) <= 3*r and all(B-{e} <= U0 for e,B in edges.items())
    # A disjoint reserve star. Finite tests use a larger palette multiplier.
    L = 28
    graph = {}
    for i in range(n):
        for z in range(1,L+1):
            j = (i-z)%n
            graph[tuple(sorted((i,j)))] = tri(i,j,n)
    for _ in range(10*r):
        part = bfs(n,graph,minimum=10)
        T.extend(graph.pop(e) for e in part)
        stats['pieces'] += 1
    U = verify(T)
    H = 3+len(U)-len(vertices(U))
    assert H >= 2+10*r-L-2*len(U0)
    p = H%3
    assert H >= 4*p
    adjustments(T,2*n,p,0,(H-4*p)//3)
    fixed = verify(T)
    assert len(vertices(fixed)) == len(fixed)+3
    used = {z for i,j,z in fixed}
    cells = list(edges)
    rng.shuffle(cells)
    chosen = set()
    for e in cells:
        if e[2] in used:
            continue
        T.append(edges[e])
        used.add(e[2])
        chosen.add(e)
        if len(chosen) == 30:
            break
    output = verify(T,len(fixed)+len(chosen))
    assert output-fixed == chosen and len(chosen) >= 20
    stats['fresh'] += len(chosen)
    stats['outputs'] += 1


if __name__ == '__main__':
    for n in range(6,14):
        test_moment(n)
    for r in (16,20,24,28,32):
        trial(r)
    print(dict(stats))
