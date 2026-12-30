"""Finite incidence inequalities for the paired core and the index partition."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def powerset(domain):
    return [frozenset(s) for i in range(len(domain)+1)
            for s in combinations(domain,i)]


def maps(m):
    return [(e,dict((c,a) for a,c in e.items()))
            for rows in combinations(range(m), m//2)
            for cols in permutations(range(m), m//2)
            for e in [dict(zip(rows,cols))]]


def check_strips(m, stats):
    subsets = powerset(range(m))
    pool = maps(m)
    for (p,inv),(q,rev) in permutations(pool,2):
        if any(q.get(a) == c for a,c in p.items()):
            continue
        i = p.keys() & q.keys()
        j = inv.keys() & rev.keys()
        load = sum(p[a] in j and q[a] in j for a in i)
        minus = sum(inv[c] not in i and rev[c] not in i for c in j)
        for s in subsets:
            outside1 = {a for a in p if p[a] in s}
            outside2 = {a for a in q if q[a] in s}
            if outside1 & i != outside2 & i:
                continue
            outside = outside1 & i
            loss = len(s & (inv.keys() ^ rev.keys()))
            assert len(outside) <= load + loss
            assert minus + 2*len(outside) >= len(s & j)
            stats["strip_tests"] += 1
            if len(s & j) and load == loss == 0:
                assert minus > 0
                stats["forced_negative"] += 1


def check_sampling(stats):
    rng = Random(560)
    for n in range(2,27):
        for _ in range(35):
            target = set(rng.sample(range(n), rng.randrange(1,n+1)))
            t = rng.randrange(2,15)
            degree = Counter()
            miss = 0
            pairs = []
            for _ in range(t):
                out = set(a for a in target if rng.randrange(5))
                p = dict(zip(rng.sample(range(n),len(out)),sorted(out)))
                degree.update(p.keys())
                miss += len(target-out)
                pairs.append((p,out))
            common = good = 0
            for (p,a),(q,b) in product(pairs,repeat=2):
                inputs = p.keys() & q.keys()
                common += len(inputs)
                good += sum(p[v] in b and q[v] in a for v in inputs)
                stats["samples"] += 1
            assert common == sum(i*i for i in degree.values())
            assert (t*len(target)-miss)**2 <= n*common
            assert common <= good+2*t*miss


def check_partition(n,stats):
    for d in range(1,n+1):
        pool = []
        for rows in product(list(combinations(range(n),d)),repeat=n):
            if all(sum(j in a for a in rows)==d for j in range(n)):
                pool.append(tuple(frozenset(a) for a in rows))
        for xy,xz in product(pool,repeat=2):
            # Two edges at x force every edge on their opposite rectangle.
            yz = tuple(frozenset().union(
                *(xz[x] for x in range(n) if y in xy[x])) for y in range(n))
            if not all(len(w)==d for w in yz):
                continue
            if not all(sum(z in a for a in yz)==d for z in range(n)):
                continue
            if any((y in xy[x])+(z in xz[x])+(z in yz[y])==2
                   for x,y,z in product(range(n),repeat=3)):
                continue
            stats["partitions"] += 1
            assert n%d == 0
            assert len(set(zip(xy,xz))) == n//d
            assert all(i==d for i in Counter(zip(xy,xz)).values())


def check_involutions(q,stats):
    pairs = set(combinations(range(q),2))
    def fill(blocks,unused):
        if not unused:
            d = {(x,y):z for b in blocks for x,y,z in permutations(b)}
            for i,j,k in permutations(range(q),3):
                assert (j==d[i,k]) == (k==d[i,j])
            assert q%6 in (1,3)
            return 1
        x,y = min(unused)
        ans = 0
        for z in range(y+1,q):
            b = (x,y,z)
            used = set(combinations(b,2))
            if used <= unused:
                ans += fill(blocks+[b],unused-used)
        return ans
    count = fill([], pairs)
    assert count == {3:1,7:30}.get(q,0)
    stats["systems"] += count


if __name__ == "__main__":
    stats = Counter()
    for m in (2,4):
        check_strips(m,stats)
    check_sampling(stats)
    for n in (2,3,4):
        check_partition(n,stats)
    for n in range(3,8):
        check_involutions(n,stats)
    print(dict(stats))
