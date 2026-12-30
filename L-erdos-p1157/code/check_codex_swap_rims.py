"""Finite accounting for swap-rims.md, without an asymptotic inference."""
from collections import Counter, defaultdict
from itertools import product, permutations
from fractions import Fraction
from random import Random

rng = Random(401)
counts = Counter()


def links(n, table):
    # Rows and columns have independent names even when equal as integers.
    moves = defaultdict(dict)
    for (a, v), x in table.items():
        for (u, b), y in table.items():
            if x == y and a != u:
                moves[a, b][u, v] = x
    for q, nbr in moves.items():
        for axis in (0, 1):
            assert len({p[axis] for p in nbr}) == len(nbr)
        assert len(set(nbr.values())) == len(nbr)
    turns = defaultdict(list)
    for p, nbr in moves.items():
        for q, i in permutations(nbr, 2):
            c = i[0], q[1]
            if q in table and i in table and c in table:
                syms = [table[q], table[i], table[c], nbr[q], nbr[i]]
                if len(set(syms)) == 5:
                    turns[q, i].append(p)
    for (q, i), ps in turns.items():
        for p in ps:
            lost = 0
            for j in ps:
                if j == p:
                    continue
                assert all(len(set(x)) == 4 for x in zip(q, p, i, j))
                labels = [moves[x][y] for x, y in ((q,p),(p,i),(i,j),(j,q))]
                assert not set(labels) & {table[q], table[i], table[i[0],q[1]]}
                assert all(x != y for x,y in zip(labels,labels[1:]+labels[:1]))
                if len(set(labels)) != 4:
                    lost += 1
                counts["turn pairs"] += 1
            assert lost <= 2
            counts["opposite exclusions"] += 1


def walk_test(n, k):
    graph = defaultdict(list)
    for i, j in product(range(n),repeat=2):
        if rng.randrange(5):
            graph[i].append(j+n)
            graph[j+n].append(i)
    if not graph:
        return
    m = min(map(len, graph.values()))
    def wt(v):
        a = 1
        for x in v:
            a *= len(graph[x])
        return Fraction(1, a)
    def cycles(t):
        def rec(v):
            if len(v) == t:
                if v[0] in graph[v[-1]]:
                    yield v
                return
            for y in graph[v[-1]]:
                yield from rec(v+(y,))
        for x in graph:
            yield from rec((x,))
    tr = sum(wt(v) for v in cycles(2*k-2))
    total = bad = one = 0
    def hit(v):
        return (v[0] in v[1:k+2] or
                (v[0]+v[1])%n in {(x+y)%n for x,y in zip(v[1:k+1], v[2:k+2])})
    for v in cycles(2*k):
        w = wt(v)
        total += w
        if hit(v):
            one += w
        letters = {(x+y)%n for x,y in zip(v,v[1:]+v[:1])}
        if len(set(v)) < 2*k or len(letters) < 2*k:
            bad += w
            assert any(hit(s[i:]+s[:i]) for s in (v,v[::-1]) for i in range(len(s)))
        counts["walks"] += 1
    assert total >= 1
    assert bad <= 4*k*one
    assert m*one**2 <= 2*k*total*tr
    assert m*tr**(k-1) <= 2*n*total**(k-2)
    counts["weighted comparisons"] += 1


def check_cells(edges, extra):
    # Positions are integers i at (i,i), and the containing table is addition.
    # This can realise repeated rim letters while keeping the five other roles apart.
    assert len(set(edges)) == len({tuple(sorted(x)) for x in edges}) == len(edges)
    arms = {(x,y,x+y) for i,j in edges for x,y in ((i,j),(j,i))}
    assert len(arms) == 2*len(edges)
    for t in range(len(extra)+1):
        ss = arms | {(x,y,x+y) for x,y in extra[:t]}
        assert len(ss) == len(arms)+t
        assert sum(len(set(x)) for x in zip(*ss)) == len(ss)+3
        counts["exact sizes"] += 1
    return arms


def exact(k):
    z = [10**i for i in range(2*k+20)]
    q, p = z[:2]
    left, right = z[2:2+k], z[2+k:2+2*k]
    rim = [(i,j) for i, a in enumerate(left)
           for i,j in ((a,right[i]),(a,right[(i+1)%k]))]
    assert len({i+j for i,j in rim}) == 2*k
    edges = [(q,p)]+[(p,i) for i in left]+[(q,j) for j in right]+rim
    for b in range(7):
        assert len(edges) == 4*k+1+2*b
        check_cells(edges,[(q,q),(left[0],left[0]),(left[0],q)])
        u = z[2*k+2+b]
        edges += [(q,u),(left[0],u)]


def repeated():
    q,p = 100000,500000
    # Several disjoint components, including a partial cycle after a completed one.
    li = list(range(1,801))
    def component(o):
        l = li[o:o+7]
        r = [3000+i for i in l]
        first = [(l[0],r[0]),(l[1],r[0]),(l[1],r[1]),(l[0],r[1])]
        tree = [(i,r[0]) for i in l[2:]] + [(l[0],j) for j in r[2:]]
        rest = sorted(set(product(l,r))-set(first+tree))
        rng.shuffle(rest)
        return first+tree+rest
    order = sum((component(10*i) for i in range(4)),[])
    last = None
    for r in range(9,len(order)+1):
        rim = order[:r]
        z = len({i+j for i,j in rim})
        assert z < r
        l = {i for i,j in rim}
        rr = {j for i,j in rim}
        assert len(l) >= 5 and len(l)+len(rr) <= r
        t = 2*r-z
        padding = [i for i in li if i not in l][:t-len(l)-len(rr)]
        l.update(padding)
        assert len(l)+len(rr) == t
        edges = [(q,p)]+[(p,i) for i in l]+[(q,j) for j in rr]+rim
        if last is not None:
            assert 2*len(edges)-last in (4,6)
        last = 2*len(edges)
        assert last == 2+6*r-2*z
        arms = check_cells(edges, [(i,q) for i in sorted(l)[:5]])
        assert {(x,y) for x,y,u in arms if x in l and y in rr} == set(rim)
        assert len({x+y for x,y in edges}) == 1+t+z
        counts["repeated prefixes"] += 1
        if r % 49 == 1:
            counts["partial new components"] += 1


if __name__ == "__main__":
    for n in range(5,12):
        for p in (1, .95, .75, .6):
            a = rng.sample(range(n),n)
            b = rng.sample(range(n),n)
            links(n,{(i,j):(a[i]+b[j])%n for i,j in product(range(n),repeat=2)
                      if rng.random()<p})
    for k in (2,3,4):
        for n in (3,4):
            for _ in range(3):
                walk_test(n,k)
    for k in range(2,30):
        exact(k)
    for _ in range(3):
        repeated()
    print(dict(counts))
