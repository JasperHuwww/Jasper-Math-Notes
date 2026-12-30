"""Finite bookkeeping in reverse-words.md, independent of asymptotic assumptions."""
from collections import Counter
from itertools import product, combinations
from math import prod
from random import Random


def partial(n, i=0, edges=()):
    if i == n*n:
        yield edges
        return
    x, y = divmod(i, n)
    yield from partial(n, i+1, edges)
    for z in range(n):
        if all(z != t or (x != a and y != b) for a,b,t in edges):
            yield from partial(n, i+1, edges+((x,y,z),))


def check(n, edges, cnt, deep=False):
    V = range(n)
    F = {(x,y): z for x,y,z in edges}
    G = {(x,z): y for x,y,z in edges}
    H = {(y,z): x for x,y,z in edges}
    links = [[(x,z) for x,y,z in edges if y == b] for b in V]
    def path(x, w):
        for j,t in enumerate(w):
            x = (H if j%2 else G).get((x,t))
            if x is None:
                break
        return x
    def B(p,x,y):
        return (p,y) in F and (x,F[p,y]) in G

    walk = {u:[] for u in product(V, repeat=2)}
    for x,y in walk:
        for t in V:
            if (x,t) in G and (y,t) in H:
                walk[x,y].append((H[y,t],G[x,t]))
    bad = sum((u in F) == (v in F) for u,vs in walk.items() for v in vs)
    for k in ([3,5] if deep else [3]):
        eq = total = 0
        for w in product(V,repeat=k):
            for x in V:
                y = path(x,w)
                if y is None:
                    continue
                z = path(x,w[::-1])
                if z is None:
                    continue
                total += 1
                eq += ((x,y) in F) == ((x,z) in F)
        assert eq <= k*bad*n**(k-2)
        projected = gram = 0
        for p in V:
            f = {u:int(u[0] == p) for u in walk}
            for j in range(k):
                f = {u:sum(f[v] for v in vs) for u,vs in walk.items()}
                if j == 0:
                    assert all(f[u] == B(p,*u) for u in walk)
                if j == k-2:
                    gram += sum(f[u]*B(p,*u) for u in walk)
            projected += sum(f[p,y] for y in V)
        assert total == projected == gram
        if k == 3:
            triples = total
        cnt['projected traces'] += 1

    arms = 0
    for x,t in product(V,repeat=2):
        pairs = [(H[b,t], F[x,b]) for b in V if (b,t) in H and (x,b) in F]
        arms += sum((r,q) in G and (p,z) in G for r,z in pairs for p,q in pairs)
    assert arms == triples

    def h(x,z,s):
        return 1 if ((x,s) in F) == ((s,z) in H) else -1
    d = {(b,s): sum(h(x,z,s) for x,z in links[b]) for b,s in product(V, repeat=2)}
    def xi(e,f):
        return h(*e,G[f])*h(*f,G[e])
    assert sum(xi(e,f) for e in G for f in G) == sum(
        d[b,s]*d[s,b] for b,s in d)
    for b,s in d:
        central = [(r,t) for r,t in links[b] if (r,s) in F and (s,t) in H]
        for r,t in central:
            a,c = H[s,t], F[r,s]
            if (a,b) in F or (a,c) in G or (b,c) in H:
                continue
            assert (r,s) in walk[a,b]
            for x,z in links[b]:
                i,l = (x,s) in F, (s,z) in H
                big_b,big_c = (x,c) in G, (a,z) in G
                assert B(x,a,b) == big_c
                # Check the first replacement including its exact local error.
                assert (B(x,r,s) != (i and not big_b)) == (
                    i and ((r,F[x,s]) in G) == big_b)
                dual = l and (H[s,z],t) in G
                assert (dual != (l and not big_c)) == (l and ((H[s,z],t) in G) == big_c)
                assert (i+l)*(big_b != big_c) + ((not i) and (not l)) >= (big_b != big_c)
                cnt['hole records'] += 1
    if n <= 3 or deep:
        for x,z,u,t,v,r in product(V,repeat=6):
            cycle = [(x,z),(u,z),(u,t),(v,t),(v,r),(x,r)]
            if all(e in G for e in cycle):
                assert prod(xi(e,f) for e,f in combinations(cycle,2)) == 1
                cnt['six-cycles'] += 1
    cnt['squares'] += 1


if __name__ == '__main__':
    cnt = Counter()
    for i,edges in enumerate(partial(3)):
        check(3,edges,cnt,i%113 == 0)
    assert cnt['squares'] == 11776
    rng = Random(1157)
    for n in range(4,7):
        for i in range(20):
            edges = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)
                     if rng.randrange(4)]
            check(n,edges,cnt, i < 5)
    print(dict(cnt))

