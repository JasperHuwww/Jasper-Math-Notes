"""Exact tests of the group fibres, box loads and restoration of pages."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

out = Counter()
rng = Random(7885454)


def group(p, name):
    n = len(p)
    e = next(i for i in range(n) if p[i] == list(range(n)))
    inv = [v.index(e) for v in p]
    cls = {frozenset(p[p[i][j]][inv[i]] for i in range(n)) for j in range(n)}
    T = [(a,b,inv[p[a][b]]) for a,b in product(range(n),repeat=2)]
    for a,b,c in T:
        seen = 0
        for d,u,f in T:
            x,y,z = inv[p[b][f]],inv[p[c][d]],inv[p[a][u]]
            # Normalization at the first centre.
            D = p[d][inv[a]]
            E = p[p[a][u]][c]
            F = p[inv[c]][f]
            assert p[p[D][E]][F] == e
            assert p[x][inv[a]] == p[D][E]
            assert p[p[a][y]][c] == inv[D]
            assert p[inv[c]][z] == inv[E]
            ok = p[p[x][y]][z] == e
            assert ok == (p[D][E] == p[E][D])
            seen += ok
            out["ordered pairs of centres"] += 1
        assert seen == n*len(cls)
    for i,j,t,l in product(range(n),repeat=4):
        s,a,b,c = (inv[p[u][v]] for u,v in [(i,j),(i,t),(l,t),(l,j)])
        assert p[p[c][inv[b]]][a] == s
        if p[p[a][inv[b]]][c] != s:
            out["reversed products rejected"] += 1
        out["projected page words"] += 1
    print(name,n,len(cls))
    return inv


def lift(P, r):
    m = len(P)
    inv = group(P, "name group")
    n = m*r
    T = []
    for a,b in product(range(m), repeat=2):
        c = inv[P[a][b]]
        perm = [rng.sample(range(r), r) for _ in range(3)]
        for i,j in product(range(r),repeat=2):
            T.append((a*r+perm[0][i], b*r+perm[1][j], c*r+perm[2][(i+j)%r]))
    for control in [1, .83]:
        M = {(y,z):x for x,y,z in T if rng.random() <= control}
        blocks = defaultdict(list)
        for (l,t),b in M.items():
            for a0,w in product(range(n), repeat=2):
                if (a0,t) not in M or (l,w) not in M or (a0,w) not in M:
                    continue
                s,a,c = M[a0,w],M[a0,t],M[l,w]
                assert s//r == P[P[c//r][inv[b//r]]][a//r]
                blocks[b,s//r,a//r,c//r].append((s,a,c,t))
        assert len(blocks) <= n*m*m
        for K, tuples in blocks.items():
            faces = [Counter(v[:j]+v[j+1:] for v in tuples) for j in range(4)]
            assert all(max(F.values()) == 1 for F in faces[:3])
            assert max(faces[3].values()) <= n
            if control == 1:
                assert len(tuples) == r*r*n
            total = 0
            for s,a,c in faces[3]:
                for t in range(n):
                    if (a,c,t) in faces[0] and (s,c,t) in faces[1] and (s,a,t) in faces[2]:
                        total += faces[3][s,a,c]
            assert total >= len(tuples)
            out["retained faces checked"] += len(tuples)
            out["restored page choices"] += total
        out["boxes"] += len(blocks)


S3 = list(permutations(range(3)))
PS = [[S3.index(tuple(p[t] for t in q)) for q in S3] for p in S3]
lift(PS, 2)
lift([[(a+b)%3 for b in range(3)] for a in range(3)],3)
for m in (3,4,5,7):
    G = list(product(range(m), range(2)))
    group([[G.index(((i+(-1)**a*j)%m, a ^ b)) for j,b in G]
           for i,a in G], "dihedral")
assert out["reversed products rejected"] > 0
print(out)
