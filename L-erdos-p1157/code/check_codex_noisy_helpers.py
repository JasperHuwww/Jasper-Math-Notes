"""Exact integer checks of two-link moments, sign-test load, and label-cube counts."""
from itertools import product, permutations
from collections import Counter
from random import Random
from check_codex_star_orbits import T,H


def two_links(t):
    n = len(t)
    v = range(n)
    rows, cols = [[set() for _ in v] for _ in range(2)]
    for x,z in product(v,repeat=2):
        a = t[x][z]
        if a is None:
            continue
        for y in v:
            if x == y or t[y][z] is None:
                continue
            b = t[y][z]
            if any(t[x][w] == b and t[y][w] == a for w in v):
                cols[z].add((a,b))
                rows[x].add((a,b))
    cr = Counter(ab for g in rows for ab in g)
    cc = Counter(ab for g in cols for ab in g)
    assert cr == cc
    first = sum(cr.values())
    second = sum(x*x for x in cr.values())
    degrees = tri = 0
    for g in rows+cols:
        adj = [{b for a,b in g if a == i} for i in v]
        degrees += sum(len(s)**2 for s in adj)
        tri += sum(len(adj[a]&adj[b]) for a,b in g)
    ks = kr = both = 0
    for x,z in product(v,repeat=2):
        i = t[x][z]
        R,S = rows[x],cols[z]
        U = {j for a,j in R if a == i}
        assert U == {j for a,j in S if a == i}
        ks += 2*len(U)*(n-len(U))
        kr += sum((a in U) != (b in U) for g in (R,S) for a,b in g)
        both += len(R&S)
    assert both == second
    assert ks == 2*first*n-degrees and kr == 2*degrees-2*tri
    assert second >= 3*degrees-2*n*first-2*tri
    assert n**2*degrees >= 2*first**2
    return second == 3*degrees-2*n*first-2*tri


def full(t,sign):
    n = len(t)
    v = range(n)
    rows = [[t[x].index(i) for x in v] for i in v]
    cols = [[r.index(j) for j in v] for r in rows]
    loads = Counter()
    for x,u,z,w in product(v,repeat=4):
        a,b,c,d = t[x][z],t[u][z],t[u][w],t[x][w]
        if len({a,b,c,d})<4:
            continue
        r = cols[c][rows[b][x]]
        assert a != b and u != x and r != u and r != x
        for j,key in enumerate(((b,u,x),(c,u,r),(d,x,r))):
            loads[j,key] += 1
    assert max(loads.values(),default=0)<=n
    agreements = Counter()
    for p,q,r in product(v,repeat=3):
        counts = Counter(t[cols[p][rows[q][cols[r][j]]]][j] for j in v)
        agreements[max(counts.values())] += 1
    E=0
    for i in v:
        for x,y in permutations(v,2):
            z,w=rows[i][x],rows[i][y]
            E += sign[x][z]*sign[x][w]*sign[y][z]*sign[y][w] == 1
    for miss in range((n-1)//15+1):
        good = sum(c for a,c in agreements.items() if n-a <= miss)
        assert 31*(E+n*n)*n**25 >= (n-miss)*(n-15*miss)**3*good**8
    return len(loads),max(loads.values(),default=0),agreements[n],E


if __name__ == "__main__":
    rng=Random(730)
    cases=tight=keys=0
    for n in (1,2,3,4,5,7,8,12,16):
        for j in range(64):
            base = [list(range(n)) for _ in range(n)]
            for x,z in product(range(n),repeat=2):
                use = (x^z) if n in (2,4,8,16) and j%2 else (x+z)%n
                base[x][z] = use if j<2 or rng.randrange(64)>=j else None
            cases+=1
            tight += two_links(base)
            if j<2:
                sig = [[rng.choice([-1,1]) for _ in range(n)] for _ in range(n)]
                keys+=full(base,sig)[0]
    for n in (4,8,16):
        t = [[T[x].index(z) for z in range(n)] for x in range(n)]
        two_links(t)
        out=full(t,H)
        keys+=out[0]
        print("star",n,out)
    print("moment checks",cases+3,"tight on cyclic/binary",tight,"failure keys",keys)
