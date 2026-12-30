"""Local exact tests of shared-tests.md with exceptions on arbitrary partial Latin squares."""
from collections import defaultdict, Counter
from itertools import product
from random import Random

counts = Counter()


def trial(n, E, marks):
    P = {(s,x):t for x,s,t in E}
    T = {(s,t):x for x,s,t in E}
    G = {(x,t) for x,s,t in E}
    assert len(P) == len(T) == len(G) == len(E)
    rows = {b:{p:P[b,p] for p in range(n) if (b,p) in P} for b in range(n)}
    groups = defaultdict(dict)
    for a,s,t in marks:
        for b in range(n):
            if (b,a) in P or (b,t) not in T:
                continue
            r = T[b,t]
            if (r,b,t) not in marks or (s,r) not in P:
                continue
            c = P[s,r]
            if (a,c) in G or (b,c) in T:
                continue
            groups[a,b,c][s] = r,t
    col = Counter()
    seen = set()
    for (a,b,c),rep in groups.items():
        A = rows[b]
        assert len({r for r,t in rep.values()}) == len({t for r,t in rep.values()}) == len(rep)
        counts['outer'] += 1
        counts['multiple'] += (len(rep)>1)
        B = {p for p,z in A.items() if ((p,c) in G) != ((a,z) in G)}
        corrected = baseline = cost = 0
        row_aux = defaultdict(set)
        col_aux = defaultdict(set)
        for s,(r,t) in rep.items():
            col[b,s] += 1
            assert (b,s,r) not in seen
            seen.add((b,s,r))
            cc = sum((s,p) in P and (s,z) in T for p,z in A.items())
            assert cc >= col[b,s]
            baseline += cc*len(B)
            for p in B:
                z = A[p]
                I,L,X,Y = (s,p) in P,(s,z) in T,(p,t) in G,(r,z) in G
                bad = X==Y or (I and X) or (L and Y)
                corrected += int(I and L)*len(A)-cc
                cost += bad*len(A)
                counts['cells'] += 1
                if bad:
                    continue
                assert not (I and L)
                if I or L:
                    assert (I,L,X,Y) in [(1,0,0,1),(0,1,1,0)]
                    counts['opposite'] += 1
                if not I or (p,c) in G:
                    continue
                u = P[s,p]
                if (b,u) not in T or (a,u) not in G or (r,u) not in G:
                    continue
                q = T[b,u]
                assert A[q] == u and (s,u) in T
                # Explicitly charge the failed second comparison at q.
                if ((q,c) in G) != ((a,u) in G):
                    counts['failed_second'] += 1
                    continue
                assert (a,A[q]) in G and (q,c) in G
                assert q not in row_aux[p] and q not in col_aux[s]
                row_aux[p].add(q)
                col_aux[s].add(q)
                assert T[s,A[q]]==p
                counts['aux'] += 1
        assert -baseline <= corrected <= -baseline+cost
    counts['systems'] += 1


rng = Random(13473)
for n in [8,12,15,20,25]:
    for j in range(24):
        E = [(a,s,(a+s)%n) for a,s in product(range(n),repeat=2) if rng.random()<0.54]
        D = {e for e in E if rng.random()<0.94}
        trial(n,E,D)
        trial(n,[(t,s,a) for a,s,t in E],{(t,s,a) for a,s,t in D})
assert counts['multiple'] and counts['aux'] and counts['failed_second']
print(dict(counts))
