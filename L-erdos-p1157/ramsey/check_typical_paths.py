"""Exact local checks of the entropy, split Pasch and repeated-centre arguments."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from fractions import Fraction as Q

stats = Counter()


def models():
    for m in (3, 4):
        n = 2**m - 1
        yield n, 2, {frozenset((i-1, j-1, (i ^ j)-1))
                     for i in range(1, n+1) for j in range(i+1, n+1)}
    yield 9, 2, {
        frozenset((i, j, ((-i-j) % 3) + 3*((-(i//3)-(j//3)) % 3)))
        for i in range(9) for j in range(i+1, 9)}
    for n, starters in ((13, [(0, 1, 4), (0, 2, 7)]),
                        (13, [(0, 1, 3, 9)]),
                        (21, [(0, 1, 4, 14, 16)]),
                        (41, [(0, 2, 5, 13, 34), (0, 1, 17, 23, 27)])):
        yield n, 2, {frozenset((i+j) % n for i in row)
                     for row in starters for j in range(n)}
    for m in (3, 4):
        n = 2**m
        yield n, 3, {frozenset((x, y, z, x ^ y ^ z))
                     for x, y, z in combinations(range(n), 3)}


def entropy(n, t, blocks):
    r = len(next(iter(blocks)))
    cover = {frozenset(x): b for b in blocks for x in combinations(b, t)}
    assert len(cover) == len(blocks)*comb(r,t) == comb(n,t)
    for x, own in cover.items():
        if n == 41 and 0 not in x:  # every orbit has a translate through zero
            continue
        err = 0
        for ext in combinations(set(range(n))-x, r-t):
            b = x.union(ext)
            owners = {cover[frozenset(y)] for y in combinations(b, t)}
            exc = any(len(a & b) > t for a in owners)
            assert exc == (len(owners) < comb(r,t))
            if exc:
                err += 1
            else:
                priorities = [frozenset(y) for a in owners-{own}
                              for y in combinations(a,t)]
                assert len(set(priorities)) == comb(r,t)*(comb(r,t)-1)
                assert not any(y <= own for y in priorities)
            stats["availability"] += 1
        assert err >= 1
    stats["hosts"] += 1


def split(n, t, blocks):
    r = len(next(iter(blocks)))
    l = r-t
    sets = Counter()
    def potential_sets():
        for anchor in combinations(range(n), t-2):
            yield from combinations([b for b in blocks if b.issuperset(anchor)], 4)
    for four in potential_sets():
        core = frozenset.intersection(*four)
        if len(core) != t-2:
            continue
        overlap = [len((u & v) - core) for u, v in combinations(four, 2)]
        if sorted(overlap) == [0,1,1,1,1,1] and len(frozenset.union(*four)) == 4*l+t+1:
            sets[frozenset(four)] = 4*l*l
        stats["sets_scanned"] += 1
    desc = Counter()
    for co in combinations(range(n), t-2):
        core = frozenset(co)
        link = [b-core for b in blocks if b >= core]
        lookup = {frozenset(pair): b for b in link for pair in combinations(b,2)}
        for left,right in permutations(link,2):
            if len(left & right) != 1:
                continue
            for (a,c),(p,z) in product(permutations(left-right,2),
                                       permutations(right-left,2)):
                third = lookup[frozenset((p,c))]
                fourth = lookup[frozenset((a,z))]
                if len(left | right | third | fourth) != 4*l+3:
                    continue
                key = frozenset(b | core for b in (left,right,third,fourth))
                for d,e in product(third-{p,c},fourth-{a,z}):
                    assert len({a,c,p,z,d,e} | (left&right)) == 7
                    desc[key] += 1
    assert desc == sets, (n,t,len(desc),len(sets))
    stats[f"split_{t}_{r}"] += len(sets)
    stats["split_sets"] += len(sets)
    stats["split_descriptions"] += sum(desc.values())


def paths(n, blocks, length):
    """Enumerate genuine real paths by centre choice and input in an STS."""
    mate = {tuple(sorted((x,y))): z for b in blocks for x,y,z in permutations(b)}
    out = defaultdict(list)
    for b in blocks:
        for x in permutations(b):
            for start in set(range(n))-b:
                v = [start]
                rows = [b]
                for i in range(1,length+1):
                    a = x[i%3]
                    p = mate[tuple(sorted((a,v[-1])))]
                    if p in b or p in v:
                        break
                    rows.append(frozenset((a,v[-1],p)))
                    v.append(p)
                else:
                    assert len(set(rows)) == length+1
                    out[rows[1],rows[-1]].append(tuple(rows))
    return out


def visibility(n,blocks,length):
    out = paths(n,blocks,length)
    for (a,b), alternatives in out.items():
        assert len(a & b) == 1
        for path in alternatives:
            h = path[2]
            assert not (a & b & h)
            for other in alternatives:
                assert all(other[i] != h for i in range(1,length+1,3))
                stats["alternative_pairs"] += 1
            # Conditional expectation of the number of entirely visible alternatives.
            forced = set(path)-{h}
            lower = sum(1 for row in alternatives if h not in row)
            mean = sum(Q(1, 2**len(set(row)-forced)) for row in alternatives if h not in row)
            assert mean >= Q(lower,2**len(path))
            stats["paths"] += 1
            if lower:
                stats["distinct_hidden_alternatives"] += 1


def mixed_interval(n,blocks):
    """Length four, slots C,1,2,3,4. The interior position 2 is hidden.
    Use integer weights scaled by D on all slots. Enumerate over named points
    rather than growing a walk. Compare the two orders of the pinned sum.
    """
    D = n-2
    triples = {frozenset(b):i for i,b in enumerate(combinations(range(n),3))}
    def ident(x,y,z):
        return triples[frozenset((x,y,z))]
    for mode in range(3):
        visible = {triples[b] for b in blocks if mode == 0 or (mode == 1 and sum(b)%2)}
        w = [1+D*(j in visible) for j in range(len(triples))]
        W = Counter()
        flat = Counter()
        reverse = defaultdict(Counter)
        for x,y,z,v0,v1,v2,v3,v4 in permutations(range(n),8):
            centre = ident(x,y,z)
            a = ident(y,v0,v1)
            h = ident(z,v1,v2)
            c = ident(x,v2,v3)
            b = ident(y,v3,v4)
            assert len({centre,a,h,c,b}) == 5
            q = w[centre]*w[c]
            W[a,b] += q*w[h]
            flat[a,b] += q
            reverse[h][a,b] += q*w[a]*w[b]
            stats["mixed_descriptions"] += 1
        # The threshold here is chosen to leave a nonempty proper test when possible.
        threshold = (min(W.values()) + max(W.values()))//2
        keep = {key for key, value in W.items() if value >= threshold}
        predicted = {h:sum(q for key,q in pairs.items() if key in keep)
                     for h,pairs in reverse.items()}
        assert sum(predicted.values()) == sum(flat[a,b]*w[a]*w[b] for a,b in keep)
        # Given two pinned blocks at the same centre there are <=4 orders of
        # their path endpoints. Choosing x freely and then z costs <= 2Dn.
        # From v3, x one can then choose v2 at cost <= 2D.
        assert max(flat.values()) <= 16*n*D**2
        stats["prediction_reversals"] += 1
        stats["mixed_endpoint_pairs"] += len(W)


if __name__ == "__main__":
    for n,t,blocks in models():
        entropy(n,t,blocks)
        split(n,t,blocks)
        if t==2 and len(next(iter(blocks)))==3:
            for length in (4,7,10):
                if n>=length+4:
                    visibility(n,blocks,length)
            if n==9:
                mixed_interval(n,blocks)
    assert stats["distinct_hidden_alternatives"] and stats["split_sets"]
    print(dict(stats))
