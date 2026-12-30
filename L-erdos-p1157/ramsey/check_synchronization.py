"""Finite accounting checks. The examples below are not extremal Latin squares."""
from collections import Counter
from itertools import product, permutations
from random import Random

rng = Random(647529)
counts = Counter()


def dot(x, y):
    return bin(x & y).count('1') % 2


def check_switches():
    # A bilinear bit array realizes (9)-(10) with transvections.
    for n in (4,8,16):
        ind = [(a,b) for a,b in product(range(1,n), repeat=2) if not dot(a,b)]
        for a,b in ind:
            S = lambda x: x ^ (b if dot(x,a) else 0)
            R = lambda c: c ^ (a if dot(c,b) else 0)
            assert len({S(x) for x in range(n)}) == len({R(x) for x in range(n)}) == n
            for x,c in product(range(n),repeat=2):
                assert dot(S(x),c) == dot(x,R(c)) == dot(x,c) ^ (dot(x,a)*dot(c,b))
                assert dot(S(x),R(c)) == dot(x,c)
                counts['switch_cells'] += 1
            for u,v in ind:
                bit = dot(u,b)
                for x in range(n):
                    assert dot(S(x),u) == dot(x,u) ^ (bit*dot(x,a))
                    dual = x ^ (u if dot(x,v) else 0)
                    assert dot(dual,b) == dot(x,b) ^ (bit*dot(x,v))
                    counts['mask_comparisons'] += 1


def check_paths():
    # W is symmetric up to a row and a column term, so mixed differences
    # commute exactly. This deliberately does not impose global skew.
    for n in (8,16,32):
        for _ in range(500):
            root = rng.randrange(n)
            length = rng.randrange(1,8)
            row, col = rng.randrange(n), rng.randrange(n)
            W = lambda p,q: dot(p,q) ^ dot(row,p) ^ dot(col,q)
            paths = []
            for i in range(3):
                x = root
                steps = []
                for j in range(length):
                    y = rng.randrange(n)
                    steps.append((x,y))
                    x = y
                paths.append((x,steps))
            total = middle = boundary = 0
            for i,j in permutations(range(3),2):
                p,P = paths[i]
                q,Q = paths[j]
                total ^= W(p,q)
                value = W(root,q)
                for a,b in P:
                    value ^= W(a,q) ^ W(b,q)
                    middle ^= W(a,root) ^ W(b,root)
                    for c,d in Q:
                        m = W(a,c) ^ W(a,d) ^ W(b,c) ^ W(b,d)
                        assert m == W(c,a) ^ W(d,a) ^ W(c,b) ^ W(d,b)
                        boundary ^= m
                        counts['mixed'] += 1
                assert value == W(p,q)
            assert total == middle == boundary == 0
            counts['three_paths'] += 1


def check_couplings():
    for _ in range(500):
        n = rng.randint(4,45)
        r = rng.randint(0,5)
        U = [rng.randrange(1<<r) for _ in range(n)]
        V = [rng.randrange(1<<r) for _ in range(n)]
        pair = rng.sample(range(n),n)
        error = sum(dot(a,b) for a in U for b in V)
        joint = sum(dot(a,V[j]) for a,j in zip(U,pair))
        assert joint*joint <= (1<<r)*error
        counts['couplings'] += 1


def check_resampling():
    # Weighted distinct internal indices. Count in integer units using
    # a single common multiplicity M per replicate.
    for _ in range(250):
        n = rng.randint(4,15)
        M = rng.randint(1,n)
        triples = Counter()
        base = Counter()
        for b in range(n):
            for _ in range(rng.randrange(1,n*n)):
                slots = rng.sample(range(n),M)
                for s in slots:
                    base[b,s] += 1
                    for t in slots:
                        triples[b,s,t] += 1
        assert sum(triples.values()) == M*sum(base.values())
        assert all(w <= base[b,s] for (b,s,t),w in triples.items())
        counts['ordered_representations'] += sum(triples.values())
        counts['resamplings'] += 1


def check_lift():
    # Row actions are arbitrary permutations. Retain at a root and output
    # only labels in one small cluster. Fix the two outputs in (5) of
    # paired-switches and count the triples giving that pair.
    for _ in range(250):
        n = rng.randint(3,25)
        K = rng.randint(1,n)
        steps = [rng.sample(range(n),n) for _ in range(n)]
        lifts = Counter()
        for x in range(n):
            lists = {}
            for d in range(n):
                y = steps[d][x]
                if len(lists.setdefault(y,[])) < K:
                    lists[y].append(d)
            for p,q in product(lists,repeat=2):
                lifts[p,q] += len(lists[p])*len(lists[q])
        assert max(lifts.values()) <= n*K
        counts['lift_pairs'] += len(lifts)


check_switches()
check_paths()
check_couplings()
check_resampling()
check_lift()
print(counts)

