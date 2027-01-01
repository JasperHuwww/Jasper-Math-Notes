"""Exact finite checks of the changes of pivot and maximal matching charges."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations

from check_shared_pin import tables
from check_ordered_partitions import build

stats = Counter()


def subsets(items):
    items = list(items)
    for mask in range(1<<len(items)):
        yield [a for i,a in enumerate(items) if (mask>>i)&1]


def max_error(A,B,pred):
    # Maximize the absolute rectangle sum by optimizing the second side.
    best = Q(0)
    for W in subsets(A):
        vals = [sum(pred(a,x) for a in W) for x in B]
        best = max(best,sum(max(t,0) for t in vals),sum(max(-t,0) for t in vals))
    return best


def pivot(n,E,S,swap):
    if swap:
        E = [(x,z,y) for x,y,z in E]
        S = {(x,z,y):B for (x,y,z),B in S.items()}
    xy = {(x,y):z for x,y,z in E}
    xz = {(x,z):y for x,y,z in E}
    yz = {(y,z):x for x,y,z in E}
    left = defaultdict(list)
    by_z = defaultdict(list)
    for (x,b,z),B in S.items():
        left[b,B].append(x)
        by_z[z,B].append((x,b))
    # Enumerate (4) at the common-symbol pivot without using (5).
    both = zero = Q(0)
    actual = {}
    for (z,B),arms in by_z.items():
        for (a,y),(x,b) in permutations(arms,2):
            weight = Q(4,len(B[1]))
            if (a,b) in xy:
                both += weight*((x,y) in xy)
                continue
            if (x,y) not in xy:
                zero += weight
                continue
            c = xy[x,y]
            if (x,y,c) not in S or (a,c) in xz or (b,c) in yz:
                continue
            q = (x,z,y) if swap else (x,y,z)
            assert q not in actual
            actual[q] = weight
    rebuilt = {}
    deleted = Counter()
    seen = set()
    for (b,B),rows in left.items():
        points = B[1]
        m = len(points)
        U = [a for a in points if (a,b) not in xy]
        g = {x:Q(sum((a,xy[x,b]) in xz for a in points),m) for x in rows}
        def delta(a,x):
            return int((a,xy[x,b]) in xz)-g[x]
        err = max_error(points,rows,delta)
        residual = Counter()
        avail = set()
        bad = set()
        for x,a in product(rows,U):
            z = xy[x,b]
            residual[a] += delta(a,x)
            if (a,z) not in xz:
                continue
            stats["candidates"] += 1
            y = xz[a,z]
            if (a,y,z) not in S:
                bad.add((x,a))
                deleted[a,y,z] += Q(4,m)
                continue
            assert S[a,y,z]==B
            c = xy.get((x,y))
            if c is None or (x,y,c) not in S or (a,c) in xz or (b,c) in yz:
                bad.add((x,a))
                continue
            q = (x,z,y) if swap else (x,y,z)
            assert q not in rebuilt
            rebuilt[q] = Q(4,m)
            avail.add((x,a))
        for sign in (-1,1):
            assert sum(max(0,sign*t) for t in residual.values())<=err
        for avoid in (False,True):
            used = set()
            matched = set()
            for x,a in product(rows,U):
                if (x,a) in avail or (not avoid and (x,a) in bad):
                    if x not in used and a not in matched:
                        used.add(x)
                        matched.add(a)
                        if not avoid:
                            assert (a,b) not in seen
                            seen.add((a,b))
                        stats["matches with filtering" if avoid else "matches"] += 1
            W = set(rows)-used
            V = set(U)-matched
            assert sum(g[x] for x in W)*len(V)<=err+(len(bad) if avoid else 0)
            assert len(W)-len(V)==len(rows)-len(U)
            stats["maximality charges"] += 1
    assert max([0]+list(deleted.values()))<=4
    assert rebuilt==actual
    stats["triangles with three missing tip pairs"] += len(actual)
    stats["pivots"] += 1
    return actual


if __name__=="__main__":
    for n,E in tables():
        for mode in range(3):
            S = build(n,E,mode)
            assert pivot(n,E,S,False)==pivot(n,E,S,True)
    print(sorted(stats.items()))
