"""Exact finite checks of one marked edge, four marks and the binary example."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_isolated_arcs import systems, latin_hist


def check(n, edges, rng, counts, binary=False):
    X = range(n)
    E = set(edges)
    cell = {(i,t):s for i,s,t in edges}
    rows = [dict() for _ in X]
    pivots = [dict() for _ in X]
    for i,s,t in edges:
        rows[i][s] = t
        pivots[t][s] = i
    octs = sum(r*r for r in latin_hist(n,edges).values())
    for trial in range(3):
        B = {e for e in E if rng.randrange(4)<=trial}
        sub = latin_hist(n,B)
        BO = sum(r*r for r in sub.values())
        if binary:
            assert len(B)**8 <= n**11*BO
            assert all(a^b^c^d==0 for a,b,c,d in sub)
            counts["binary_subtables"] += 1
        tables = [Counter() for _ in range(3)]
        for r,b,t in edges:
            for s,c in rows[r].items():
                if s not in pivots[t]:
                    continue
                a = pivots[t][s]
                for i,e in enumerate(((a,s,t),(r,b,t),(r,s,c))):
                    if e in B:
                        tables[i][a,b,c] += 1
        for table in tables:
            moment = sum(m*m for m in table.values())
            assert moment**4 <= n**6*BO*octs
            counts["marked_moments"] += 1
        marks = [E if trial==0 else {e for e in E if rng.randrange(4)}
                 for _ in range(4)]
        if trial==2:
            S = {s for s in X if s%2==0}
            marks = [{e for e in E if (e[1] in S)==(i==0)} for i in range(4)]
        rec = defaultdict(list)
        for y,x,u,w in product(X,repeat=4):
            if not all((i,t) in cell and (i,cell[i,t],t) in M
                       for (i,t),M in zip(((y,u),(y,w),(x,u),(x,w)),marks)):
                continue
            key = cell[y,u],cell[y,w],cell[x,u],cell[x,w]
            rec[key].append((y,x,u,w))
        total = active = both = half = 0
        err1 = Counter()
        err2 = Counter()
        for (s,c,b,d), L in rec.items():
            a = sum(s in rows[x] and s in pivots[w] for y,x,u,w in L)
            if binary and trial==2:
                raise AssertionError("odd binary cut")
            total += len(L)**2
            active += len(L)*a
            both += a*a
            for (y,x,u,w),(Y,Z,U,W) in product(L,repeat=2):
                F = int(s in rows[x])
                H = int(s in pivots[w])
                half += H
                err1[u,w,U,W] += (2*F-1)*H
                err2[y,x,Y,Z] += 2*H-1
        assert sum(err1.values()) == 2*active-half
        assert sum(err2.values()) == 2*half-total
        assert abs(4*active-total) <= 2*sum(map(abs,err1.values()))+sum(map(abs,err2.values()))
        assert 16*both >= 8*active-total
        counts["mark_systems"] += 1
        counts["weighted_octahedra"] += total
        counts["active_copies"] += active
        counts["both_active"] += both
        if trial==2:
            counts["odd"] += total


if __name__ == "__main__":
    rng = Random(1157208)
    counts = Counter()
    for n,E in systems():
        check(n,E,rng,counts)
    for n in (2,4,8):
        for j in range(1,7):
            E = [(x,x^t,t) for x,t in product(range(n),repeat=2) if rng.randrange(6)<j]
            check(n,E,rng,counts,True)
    print(dict(counts))
