"""Independent check of the outside-angle inequality and trace normalizations."""
from itertools import combinations as choose, permutations
from collections import Counter
from random import Random
from fractions import Fraction as Q
from check_fano_roots import binary, cyclic


def prepare(S):
    prod = {(i, j): k for B in S for i, j, k in permutations(B)}
    assert len(prod) == 6*len(S)
    good = set()
    for a, b in prod:
        for t in {x for e in S for x in e}-{a, b, prod[a, b]}:
            if (t, a) not in prod or (t, b) not in prod:
                continue
            p, d = prod[t, a], prod[t, b]
            u = prod.get((a, d))
            if u is None or prod.get((b, p)) != u:
                continue
            six = frozenset([a, b, t, p, d, u])
            opp = [(a, b), (t, u), (p, d)]
            vals = [prod[e] for e in opp if e in prod]
            if len(vals) == len(set(vals)):
                good.add(six)
    # Recover those Pasches whose three opposite pairs are all uncovered.
    for four in choose(S, 4):
        six = frozenset().union(*four)
        if len(six) == 6 and all(not set(e) <= six or e in four for e in S):
            labels = [prod[x, y] for x, y in choose(six, 2)
                      if (x, y) in prod and prod[x, y] not in six]
            if len(labels) == len(set(labels)):
                good.add(six)
    return prod, good


def check(V, S, prod, good, U, stats):
    outside = [B for B in S if not U.intersection(B)]
    deg = Counter(x for B in outside for x in B)
    A = sum(v*(v-1)//2 for v in deg.values())
    neigh = {x: set() for x in V-U}
    for B in outside:
        for x, y in permutations(B, 2):
            neigh[x].add(y)
    p0 = p1 = p3 = 0
    used = set()
    loses = h = 0
    square = Counter()
    busy = set()
    f2 = sum(not set(B) <= U and len(set(B) & U) == 2 for B in S)
    budget = len(U)*(len(U)-1)//2*len(V-U)-f2
    for six in good:
        inside = len(six & U)
        family = [B for B in S if set(B) <= six]
        if inside == 3 and tuple(sorted(six & U)) in family:
            p3 += 1
        for F in choose(sorted(six), 3):
            if F not in family and len(set(F) & U) == 2:
                assert F not in busy
                busy.add(F)
        for a,b in choose(sorted(six), 2):
            c = prod.get((a,b))
            if c is None or c in six:
                if c is None and inside == 1 and a not in U and b not in U:
                    loses += 1
                continue
            B = tuple(sorted((a,b,c)))
            for t in six-{a,b}:
                square[B,t] += 1
            if inside == 1 and c in U and a not in U and b not in U:
                h += 1
    n3 = sum(v == 3 for v in square.values())
    assert all(v <= 3 for v in square.values())
    for six in good:
        inside = len(six & U)
        if inside == 0:
            p0 += 1
        if inside == 1:
            p1 += 1
            L, R = [B for B in outside if set(B) <= six]
            t, = set(L).intersection(R)
            for x in set(L)-{t}:
                for y in set(R)-{t}:
                    assert (t, min(x, y), max(x, y)) not in used
                    used.add((t, min(x, y), max(x, y)))
    N = 0
    for a, b, c in choose(sorted(V-U), 3):
        if b not in neigh[a] or c not in neigh[b].intersection(neigh[a]) or prod[a, b] == c:
            continue
        N += 1
        hits = 0
        for t, x, y in [(a, b, c), (b, a, c), (c, a, b)]:
            if (t, x, y) in used:
                assert prod[x, prod[t, y]] == prod[y, prod[t, x]]
                hits += 1
        assert hits <= 1
        stats["hit triangles"] += hits
    assert 6*p0+p1 <= A and N <= 2*(A-p1)
    assert 12*(p0+p1) <= 12*A-5*N
    free = budget-len(busy)
    assert h <= free+3*n3
    assert 9*p3+free <= budget
    assert 4*p0+2*p1-h-loses <= N
    assert 108*(p0+p1+p3)+25*N <= 12*(budget+7*A+3*n3+loses)
    stats.update({"h": h, "missing": loses, "n3": n3,
                  "p3": p3, "free two": free})
    stats["triangles"] += N
    stats["angles"] += A
    stats["one inside"] += p1
    stats["sets"] += 1


def trace(stats):
    # Degree 1/9, bipartite, with the number of components deliberately varied.
    for parts in ([9], [2, 7], [2, 2, 5], [2, 2, 2, 3], [3, 3, 3]):
        for scale in (1, 2, 3):
            n = 18*scale
            nb = [set() for _ in range(n)]
            start = 0
            for half in parts:
                size = half*scale
                for a in range(size):
                    for j in range(2*scale):
                        b = start+size+(a+j) % size
                        nb[start+a].add(b)
                        nb[b].add(start+a)
                start += 2*size
            assert set(map(len, nb)) == {n//9}
            codes = [len(A & B) for A in nb for B in nb]
            w = [Q(9*c, n) for c in codes]
            assert sum(w) == Q(n*n, 9)
            assert Q(9, n)**4*sum(c*c for c in codes) == 81*sum(v*v for v in w)/(n*n)
            assert Q(9, n)**4*sum(c*c for c in codes) <= Q(17, 2)
            assert sum(v*(1-v) for v in w) >= Q(n*n, 162)
            stats["trace controls"] += 1


def main():
    stats = Counter()
    rng = Random(1157967)
    for n, L in ((7, binary(7)), (13, cyclic(13, [(0, 1, 4), (0, 2, 7)])), (15, binary(15))):
        V = set(range(n))
        for keep in (1, .95, .86, .77, .68, .59):
            S = [e for e in sorted(L) if rng.random() < keep]
            prod, good = prepare(S)
            for size in range(n+1):
                for _ in range(12):
                    U = set(rng.sample(range(n), size))
                    check(V, S, prod, good, U, stats)
    trace(stats)
    print(stats)


if __name__ == "__main__":
    main()

