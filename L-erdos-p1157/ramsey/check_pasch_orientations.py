"""Independent check of free triple, leaf, point and angle identities."""
from collections import Counter, defaultdict
from itertools import combinations as choose, permutations
from random import Random
from check_fano_roots import binary, block, cyclic


def switched(V, S, rng):
    a, b = rng.sample(V, 2)
    point = rng.choice(sorted(set(V)-set(next(B for B in S if a in B and b in B))))
    used = {point}
    through = [B for B in S if (a in B) != (b in B)]
    while True:
        new = set.union(*(set(B)-{a, b} for B in through if used.intersection(B)))
        if used == new:
            break
        used = new
    part = {B for B in through if set(B) & used}
    return (S-part) | {block(*(b if v == a else a if v == b else v for v in L))
                       for L in part}


def pasches(S):
    prod = {(x, y): z for L in S for x, y, z in permutations(L)}
    assert len(prod) == 6*len(S)
    good = []
    for four in choose(sorted(S), 4):
        six = set().union(*four)
        if len(six) != 6:
            continue
        opp = {tuple(sorted(e)) for e in choose(six, 2)
               if not any(set(e) <= set(B) for B in four)}
        if len({prod[e] for e in opp}) == 3:
            good.append((four, six, opp))
    return prod, good


def inspect(V, S, prod, select, stats):
    n = len(V)
    assert len(prod) == n*(n-1)
    nonfree = set(S)
    graph = defaultdict(set)
    point = Counter()
    through = Counter()
    opposite = Counter()
    covered = set()
    for four, six, opp in select:
        point.update(six)
        through.update(four)
        opposite.update(opp)
        nonfree.update(choose(sorted(six), 3))
        for B, C in choose(four, 2):
            v, = set(B).intersection(C)
            covered.add((v, min(B, C), max(B, C)))
        for x, y in opp:
            B = block(x, y, prod[x, y])
            for t in six-{x, y}:
                graph[B, t].add((x, y))
            for v in (x, y):
                for C in four:
                    if v in C:
                        covered.add((v, min(B, C), max(B, C)))
    deg2 = Counter()
    h = Counter()
    for (B, t), G in graph.items():
        h[len(G)] += 1
        for v in B:
            deg2[v] += sum(v in edge for edge in G) == 2
    z0 = len(S)*(n-3)-12*len(select)-sum(h.values())
    missing = Counter()
    free = transitive = no_source = 0
    roles = {}
    for F in choose(V, 3):
        if F in nonfree:
            continue
        free += 1
        arcs = set()
        for i, j, k in permutations(F):
            c = prod[j, k]
            if tuple(sorted((k, c))) in graph.get((block(j, k, c), i), ()):
                assert (j, i) not in arcs
                arcs.add((i, j))
        degrees = {x: sum(t == x for t, _ in arcs) for x in F}
        no_source += max(degrees.values()) < 2
        if sorted(degrees.values()) == [0, 1, 2]:
            transitive += 1
            s, x, y = sorted(F, key=degrees.get)
            Y = prod[s, y]
            assert block(s, x, Y) not in nonfree
            assert graph[block(s, y, Y), x] == {tuple(sorted((y, Y)))}
            roles[F] = (s, x, y)
        for k in F:
            i, j = sorted(set(F)-{k})
            missing[k] += (i, j) not in arcs and (j, i) not in arcs
    for s, x, y in roles.values():
        Y = prod[s, y]
        key = block(s, x, Y)
        if key in roles:
            assert roles[key] == (s, x, Y)
            stats["paired orderings"] += 1
    assert free == len(S)*(n-3)-16*len(select)
    assert sum(missing.values()) == 3*z0-h[2]
    assert 3*no_source == 3*z0+2*h[1]-2*h[2]
    penalty = 0
    for v in V:
        lines = sorted(B for B in S if v in B)
        assert missing[v] == (n-1)*(n-3)//2-12*point[v]+2*deg2[v]
        counts = Counter()
        for B, C in choose(lines, 2):
            if (v, B, C) not in covered:
                counts[B] += 1
                counts[C] += 1
        assert missing[v] == 2*sum(counts.values())
        for B in lines:
            val = n-3-4*(through[B]+sum(opposite[tuple(sorted((v, a)))] for a in B if a != v))
            penalty += max(0, val)
            assert 2*counts[B] >= val
    assert sum(missing.values()) >= penalty
    assert 312*len(select)+3*penalty+6*no_source <= 15*len(S)*(n-3)+18*h[3]
    stats.update({"selections": 1, "free": free, "transitive": transitive,
                  "missing orientations": sum(missing.values()),
                  "selected Pasches": len(select), "points": n, "flags": n*len(lines)})


def main():
    stats = Counter()
    rng = Random(1157968)
    for n, S in ((13, cyclic(13, [(0, 1, 4), (0, 2, 7)])), (15, binary(15))):
        V = list(range(n))
        for i in range(25):
            prod, good = pasches(S)
            for family in (good, [e for e in good if rng.random() < .7]):
                inspect(V, S, prod, family, stats)
            S = switched(V, S, rng)
    # A completion of a prescribed four-Pasch pattern.  The 13 and 15
    # point tests have transitive triples but never both mates at once.
    S = {(0,1,2), (0,3,4), (0,5,11), (0,6,12), (0,7,15), (0,8,10),
         (0,9,18), (0,13,14), (0,16,17), (1,3,5), (1,4,6), (1,7,16),
         (1,8,9), (1,10,11), (1,12,13), (1,14,15), (1,17,18), (2,3,8),
         (2,4,10), (2,5,9), (2,6,11), (2,7,13), (2,12,18), (2,14,16),
         (2,15,17), (3,6,7), (3,9,12), (3,10,14), (3,11,17), (3,13,18),
         (3,15,16), (4,5,7), (4,8,17), (4,9,15), (4,11,13), (4,12,16),
         (4,14,18), (5,6,17), (5,8,13), (5,10,15), (5,12,14), (5,16,18),
         (6,8,14), (6,9,16), (6,10,18), (6,13,15), (7,8,18), (7,9,10),
         (7,11,12), (7,14,17), (8,11,16), (8,12,15), (9,11,14), (9,13,17),
         (10,12,17), (10,13,16), (11,15,18)}
    prod, good = pasches(S)
    prescribed = {(0,3,4), (1,3,5), (1,4,6), (4,5,7), (3,6,7),
                  (2,3,8), (2,5,9), (1,8,9), (2,4,10), (0,8,10),
                  (2,6,11), (1,10,11)}
    family = [e for e in good if set(e[0]) <= prescribed]
    assert len(family) == 4
    before = stats["paired orderings"]
    inspect(list(range(19)), S, prod, family, stats)
    assert stats["paired orderings"] == before + 2
    inspect(list(range(19)), S, prod, good, stats)
    assert stats["transitive"] > 0 and stats["paired orderings"] > 0
    print(stats)


if __name__ == "__main__":
    main()

