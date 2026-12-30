"""Exact finite counts for grid-crosses.md. No removal or asymptotic claim."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

rng = Random(1157269)
stats = Counter()


def direct_grids(E):
    result = set()
    for X in combinations(sorted({x for x, _ in E}), 3):
        for Y in combinations(sorted({y for _, y in E}), 3):
            for holes in permutations(Y):
                pairs = [(x,y) for x,i in zip(X,holes) for y in Y if i != y]
                if not all(p in E for p in pairs):
                    continue
                # A grid has three symbols each repeated on opposite edges.
                # Test its intersection graph independently.
                cells = [(*p,E[p]) for p in pairs]
                adj = [frozenset(j for j,t in enumerate(cells)
                                 if j != i and any(x == y for x,y in zip(s,t)))
                       for i,s in enumerate(cells)]
                if all(len(N) == 3 for N in adj) and len(set(adj)) == 2:
                    result.add(frozenset(pairs))
    return result


def trial(E, n, heavy):
    R = range(n)
    N = {(v,x):i for (x,i),v in E.items()}
    T = {(v,i):x for (x,i),v in E.items()}
    assert len(T) == len(E) == len(N)
    g = direct_grids(E)
    swaps = defaultdict(list)
    maps = {}
    grid_counts = Counter()
    W = Counter()
    for r,s in product(R, repeat=2):
        S = {x:N[E[x,s],r] for x in R if (x,s) in E and (E[x,s],r) in N}
        I = {j:x for x,j in S.items()}
        assert len(I) == len(S)
        maps[r,s] = S,I
        for (x,d),v in E.items():
            if d not in I or x not in S:
                continue
            y,e = I[d],S[x]
            if x == y or E.get((y,e)) != v:
                continue
            swaps[v,x].append(((r,s),y))
            W[v,x,y] += 1
            if r in (x,y) or s in (d,e):
                assert (r,s) in ((x,e),(y,d))
                stats["boundary_anchors"] += 1
                continue
            grid = frozenset(((x,d),(y,e),(x,s),(r,e),(y,s),(r,d)))
            assert grid in g
            grid_counts[grid] += 1
    assert set(grid_counts) == g and all(t == 6 for t in grid_counts.values())
    assert all(t == W[v,y,x] <= n for (v,x,y),t in W.items())
    stats["hosts"] += 1
    stats["grids"] += len(g)
    stats["swaps"] += sum(W.values())
    if not heavy:
        return
    triangles = sum(W[v,x,y]*W[v,y,z]*W[v,x,z] for v,x,y,z in product(R, repeat=4))
    faces = [Counter() for _ in range(4)]
    outputs = Counter()
    count = diag = 0
    for (a,d),v in E.items():
        for alpha,y in swaps[v,a]:
            for beta,x in swaps[v,y]:
                b = alpha,beta
                xb,ib = maps[beta][1][maps[alpha][0][a]],maps[beta][0][maps[alpha][1][d]]
                assert x == xb and (xb,ib) in E and E[xb,ib] == v
                for c,z in swaps[v,a]:
                    xc,ic = maps[c][1][d],maps[c][0][a]
                    assert z == xc and (xc,ic) in E and E[xc,ic] == v
                    if (xb,ic) not in E or (xc,ib) not in E:
                        continue
                    count += 1
                    if xb == xc:
                        diag += 1
                        assert ib == ic
                        for D,key in zip(faces,[(a,d,b),(a,d,c),(a,b,c),(d,b,c)]):
                            D[key] += 1
                    else:
                        outputs[v,x,z] += 1
                        assert ib != ic
                        span = 4+len({v,E[xb,ic],E[xc,ib]})
                        assert 6 <= span <= 7
    assert diag == triangles
    for D,cap in zip(faces,(n,n**3,1,1)):
        assert max(D.values(),default=0) <= cap
        stats["loaded_faces"] += len(D)
    assert max(outputs.values(),default=0) <= n**5
    # Compare against an independent enumeration from the output side.
    free = 0
    exp = {}
    for v,x,z in product(R, repeat=3):
        if (v,x) not in N or (v,z) not in N or x == z:
            continue
        if (x,N[v,z]) not in E or (z,N[v,x]) not in E:
            continue
        free += 1
        exp[v,x,z] = sum(W[v,a,y]*W[v,y,x]*W[v,a,z]
                         for a,y in product(R,repeat=2))
    assert outputs == Counter({k:t for k,t in exp.items() if t})
    assert count-diag <= free*n**5
    stats["tetra_tests"] += 1
    stats["degenerate"] += diag
    stats["proper"] += count-diag
    stats["outputs"] += len(outputs)
    stats["all_crosses"] += free


if __name__ == "__main__":
    for n in (2,3):
        pairs = list(product(range(n),repeat=2))
        for mask in range(1 << (n*n)):
            trial({p:sum(p)%n for j,p in enumerate(pairs) if mask >> j & 1}, n, True)
    for n in (4,5,6):
        for j in range(22):
            p,q,r = (list(range(n)) for _ in range(3))
            for s in (p,q,r):
                rng.shuffle(s)
            E = {(x,y):r[(p[x]+q[y])%n] for x,y in product(range(n),repeat=2)
                 if not j or rng.random() < 0.43+(j%5)*0.1}
            trial(E,n,n < 6 or j > 0)
    S = list(permutations(range(3)))
    perm = {(x,y):S.index(tuple(p[t] for t in q))
            for x,p in enumerate(S) for y,q in enumerate(S)}
    trial(perm,6,True)
    print(dict(stats))

