"""Finite checks for entropy-samples, sampled-patterns and compact-profiles."""
from collections import Counter
from itertools import permutations, product, combinations
from math import comb
from fractions import Fraction as Q
from random import Random

checks = Counter()
rng = Random(538)


def pairs(e):
    return [frozenset(p) for p in combinations(e, 2)]


def prefix(L, universe):
    N, T = len(L), len(universe)
    for d in range(N+1):
        tot = 0
        for rem in combinations(L, d):
            used = set(p for e in rem for p in pairs(e))
            tot += sum(all(p in used for p in pairs(e)) for e in universe)
        assert Q(tot,comb(N,d)) == d+(T-N)*Q(comb(d,3),comb(N,3))
        assert Q(tot,comb(N,d)) <= d+T*Q(d,N)**3
        checks['prefix means'] += 1


def steiner(n, add):
    V = range(n)
    L = sorted(set(tuple(sorted((i,j,add(i,j)))) for i,j in combinations(V,2)))
    assert len(set(p for e in L for p in pairs(e))) == 3*len(L) == comb(n,2)
    if n <= 9:
        prefix(L,list(combinations(V,3)))
    block = {p:e for e in L for p in pairs(e)}
    by_type = Counter()
    types = {}
    for four in combinations(L,4):
        deg = Counter(i for e in four for i in e)
        if len(deg) > 7:
            continue
        if len(deg) == 6:
            assert set(deg.values()) == {2}
            typ = 'Pasch'
        elif max(deg.values()) == 3:
            assert sorted(deg.values()) == [1,1,1,2,2,2,3]
            typ = 'sail'
        else:
            assert sorted(deg.values()) == [1,1,2,2,2,2,2]
            typ = 'square'
        by_type[typ] += 1
        types[frozenset(four)] = typ
    hits = Counter()
    for s,x,u in permutations(V,3):
        y,v = add(s,x),add(s,u)
        if y == u:
            continue
        es = frozenset(block[frozenset(p)] for p in [(s,x),(s,u),(x,v),(u,y)])
        assert types[es] == ('Pasch' if add(x,v) == add(u,y) else 'square')
        hits[es] += 1
    for base in L:
        for x,y,z in permutations(base):
            for s in V:
                if s in base:
                    continue
                es = frozenset([base]+[block[frozenset((s,i))] for i in (x,y,z)])
                assert types[es] == 'sail'
                hits[es] += 1
    assert 4*by_type['square'] + 24*by_type['Pasch'] == n*(n-1)*(n-3)
    assert 6*by_type['sail'] == n*(n-1)*(n-3)
    assert all(hits[a] == {'square':4,'sail':6,'Pasch':24}[t] for a,t in types.items())
    checks.update(by_type)
    checks['four-sets classified'] += comb(len(L),4)


def injections(edges):
    k = len(edges)
    for m in range(2,k+1):
        for sub in combinations(edges,m):
            assert len(set().union(*sub)) >= m+3
            checks['subfamilies'] += 1


def root_collision(n, op):
    R = range(n)
    # Vertices in the order x,y,s,u,v,w,z.
    edges = [(0,1,2),(3,4,2),(0,4,5),(3,1,6)]
    for root in range(4):
        other = [e for j,e in enumerate(edges) if j != root]
        for sparse in product((False,True),repeat=3):
            m = n**(4-sum(sparse))
            seen = Counter()
            hit = [Counter() for _ in range(8)]
            for values in product(R,repeat=7):
                x,y,s = (values[j] for j in edges[root])
                slots = [tuple(values[j] for j in e) for e in other]
                if any(op(a,b) != c and z for (a,b,c),z in zip(slots,sparse)):
                    continue
                seen[x,y,s] += 1
                for a in range(1,8):
                    hit[a][(x,y,s),tuple(slots[j] for j in range(3) if a>>j&1)] += 1
            assert len(seen) == n**3 and set(seen.values()) == {m}
            for a in range(1,8):
                freq = Counter()
                for (p,slots),v in hit[a].items():
                    freq[p] += v*v
                power = 1+sum(not sparse[j] for j in range(3) if a>>j&1)
                for p in seen:
                    assert freq[p]*n**power <= m*m
                    checks['same-slot collision bounds'] += 1


def spread(L, n):
    # Each matching disintegrates into two independent copies at the label.
    on = {e[:2]:c for e,c in L.items()}
    for x,y in on:
        assert sum(1 for e in L if e[:2] == (x,y)) == 1
    words = Counter()
    for (x,y,s),c in L.items():
        for (u,v,t),d in L.items():
            if s == t and (x,v) in on and (u,y) in on:
                words[c,d,on[x,v],on[u,y]] += 1
    D = range(n)
    for c,d,e,f in product((0,1),repeat=4):
        direct = sum(L.get((x,y,s))==c and L.get((u,v,s))==d
                     and on.get((x,v))==e and on.get((u,y))==f
                     for x,y,s,u,v in product(D,repeat=5))
        assert direct == words[c,d,e,f]
        checks['ordered colour laws'] += 1


def main():
    for k in range(2,13):
        injections([{j,j+1,k+1+j%2} for j in range(k)])
    square = [{0,1,2},{3,4,2},{0,4,5},{3,1,6}]
    sail = [{0,1,2},{0,3,4},{1,3,5},{2,3,6}]
    for es,target in ((square,6),(sail,0)):
        injections(es)
        assert sum(all(len({c[i] for i in e})==3 for e in es)
                   for c in product(range(3),repeat=7)) == target
    steiner(7,lambda i,j: ((i+1)^(j+1))-1)
    steiner(9,lambda i,j: 3*((-(i//3)-(j//3))%3)+(-i-j)%3)
    steiner(15,lambda i,j: ((i+1)^(j+1))-1)
    for n in range(2,6):
        R = range(n)
        if n <= 3:
            prefix([(x,y+n,2*n+(x+y)%n) for x,y in product(R,repeat=2)],
                   list(product(R,range(n,2*n),range(2*n,3*n))))
        ops = [lambda x,y:(x+y)%n]
        if n==4:
            ops.append(lambda x,y:x^y)
        for op in ops:
            root_collision(n,op)
            for _ in range(5):
                L = {(x,y,op(x,y)):rng.randrange(2)
                     for x,y in product(R,repeat=2) if rng.random()<.78}
                for p in permutations(range(3)):
                    spread({tuple(e[i] for i in p):c for e,c in L.items()},n)
    print(dict(checks))


if __name__ == '__main__':
    main()
