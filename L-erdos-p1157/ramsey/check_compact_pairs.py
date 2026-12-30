"""Finite audit of the varying masks, relative activation and final triangle count."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

from check_isolated_arcs import systems


def audit(n, edges, rng, stats):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    M = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for x,b,t in edges:
        P[b][x], T[b][t], M[t][x], g[x][t] = t,x,b,1
    for rate in (2,3,4):
        # Relations vary with the letter and need not be symmetric.
        rel = [[{j for j in X if t in T[j] and rng.randrange(4)<rate}
                for i in X] for t in X]
        lists = defaultdict(list)
        for x,j,t in edges:
            for i,v in entries_at_row(x,P):
                if t in T[i] and j in rel[t][i]:
                    a = T[i][t]
                    lists[a,j,v].append((t,i,x))
        tables = defaultdict(list)
        for (a,j,v),L in lists.items():
            for (t,i,x),(u,l,p) in product(L,repeat=2):
                if p not in P[i]:
                    continue
                w = P[i][p]
                assert M[u][T[i][t]] == l and T[j][u]==p and T[j][t]==x
                J = rel[t][i] & rel[u][l]
                assert j in J
                stats['records'] += 1
                for k in J:
                    if p in P[k]:
                        left, right = g[T[k][u]][v], g[T[k][t]][w]
                        mid = g[a][P[k][p]]
                        assert int(left!=right)<=int(left==mid)+int(right==mid)
                        stats['endpoint_tests'] += 1
                if g[p][v]!=g[x][w]:
                    B = {k for k in J if g[T[k][u]][v]!=g[T[k][t]][w]}
                    tables[t,u].append((i,j,v,w,B))
        for (t,u),table in tables.items():
            assert all(len({(q[h],q[k]) for q in table})==len(table)
                       for h,k in ((0,1),(1,2),(1,3),(0,2),(0,3)))
            nb = defaultdict(set)
            last = defaultdict(set)
            for i,j,v,w,B in table:
                nb[i].add(j)
                last[v,w].add(j)
                assert j in B
            for i,j,v,w,B in table:
                assert nb[i] & last[v,w] <= B
                stats['triangles'] += len(nb[i] & last[v,w])
                stats['diagonals'] += 1
            stats['tables'] += 1
    # General graphs with repeated and shared labels. A rectangle has four
    # positions even when its rows or columns are equal.
    for rate in (2,3,4):
        cells = {(v,j):(v+j)%n for v,j in product(X,repeat=2) if rng.randrange(4)<rate}
        A = {r for r in X if rng.randrange(3)}
        active = [{w for w in T[y] if T[y][w] in A} for y in X]
        probs = [sum(w in a for a in active) for w in X]
        labels = Counter()
        joint = Counter()
        expected = 0
        for v,V,j,J in product(X,repeat=4):
            keys = ((v,j),(v,J),(V,j),(V,J))
            if not all(key in cells for key in keys):
                continue
            q,b,c,d = [cells[key] for key in keys]
            labels[q] += 1
            expected += probs[q]*probs[b]*probs[c]*probs[d]
            for y,U in enumerate(active):
                if q in U and b in U and c in U and d in U:
                    joint[q,y] += 1
        total = sum(labels.values())
        if not total:
            continue
        activated = sum(joint.values())
        assert activated*n**3>=expected
        glue = sum(F(cnt*cnt,labels[q]) for (q,y),cnt in joint.items())
        assert glue*n*total>=activated**2
        stats['jensen'] += 1
        stats['rectangles'] += total
        stats['strict'] += int(activated*n**3>expected)


def entries_at_row(x,P):
    return ((i,row[x]) for i,row in enumerate(P) if x in row)


def check_traces(stats):
    # All families on four columns. The q sampled rows in the proof have
    # pairwise different traces, so we may test sets rather than multisets.
    m = 4
    for family in range(1 << (1 << m)):
        rows = [r for r in range(1 << m) if (family >> r) & 1]
        dim = -1
        for mask in range(1 << m):
            if bin(mask).count("1") <= dim:
                continue
            if len({r & mask for r in rows}) == 1 << bin(mask).count("1"):
                dim = bin(mask).count("1")
        assert len(rows) <= sum(comb(m,i) for i in range(dim+1))
        stats['families'] += 1
    for b in range(1,m+1):
        for a in range(1,(1 << (m-b))+1):
            k = b + (a-1).bit_length()
            for C in product(range(1 << b), repeat=a):
                tags = [r | (i << b) for i,r in enumerate(C)]
                assert max(tags) < (1 << k) and len(set(tags)) == a
                assert tuple(t % (1 << b) for t in tags) == C
                stats['tag_tests'] += 1


if __name__ == "__main__":
    rng = Random(1157209)
    stats = Counter()
    for n,E in systems():
        audit(n,E,rng,stats)
    # Synthetic matching tables force off-diagonal triangles in the last step.
    for n in range(3,18):
        for trial in range(10):
            nb, last, J, B = (defaultdict(set) for _ in range(4))
            records = [(i,j,(i+j)%n,(i+j+trial)%n) for i,j in product(range(n),repeat=2)
                       if rng.randrange(3)]
            for i,j,v,w in records:
                nb[i].add(j)
                last[v,w].add(j)
                J[i].update({j,rng.randrange(n)})
                B[v,w].update({j,rng.randrange(n)})
            for i,j,v,w in records:
                C = nb[i] & last[v,w]
                assert j in C and C <= (J[i]&B[v,w])
                stats['synthetic_off_diagonal'] += len(C)-1
    assert stats['synthetic_off_diagonal']>0
    check_traces(stats)
    print(dict(stats))
