"""Replay the two-list procedure and test its charges on small hypergraphs."""
from itertools import product, combinations
from collections import Counter
from random import Random
from math import ceil, sqrt

rng = Random(8591)
stats = Counter()


def patterns(V, n):
    ans = set()
    for x,y,z in product(range(n),repeat=3):
        for a,b,c in product(range(n),repeat=3):
            if a == x or b == y or c == z:
                continue
            if all(e in V for e in product((x,a),(y,b),(z,c))):
                edge = frozenset(((a,y,z),(x,b,z),(x,y,c)))
                assert edge not in ans
                ans.add(edge)
    deg = Counter()
    codeg = Counter()
    for edge in ans:
        deg.update(edge)
        codeg.update(frozenset(p) for p in combinations(edge,2))
    assert max(deg.values(),default=0) <= 3*n**3
    assert max(codeg.values(),default=0) <= 6*n
    assert len(ans)*n**18 >= len(V)**8-3*n**23
    stats["eight-corner patterns"] += len(ans)
    return ans


def run(V, triples, I, n, cut, limit, replay=None):
    # Small-scale parameters exercise both branches of the algorithm.
    C = set(V)
    G = {x:set() for x in V}
    S, T = set(), set()
    H = set(triples)
    accepted_loss, rejected_loss, charged, maxlink = set(), set(), set(), 0
    while len(C) >= max(2,n**3//6):
        v = max(C, key=lambda x:(len(G[x]),x))
        if len(G[v]) >= cut:
            take = (v in I and len(G[v] & I) <= limit) if replay is None else v in replay[1]
            if take:
                T.add(v)
                accepted_loss.update(G[v] & I)
                lose = {v} | G[v]
            else:
                if v in I:
                    rejected_loss.add(v)
                lose = {v}
        else:
            lists = {x:[] for x in C}
            for h in H:
                for x in h:
                    y,z = sorted(h-{x})
                    if y not in G[z]:
                        lists[x].append((y,z))
            v = max(C,key=lambda x:(len(lists[x]),x))
            take = v in I if replay is None else v in replay[0]
            if take:
                S.add(v)
                load = 0
                for y,z in lists[v]:
                    assert z not in G[y]
                    G[y].add(z)
                    G[z].add(y)
                    if y in I and z in I:
                        pair = frozenset((y,z))
                        assert pair not in charged
                        charged.add(pair)
                        load += 1
                maxlink = max(maxlink,load)
                assert max(len(G[u]) for u in C) <= cut+6*n
            lose = {v}
        C.difference_update(lose)
        for v in lose:
            for u in list(G[v]):
                G[u].remove(v)
            G[v].clear()
        H = {h for h in H if h.isdisjoint(lose)}
    assert len(T)*cut <= len(V)
    if replay is None:
        assert len(accepted_loss) <= limit*len(T)
        assert len(rejected_loss)*(limit+1) <= 2*len(charged)
        assert len(charged) <= maxlink*len(S)
        assert I == (C & I)|accepted_loss|rejected_loss|S|T
        assert run(V,triples,set(),n,cut,limit,(S,T)) == (C,S,T)
        stats["replays"] += 1
        stats["graph accepts"] += len(T)
        stats["triple accepts"] += len(S)
        stats["graph rejections in mark"] += len(rejected_loss)
    return C,S,T


def owners(tab, n):
    feasible = all(len({(e[j],e[(j+1)%3]) for e in tab}) == len(tab) for j in range(3))
    if not feasible:
        return
    if any(sum(len({e[j] for e in four}) for j in range(3)) <= 7
           for four in combinations(tab,4)):
        return
    proj = [{(e[(j+1)%3],e[(j+2)%3]):e[j] for e in tab} for j in range(3)]
    use = Counter()
    for q in product(range(n),repeat=3):
        x,y,z=q
        if q in tab:
            continue
        if (y,z) in proj[0] and (z,x) in proj[1] and (x,y) in proj[2]:
            a,b,c = proj[0][y,z],proj[1][z,x],proj[2][x,y]
            assert (b,c) not in proj[0] and (c,a) not in proj[1] and (a,b) not in proj[2]
            use.update([(a,y,z),(x,b,z),(x,y,c)])
            stats["free triangles"] += 1
    for e in tab:
        bound = 0
        for j in range(3):
            a,y,z=e[j:]+e[:j]
            bound += sum((z,x) in proj[(j+1)%3] and (x,y) in proj[(j+2)%3]
                         for x in range(n) if x != a)
        assert bound == use[e]
    stats["free tables"] += 1


def main():
    for n in (2,3,4):
        U = set(product(range(n),repeat=3))
        for t in range(5):
            V = {e for e in U if rng.random() >= t/20}
            H = patterns(V,n)
            if n==2 and t==0:
                tests = [{e for j,e in enumerate(sorted(V)) if (m>>j)&1} for m in range(256)]
            else:
                tests = [{e for e in V if rng.random()<.54} for _ in range(36)]
            for j,I in enumerate(tests):
                run(V,H,I,n,1+(j % ceil(sqrt(len(U)))),j%3)
    for mask in range(512):
        owners({(x,y,(x+y)%3) for x,y in product(range(3),repeat=2)
                if (mask>>(x*3+y))&1},3)
    for n in range(4,8):
        for _ in range(200):
            owners({(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)
                    if rng.random()<1.4/n},n)
    assert min(stats.values()) > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
