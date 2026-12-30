"""Local finite identities for binary-six.md. No asymptotic removal test."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

from check_codex_matched_paths import grid


def triples(n, P, marks):
    ans = set()
    for (x, t), d in P.items():
        for u, v in product(range(n), repeat=2):
            if (x,t,v) in marks and (x,u,v) in marks and (x,u,d) in marks:
                ans.add((x,t,d,u,v))
    return ans


def shadows(n, P, H, marks, V, m, stats):
    faces = defaultdict(set)
    cost = Counter()
    for x,t,d,u,v in triples(n, P, marks):
        faces[u,v].add((x,t,d))
        for slot, pos in enumerate(((t,v),(u,v),(u,d))):
            cost[slot,x,pos] += 1
        stats["old triangles"] += 1
    assert max(cost.values(), default=0) <= n
    cost.clear()
    light, heavy = 0, 0
    for (u,v), fam in faces.items():
        f1, f2, f3 = [{w[:i]+w[i+1:] for w in fam} for i in range(3)]
        assert len(fam) == len(f1) == len(f2) == len(f3)
        for t,d in f1:
            x = H[t,d]
            for b in range(n):
                if (b,d) not in f2 or (b,t) not in f3:
                    continue
                assert (x,t,d) in fam
                stats["shadow lifts"] += 1
                stats["new diagonals"] += int(x != b)
                for slot, (p,z) in enumerate(((t,v),(u,v),(u,d))):
                    assert (x,p,z) in marks and (b,p,z) in marks
                    if 2*m[V[x,p,z],V[b,p,z]] < n:
                        cost[slot,x,b,p,z] += 1
                        light += 1
                        break
                else:
                    heavy += 1
    assert max(cost.values(), default=0) <= n
    stats["heavy"] += heavy
    stats["charged light"] += light


def support(cells, stats):
    A,B,C,D,E,J = cells
    deg, signed = Counter(), Counter()
    for w, sign in zip(cells, (1,-1,1,-1,-1,1)):
        for i,v in enumerate(w):
            deg[i,v] += 1
            signed[i,v] += sign
    assert len(deg) == 10 and Counter(deg.values()) == {1:2,2:8}
    assert {k:v for k,v in signed.items() if v} == {
        (0,A[0]):2,(0,B[0]):-2,(0,E[0]):-1,(0,J[0]):1}
    edges = {(i,j) for i,j in combinations(range(6),2)
             if any(p == q for p,q in zip(cells[i],cells[j]))}
    assert edges == {(0,1),(2,3),(0,2),(0,4),(2,4),(1,3),(1,5),(3,5)}
    for sub in combinations(cells,4):
        assert len({(i,v) for w in sub for i,v in enumerate(w)}) >= 8
    stats["six records"] += 1


def check(n, cells, rng, stats):
    P,T,H,adj = grid(n, cells)
    V = {(x,t,d):end for (t,d),neigh in adj.items() for end,x in neigh.items()}
    m = Counter((a,b) for neigh in adj.values() for a,b in product(neigh,repeat=2))
    table = set(cells)
    actual = {k for k,end in V.items() if end in H}
    owner = {k:H[V[k]] for k in actual}
    tips = Counter((h,t,d) for (x,t,d),h in owner.items())
    chosen = {}
    for h,t,d in tips:
        if 3*tips[h,t,d] >= n:
            chosen.setdefault((t,d), []).append(h)
    assert max(map(len,chosen.values()), default=0) <= 3
    pick = {w:rng.choice(v) for w,v in chosen.items()}
    pruned = {k for k,h in owner.items() if pick.get(k[1:]) == h}
    for marks in (actual, {k for k in V if rng.randrange(5)}, pruned):
        shadows(n,P,H,marks,V,m,stats)
    assert triples(n,P,actual) == {
        (x,t,d,T[x,r],P[x,c]) for x,t,d in cells for c,r in H
        if (x,c) in P and (x,r) in T and (c,d) in H and (t,r) in H}
    costs = Counter()
    sets = Counter()
    for (t,d),neigh in adj.items():
        for (c,r),(y,s) in product(neigh,repeat=2):
            if (c,r) not in H or (y,s) not in H:
                continue
            h,j = H[c,r],H[y,s]
            x,b = neigh[c,r],neigh[y,s]
            if (x,t,d) in pruned and (b,t,d) in pruned:
                assert h == j
            if h == j or x == b or t in (c,y) or h == b or j == x:
                continue
            w = ((x,t,r),(b,t,s),(x,c,d),(b,y,d),(h,c,r),(j,y,s))
            assert set(w) <= table
            sets[frozenset(w)] += 1
            for i,edge in enumerate(w):
                costs[i,edge] += 1
            support(w,stats)
    assert max(costs.values(), default=0) <= n*n
    assert max(sets.values(), default=0) <= 720
    stats["six sets"] += len(sets)
    stats["boards"] += 1


def main():
    stats = Counter()
    rng = Random(231380)
    for n in range(2,9):
        tab = [(x,y,(x+y)%n) for x,y in product(range(n), repeat=2)]
        check(n, tab, rng, stats)
        if n in (2,4,8):
            check(n, [(x,y,x^y) for x,y,z in tab], rng, stats)
        for _ in range(4):
            check(n,[w for w in tab if rng.randrange(5)],rng,stats)
            candidates = list(product(range(n), repeat=3))
            rng.shuffle(candidates)
            used, cells = set(), []
            for t in candidates:
                pairs = {(j,t[:j]+t[j+1:]) for j in range(3)}
                if used.isdisjoint(pairs):
                    cells.append(t)
                    used.update(pairs)
            check(n,cells,rng,stats)
    assert min(stats.values()) > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
