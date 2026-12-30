"""Finite accounting checks for angle-gram.md and concentrated-pairs.md."""
from collections import Counter
from itertools import product, combinations
from random import Random

rng = Random(398780)
counts = Counter()


def check_table(n, edges):
    xs = range(n)
    xy = {(i, y): t for i, y, t in edges}
    xz = {(i, t): y for i, y, t in edges}
    yz = {(y, t): i for i, y, t in edges}
    assert len(edges) == len(xy) == len(xz) == len(yz)
    f = [[2*int((i,b) in xy)-1 for b in xs] for i in xs]
    g = [[2*int((i,t) in xz)-1 for t in xs] for i in xs]
    projections = [set() for _ in range(4)]
    for i, b, t in edges:
        targets = Counter()
        for s in xs:
            if (i,s) not in xy or s == b:
                continue
            c = xy[i,s]
            if ((s,t) in yz) != ((b,c) in yz):
                j = yz[s,t] if (s,t) in yz else yz[b,c]
                if f[j][b]*g[j][t] < 0:
                    targets[j] += 1
            if (s,t) not in yz:
                continue
            j = yz[s,t]
            q = (b,s,t,c)
            for l in range(4):
                triple = q[:l]+q[l+1:]
                assert triple not in projections[l]
                projections[l].add(triple)
            gram = lower = left = right = bad_flip = bad_arm = 0
            for k in xs:
                z, x, w, u = g[k][c], g[k][t], -f[k][b], -f[k][s]
                gram += z*x*w*u
                lower += z*(1+x+w+u+x*w+x*u+w*u)
                left += 8*z*int(min(x,w,u)>0)
                if x < 0:
                    continue
                y = xz[k,t]
                active = (i,y) in xy and (j,y) in xy
                bad_flip += active != (min(x,w,u)>0)
                if not active:
                    continue
                v = g[i][xy[j,y]]
                right += 8*v
                other = g[j][xy[i,y]]
                if other != z and other != v:
                    assert z == v
                    counts["forced"] += 1
                bad_arm += z != v
            assert gram+lower == left
            assert abs(left-right) <= 8*(bad_flip+2*bad_arm)
            avg = 4*sum(g[i][xy[j,y]] for y in xs if (i,y) in xy and (j,y) in xy)
            replace = 4*sum((2*int((y,t) in yz)-1)*g[i][xy[j,y]]
                             for y in xs if (i,y) in xy and (j,y) in xy)
            assert right == avg+replace
            m = 2*sum(f[i][y]*g[i][xy[j,y]] for y in xs if (j,y) in xy)
            correction = 2*sum(g[i][xy[j,y]] for y in xs if (j,y) in xy)
            assert avg == m+correction
            assert abs(gram-m) <= abs(lower)+8*(bad_flip+2*bad_arm)+abs(replace)+abs(correction)
            counts["gram_base"] += 1
        assert max(targets.values(), default=0) <= 1
        for j in xs:
            if f[j][b]*g[j][t] != -1:
                continue
            if g[j][t] == 1:
                s = xz[j,t]
                if (i,s) in xy and (b,xy[i,s]) not in yz:
                    assert targets[j] == 1
            else:
                c = xy[j,b]
                if (i,c) in xz and (xz[i,c],t) not in yz:
                    assert targets[j] == 1
            counts["negative_tests"] += 1
    counts["arrays"] += 1


def check_rect(n):
    rows = range(n)
    # Concentrated repeated labels on rows, injective in each column.
    cols = [rng.randrange(1+rng.randrange(n)) for s in rows]
    L = max(Counter(cols).values())
    d = {(a,s): (a+cols[s])%n for a,s in product(rows,repeat=2) if rng.random()<.78}
    tuples = [(d[a,s],d[a,t],d[b,s],d[b,t]) for a,b,s,t in product(rows,repeat=4)
               if all(pair in d for pair in ((a,s),(a,t),(b,s),(b,t)))]
    assert len(tuples)*n**4 >= len(d)**4
    for i,j in combinations(range(4),2):
        counter = Counter((q[i],q[j]) for q in tuples)
        assert max(counter.values(),default=0)<=n*n*(L if i//2==j//2 else 1)
    pairs = [Counter((q[0],q[i]) for q in tuples) for i in range(1,4)]
    for left,right in product(pairs,repeat=2):
        for u,v in product(rows,repeat=2):
            raw = sum(left[c,u]*right[c,v] for c in rows)
            assert raw <= L*n**5
            counts["glued_pairs"] += 1
    counts["rectangles"] += len(tuples)
    counts["graphs"] += 1


for n in (1,2,3):
    all_edges = [(i,j,(i+j)%n) for i,j in product(range(n),repeat=2)]
    for mask in range(1<<(n*n)):
        check_table(n,[e for j,e in enumerate(all_edges) if (mask>>j)&1])
for n in range(4,14):
    for _ in range(10):
        p = rng.uniform(.25,.78)
        check_table(n,[(i,j,(i+j)%n) for i,j in product(range(n),repeat=2) if rng.random()<p])
        check_rect(n)
for _ in range(500):
    n = rng.randrange(3,48)
    vals = [rng.randrange(1,2*n) for _ in range(n)]
    cutoff = rng.randrange(1,2*n)
    assert cutoff**2 * sum(x*x for x in vals if x>cutoff) <= sum(x**4 for x in vals)
    counts["truncations"] += 1
print(counts)

