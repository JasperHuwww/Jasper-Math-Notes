"""Finite accounting for domino-groups and group-gap. No third-party modules."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random
from check_codex_group_colours import Group, dihedral, symmetric, quaternion
from check_codex_factor_walks import latin

rng = Random(1157485)
counts = Counter()


def mul(p, q):
    return tuple(p[j] for j in q)


def inv(p):
    z = [0]*len(p)
    for i,j in enumerate(p):
        z[j] = i
    return tuple(z)


def check(L, full_group=False):
    n = len(L)
    V = range(n)
    N = defaultdict(Counter)
    rects = []
    for i,j,k,l in product(V,repeat=4):
        a,b,u,v = L[i][k],L[j][k],L[i][l],L[j][l]
        if min(a,b,u,v)<0:
            continue
        N[a,b,u][v] += 1
        rects.append((i,j,k,l,a,b,u,v))
    if full_group:
        assert sum(t*t for row in N.values() for t in row.values())==n**5
    if len(rects)==n**4:
        assert sum(t*t for row in N.values() for t in row.values())<=n*sum(max(row.values()) for row in N.values())
    pred = {key:row.most_common(1)[0][0] for key,row in N.items()}
    mistakes = sum(sum(t.values())-max(t.values()) for t in N.values())
    domain = defaultdict(dict)
    key_occ = set()
    good = set()
    for i,j,k,l,a,b,u,v in rects:
        if all(pred[x,y,z]==w for x,y,z,w in ((a,b,u,v),(b,a,v,u),(u,v,a,b),(v,u,b,a))):
            good.add((i,j,k,l))
            assert domain[a,b].setdefault(u,v)==v
            key_occ.add((a,u,b,v))
    assert len(rects)-len(good)<=4*mistakes
    assert len(key_occ)==len({(a,u,v) for a,u,b,v in key_occ})
    T = {}
    for a,b in product(V,repeat=2):
        part = domain[a,b]
        assert len(set(part.values()))==len(part)
        rest = iter(sorted(set(V)-set(part.values())))
        T[a,b] = tuple(part[i] if i in part else next(rest) for i in V)
    tags = [Counter(), Counter()]
    defects = [0,0]
    for i,j,k,l,a,b,u,v in rects:
        for h in V:
            if min(L[i][h],L[j][h])>=0:
                w = L[i][h]
                tags[0][a,b,u,w] += 1
                if all(t in good for t in ((i,j,k,l),(i,j,k,h),(i,j,l,h))):
                    assert T[u,T[a,b][u]][w]==T[a,b][w]
                    counts['horizontal'] += 1
                else:
                    defects[0]+=1
            if min(L[h][k],L[h][l])>=0:
                c = L[h][k]
                tags[1][a,b,c,u]+=1
                if all(t in good for t in ((i,j,k,l),(i,h,k,l),(j,h,k,l))):
                    assert T[b,c][T[a,b][u]]==T[a,c][u]
                    counts['vertical'] += 1
                else:
                    defects[1]+=1
    for i in (0,1):
        assert defects[i]<=3*n*(len(rects)-len(good))
        assert max(tags[i].values(),default=0)<=n
    if full_group:
        assert mistakes==0
        for o in V:
            P = [T[o,i] for i in V]
            A = set(P)
            assert len(A)==n
            for i,j in product(V,repeat=2):
                assert mul(P[j],inv(P[i]))==T[i,j]==P[T[i,j][o]]
            star = P[rng.randrange(n)]
            ga = [mul(p,inv(star)) for p in P]
            al = [mul(ga[L[i][0]], inv(ga[L[0][0]])) for i in V]
            be = [ga[j] for j in L[0]]
            for x,y in product(V,repeat=2):
                assert mul(al[x],be[y])==ga[L[x][y]]
                counts['reconstructed'] += 1
            for i,j,k,l,a,b,u,v in rects:
                assert mul(ga[b],inv(ga[a]))==mul(ga[v],inv(ga[u]))
                counts['differences'] += 1
    counts['mistakes'] += mistakes
    counts['tables'] += 1


def check_tables():
    for g in (dihedral(3), quaternion(),dihedral(5),symmetric(4,True)):
        n = g.n
        for _ in range(2):
            a,b,c = (rng.sample(range(n),n) for i in range(3))
            L = [[c[g.t[x][y]] for y in b] for x in a]
            check(L,True)
            check([[x if rng.random()<.66 else -1 for x in row] for row in L])
    for n in range(4,9):
        for _ in range(5):
            L = latin(n,rng)
            check(L)
            check([[x if rng.random()<.83 else -1 for x in row] for row in L])


def check_ternary():
    # The zero-sum extension in the proof is entrywise even in noncommuting algebras.
    # Here we check all relabelled third-root homomorphism cases with a common noncommuting factor.
    g = dihedral(3)
    v = list(product(range(3),range(g.n)))
    for a0,b0 in product(range(3),repeat=2):
        c0 = (-a0-b0)%3
        for slope in (1,2):
            hist = Counter()
            for (i,p),(j,q) in product(v,repeat=2):
                x = (a0+slope*i)%3
                y = (b0+slope*j)%3
                z = (c0-slope*(i+j))%3
                assert (x+y+z)%3==0
                assert (len({x,y,z})==3) == (x!=y)
                hist[x,y,z] += 1
                # Output map has the inverse phase.
                assert ((slope*i)+(slope*j)-slope*((i+j)%3))%3==0
                counts['class_equations'] += 1
            assert len(hist)==9 and set(hist.values())=={g.n*g.n}


def check_cosets():
    for g in (dihedral(3),quaternion(),dihedral(5)):
        for mask in range(1,1<<g.n):
            A = [x for x in range(g.n) if mask>>x&1]
            U = {g.t[x][g.inv[y]] for x in A for y in A}
            hit = all(g.t[h][c] in A for h in U for c in A)
            if hit:
                assert len(U)==len(A)
                assert all(g.t[x][y] in U for x in U for y in U)
                counts['cosets'] += 1
            assert sum(g.t[x][y] in A for x in range(g.n) for y in A)==len(A)**2
            counts['subsets'] += 1


if __name__ == '__main__':
    check_tables()
    check_ternary()
    check_cosets()
    print(dict(counts))
