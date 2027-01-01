"""Integer checks for page-deficits.md. All projections in this test are explicit."""
from collections import Counter, defaultdict
from itertools import combinations, product
from check_shared_pin import raw, tables
from check_prism_pages import gram, norm2

stats = Counter()


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def score(vectors, mark):
    return [sum(count*vectors[x][j] for x,count in mark.items())
            for j in range(len(vectors[0]))]


def strong_mark(n, pages, vectors, k):
    selected = {}
    total = 0
    for key,counts in pages.items():
        copies = list(counts.elements())
        if len(copies)<k:
            continue
        best = -1
        for indices in combinations(range(len(copies)),k):
            mark = Counter(copies[i] for i in indices)
            z = score(vectors,mark)
            stats["capped vertices"] += 1
            if dot(z,z)>best:
                best = dot(z,z)
                selected[key] = mark
        total += best
    A = gram(selected)
    J = gram(pages)
    Q = {(x,y):dot(vectors[x],vectors[y]) for x,y in product(range(n),repeat=2)}
    assert all(0<=a<=J[ij] for ij,a in A.items())
    assert total==sum(v*Q[key] for key,v in A.items())
    assert total**2<=norm2(J)*norm2(Q)
    stats["trace tests"] += 1


def check(n,table):
    N = range(n)
    F = {(x,y):z for x,y,z in table}
    G = {(x,z):y for x,y,z in table}
    H = {(y,z):x for x,y,z in table}
    rectangles,_ = raw([(y,z,x) for x,y,z in table])
    tips = defaultdict(Counter)
    for a,y,z in product(N,repeat=3):
        if (a,y) in F and (a,z) in G and (y,z) in H:
            tips[G[a,z],F[a,y]][H[y,z]] += 1
    V = [[n*n*((x,i) in shadow)-len(table) for shadow in (F,G) for i in N] for x in N]
    # Two fixed complementary projections on feature space, rescaled by n.
    head = [[sum(v[:n])]*n+[sum(v[n:])]*n for v in V]
    tail = [[n*w-h for w,h in zip(v,u)] for v,u in zip(V,head)]
    assert all(dot(u,v)==0 for u,v in product(head,tail))
    for a,pages in [(4,rectangles),(3,tips)]:
        J = gram(pages)
        assert all(sum(J[x,y] for y in N)<=n**a for x in N)
        assert all(sum(row.values())<=n for row in pages.values())
        for vectors in [head,tail]:
            strong_mark(n,pages,vectors,(n+1)//2)
    stats["tables"] += 1


if __name__ == "__main__":
    for n,table in tables():
        check(n,table)
    print(stats)
