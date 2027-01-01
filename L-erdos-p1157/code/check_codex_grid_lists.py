"""Independent enumeration of the grid supply, collisions and word obstruction."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random


rng = Random(19719)
stats = Counter()


def check(T,n):
    F = {(a,b):c for a,b,c in T}
    G = {(a,c):b for a,b,c in T}
    H = {(b,c):a for a,b,c in T}
    pages = Counter()
    for b,c in H:
        for j,t in H:
            if (b,t) in H and (j,c) in H:
                pages[H[b,c],H[b,t],H[j,t],H[j,c]] += 1
    N = sum(v*v for v in pages.values())
    w = Counter()
    loads = Counter()
    records = set()
    for a,b,c in T:
        for d,e,f in T:
            if (b,f) not in H or (d,c) not in G or (a,e) not in F:
                continue
            q = H[b,f],G[d,c],F[a,e]
            w[q] += 1
            r = (a,b,c,d,e,f)
            for j,u in enumerate(r):
                loads[q,j,u] += 1
            if q not in T:
                assert all(len({q[j],r[j],r[j+3]}) == 3 for j in range(3))
                stats["missing grids"] += 1
            records.add((a,e,b,d))
    graph = set()
    diag = []
    for a,e in F:
        for b,d in product(range(n),repeat=2):
            if (a,b) not in F or (d,e) not in F:
                continue
            c,f = F[a,b],F[d,e]
            if (d,c) in G and (b,f) in H:
                graph.add((a,e,b,d))
                if c==f:
                    diag.append((a,e,b,d))
    assert graph == records
    assert len({(a,b,d) for a,e,b,d in diag}) == len(diag)
    assert len({(e,b,d) for a,e,b,d in diag}) == len(diag)
    assert len(diag) == sum((a,c) in G and (e,c) in H for a,e in F for c in range(n))
    assert sum(t*t for t in w.values()) <= n*N
    for i in range(6):
        assert sum(t*t for (q,j,u),t in loads.items() if j == i) <= N
    stats["triangles"] += len(graph)
    stats["diagonal triangles"] += len(diag)
    stats["tables"] += 1


def word_check():
    one = tuple(range(3))
    def mul(*args):
        w = one
        for g in args:
            w = tuple(w[i] for i in g)
        return w
    def inv(g):
        return tuple(g.index(j) for j in one)
    def cells(a,b,c,d,e,f,x,y,z):
        return (mul(a,b,c),mul(d,e,f),mul(x,b,f),mul(d,y,c),mul(a,e,z))
    for e,b in product(permutations(one),repeat=2):
        a,c = inv(e),mul(inv(b),e)
        d,f = mul(b,inv(e)),inv(b)
        y = mul(e,inv(b),inv(e),b)
        x=z=one
        assert cells(a,b,c,d,e,f,x,y,z)==(one,)*5
        assert cells(one,one,inv(y),one,one,one,x,y,z)==(inv(y),)+(one,)*4
        stats["noncommuting examples"] += int(mul(x,y,z)!=one)


def main():
    word_check()
    for mask in range(512):
        check({(x,y,(x+y)%3) for x,y in product(range(3),repeat=2)
               if (mask>>(x*3+y))&1},3)
    for n in range(4,11):
        for _ in range(16):
            rows = set()
            avail = [set(range(n)) for i in range(n)]
            cols = [set(range(n)) for j in range(n)]
            pairs = list(product(range(n),repeat=2))
            rng.shuffle(pairs)
            for x,y in pairs:
                vals = avail[x] & cols[y]
                if not vals or not rng.randrange(5):
                    continue
                z = rng.choice(sorted(vals))
                avail[x].remove(z)
                cols[y].remove(z)
                rows.add((x,y,z))
            check(rows,n)
    print(dict(stats))


if __name__ == "__main__":
    main()
