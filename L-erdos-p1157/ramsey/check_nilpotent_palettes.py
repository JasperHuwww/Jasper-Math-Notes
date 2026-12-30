"""Finite structural checks for nilpotent-palettes.md. No recurrence assumption."""
from check_prism_chart import direct, quaternion
from check_product_steps import cyclic, dihedral, steps
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157765)
stats = Counter()


def heisenberg(p):
    elts = list(product(range(p),repeat=3))
    idx = {x:i for i,x in enumerate(elts)}
    return [[idx[(a+d)%p,(b+e)%p,(c+f+a*e)%p] for d,e,f in elts]
            for a,b,c in elts]


def central_series(T):
    n = len(T)
    part = {0}
    c = 0
    while len(part)<n:
        old = part
        part = {x for x in range(n) if all(
            any(T[T[y][x]][z] == T[x][y] for z in old) for y in range(n))}
        assert len(part)>len(old)
        c += 1
    return c


def lists(T, a):
    group, inv = steps(T)
    terms = [0]
    choice = a
    while choice is not None:
        nxt = terms[:]
        u = choice
        while u not in terms:
            new = [T[u][v] for v in terms]
            assert not set(new) & set(nxt)
            nxt.extend(new)
            u = T[u][choice]
        terms = nxt
        assert all(T[u][v] == T[v][u] and T[u][v] in terms
                   for u,v in product(terms,repeat=2))
        options = [x for x in group if x not in terms and
                   all(T[x][y]==T[y][x] for y in terms)]
        choice = rng.choice(options) if options else None
    assert terms[1]==a and len(set(terms))==len(terms)
    # Test the prefix sumsets before any row/column translations.
    for t in range(1,len(terms)+1):
        assert len({T[x][y] for x,y in product(terms[:t],repeat=2)}) <= 2*t-1
        stats["prefixes"] += 1
    return terms


def inspect(T):
    g,inv = steps(T)
    n = len(g)
    c = central_series(T)
    stats["hosts"] += 1
    for a in range(1,n):
        central = [x for x in g if T[a][x]==T[x][a]]
        assert n <= len(central)**c
        stats["centralizers"] += 1
        terms = lists(T,a)
        # Cycle length and actual translated positions.
        r,z = 1,a
        while z:
            r+=1
            z=T[z][a]
        x,y = rng.choice(g),rng.choice(g)
        rows = [T[x][inv[h]] for h in terms]
        cols = [T[y][h] for h in terms]
        fn = lambda i,j:(rows[i],cols[j],T[cols[j]][inv[rows[i]]])
        for h in range(4,2*len(terms)+1):
            t=(h+1)//2
            selected = [fn(i,j) for i in range(2) for j in range(t)]
            if h%2:
                diff = len(set(w[2] for w in selected))-len(set(w[2] for w in selected[:-1]))
                assert diff == int(t%r!=0)
                stats["last_removed"] += diff
                selected.pop()
            assert selected[0][:2] == (x,y) and T[inv[y]][selected[1][1]] == a
            assert len(set(selected))==h
            assert sum(len(set(v)) for v in zip(*selected)) <= h+3
            if t>r:
                stats["multiple_cosets"] += 1
            stats["two_rows"] += 1
        for t in range(2,len(terms)+1):
            labels = {fn(i,j)[2] for i,j in product(range(t),repeat=2)}
            assert len(labels) <= 2*t-1
            stats["compact"] += 1


def word_law(T):
    # A translator depending on all four increments, including the selected ones.
    G,I = steps(T)
    n=len(G)
    for indices in ((0,),(1,),(0,1)):
        cnt=Counter()
        for a,b,c,d in product(G,repeat=4):
            u,v = (a,b),(c,d)
            A,B = u[indices[0]],v[indices[0]]
            if len(indices)==2:
                A,B=T[A][b],T[B][d]
            tr = T[T[a][c]][I[d]]
            tc = T[b][T[I[a]][d]]
            for x,y in product(G,repeat=2):
                cnt[T[x][tr],T[y][tc],A,B]+=1
                stats["word_samples"] += 1
        assert len(cnt)==n**4 and set(cnt.values())=={n*n}


if __name__=="__main__":
    for T in (quaternion(),dihedral(4),dihedral(8),heisenberg(3),
              direct(cyclic(2),quaternion()),direct(heisenberg(2),cyclic(4)),
              direct(cyclic(4),cyclic(8)),cyclic(15)):
        inspect(T)
    word_law(quaternion())
    assert stats["multiple_cosets"] and stats["last_removed"]
    print(dict(stats))

