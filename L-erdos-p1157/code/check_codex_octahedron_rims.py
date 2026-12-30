"""Finite accounting in octahedron-rims.md. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

rng = Random(403)
counts = Counter()


def cubes(n, A):
    rect = defaultdict(list)
    by_symbol = defaultdict(list)
    for (x,y), z in A.items():
        by_symbol[z].append((x,y))
    for a,d,b,s in product(range(n),repeat=4):
        word = tuple(A.get((x,y)) for x in (a,d) for y in (b,s))
        if None not in word:
            rect[word].append((a,d,b,s))
    total = sum(len(v)**2 for v in rect.values())
    transposed = sum(len(v)*len(rect.get((x,z,y,w),()))
                     for (x,y,z,w),v in rect.items())
    assert transposed <= total <= n**5
    pairs = defaultdict(dict)
    for z, edges in by_symbol.items():
        for (a,b),(a1,b1) in product(edges,repeat=2):
            pairs[a,a1][b,b1] = z
    bad = good = 0
    for q, i in product(pairs,repeat=2):
        pq, pi = pairs[q],pairs[i]
        for p, j in product(pq.keys() & pi.keys(),repeat=2):
            colors = (pq[p],pi[p],pi[j],pq[j])
            if min(len(set(v)) for v in (q+i,p+j,colors)) < 4:
                bad += 1
            else:
                good += 1
                for a in range(2):
                    assert all(A[x[a],y[a]]==z for (x,y),z in zip(
                        ((q,p),(i,p),(i,j),(q,j)),colors))
    assert good+bad == total
    assert bad <= 20*n**4
    counts["ordered rectangle pairs"] += total
    counts["injective pairs"] += good
    counts["tables"] += 1


def shape(edges):
    # Auxiliary left and right IDs are two coordinates in disjoint ranges.
    # An equal letter pair is realised by two compensating shifts in addition.
    base = 10**(max(max(q) for q in edges)+3)
    cells = []
    for x,y in edges:
        assert x%2==0 and y%2==1
        a,b = 10**x,10**y
        cells.extend([(a,b+base,a+b+base),(a+base,b,a+b+base)])
    assert all(x+y==z for x,y,z in cells)
    assert len(set(cells))==2*len(edges)
    return cells


def size(cells):
    return sum(len(set(v)) for v in zip(*cells))


def theta(k,h,l):
    # Position 0 and 1 are reserved. Each path starts on the left.
    spokes = set()
    rim = []
    cursor = 4
    for _ in range(h):
        path = [2]
        for j in range(1,k):
            path.append(cursor+j%2)
            cursor += 2
        path.append(3 if k%2 else 4+2*h*(k-1))
        spokes.update(path)
        rim += [(v,u) if v%2==0 else (u,v) for v,u in zip(path,path[1:])]
    for _ in range(l):
        x = cursor+3
        cursor += 2
        rim.append((2,x))
        spokes.add(x)
    edges = [(0,1)]+[(x,1) if x%2==0 else (0,x) for x in sorted(spokes)]+rim
    cells = shape(edges)
    e = 6+(4*k-2)*h+4*l
    assert len(cells)==e and size(cells)==e+5-h
    if h==3:
        for i in range(len(cells)):
            assert size(cells[:i]+cells[i+1:])==e+2
            counts["deleted arms"] += 1
        extended = shape(edges+[(0,cursor+7)])[:-1]
        assert len(extended)==e+1 and size(extended)==e+4
    counts["theta systems"] += 1


def growing():
    # Build small connected graphs with r-t=6. Different pieces may share spokes.
    graph, used, t, r = [],set(),set(),0
    for j in range(20):
        l = [2+8*j+i for i in (0,2,4,6)]
        a = [3+8*j+i for i in (0,2,4,6)]
        if j and j%2==0:
            l[0] = 2
        order = [(l[0],x) for x in a]+[(y,a[0]) for y in l[1:]]
        rest = [(x,y) for x in l[1:] for y in a[1:]]
        rng.shuffle(rest)
        graph.append(order+rest[:7])
    cells = shape([(0,1)])
    for b,g in enumerate(graph):
        for x,y in g:
            assert (x,y) not in used
            used.add((x,y))
            new = []
            if x not in t:
                new.append((x,1))
            if y not in t:
                new.append((0,y))
            new.append((x,y))
            t.update([x,y])
            r += 1
            # Recompute so the shift in the fixture is common to all cells.
            edges = [(0,1)]+[(v,1) if v%2==0 else (0,v) for v in sorted(t)]+list(used)
            old = [e for e in edges if e not in new]
            cells = shape(old+new)
            for e in range(2*len(old)+1,len(cells)+1):
                assert size(cells[:e])-e<=5-6*b
                assert size(cells[:e])-e<=5-6*(e//58)
                counts["connected prefixes"] += 1
            assert size(cells)-len(cells)==3+len(t)-r
        assert r-len(t)>=6*(b+1)
        if b:
            rng.shuffle(cells)
            e = len(cells)
            seen = [set(),set(),set()]
            for i,cell in enumerate(cells,1):
                for v,a in zip(seen,cell):
                    v.add(a)
                if sum(map(len,seen))+3*(e-i)<e+3:
                    i -= 1
                    break
            v = size(cells[:i])
            s = v+3*(e-i)-(e+3)
            assert e-i>=3 and 0<=s<=2
            fresh = [(-1,-100-a,-101-a) for a in range(1+s)]
            fresh += [(-300-a,-200-a,-500-2*a) for a in range(e-i-1-s)]
            assert size(cells[:i]+fresh)==e+3
            counts["exact restorations"] += 1


if __name__=="__main__":
    for n in range(3,10):
        for p in (1,.94,.75,.53):
            cubes(n,{(x,y):(x+y)%n for x,y in product(range(n), repeat=2)
                     if rng.random()<p})
    for k,h,l in product(range(2,12),range(2,8),range(5)):
        theta(k,h,l)
    for _ in range(4):
        growing()
    print(dict(counts))
