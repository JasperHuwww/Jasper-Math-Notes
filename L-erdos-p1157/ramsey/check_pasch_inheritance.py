"""Independent finite localization checks. No asymptotic conclusion from data."""
from collections import Counter, defaultdict
from itertools import combinations as choose, permutations
from random import Random
from check_fano_roots import binary, block, cyclic


def prepare(S, stats):
    product = {(i, j): k for B in S for i, j, k in permutations(B)}
    assert len(product) == 6*len(S)
    good = []
    for four in choose(S, 4):
        six = set().union(*four)
        if len(six) > 7:
            continue
        stats["small outputs"] += 1
        for B in four:
            sec = next(C for C in four if C != B and set(C).intersection(B))
            rest = [C for C in four if C not in (B, sec)]
            used = set(B).union(sec)
            third = next(C for C in rest if len(used.intersection(C)) >= 2)
            last, = [C for C in rest if C != third]
            assert len(used.union(third).intersection(last)) >= 2
            stats["rooted outputs"] += 1
        if len(six) == 6:
            assert all(sum(a in B for B in four) == 2 for a in six)
            opp = {e for e in choose(sorted(six), 2) if not any(set(e) <= set(B) for B in four)}
            vals = [product[e] for e in opp if e in product]
            if len(vals) == len(set(vals)):
                good.append((four, six, opp))
    return product, good


def deficits(V, S, records, stats):
    P = {(x, y): z for B in S for x, y, z in permutations(B)}
    T = set()
    edges = defaultdict(set)
    r = 0
    for four, six, opp in records:
        for B in four:
            assert B in S
            T.update((B, t) for t in six-set(B))
        for x, y in opp:
            if (x, y) in P:
                C = block(x, y, P[x, y])
                for s in six-{x, y}:
                    edges[C, s].add((x, y))
            else:
                r += 1
    assert len(T) == 12*len(records) and not T.intersection(edges)
    d = {}
    states = {}
    L = triples = 0
    for C in S:
        for s in V-set(C):
            key = C, s
            missing = {x for x in C if (x, s) not in P}
            L += len(missing)
            G = edges.get(key, set())
            triples += len(G) == 3
            states[key] = (key in T, G, missing)
            if key in T:
                d[key] = (0, 0)
                continue
            free = {x for x in C if x not in missing and not any(x in e for e in G)}
            slot = set()
            arcs = set()
            for x in free:
                X = P[x, s]
                B = block(x, X, s)
                source = set()
                for y in set(C)-{x}:
                    G0 = edges.get((B, y), set())
                    if tuple(sorted((x, X))) not in G0:
                        continue
                    assert tuple(sorted((x, s))) not in G0
                    source.add(y)
                    if len(G0) == 2:
                        assert (y, x) not in arcs and (y, s) in P
                        arcs.add((x, y))
                assert len(source) in (0, 2)
                if source:
                    slot.add(x)
            first = len(free)-len(slot)
            second = [3, 2, 0, 0][len(G)]-len(missing)-len(arcs)
            assert first >= 0 and second >= 0
            d[key] = first, second
    assert sum(3*i+2*j for i, j in d.values()) == (
        15*len(S)*(len(V)-3)+18*triples-312*len(records)+64*r-5*L)
    stats["flags"] += len(d)
    return states, d


def restrict(V, S, product, select, U, whole, stats):
    states, old = whole
    sub = {B for B in S if set(B) <= U}
    new_states, new = deficits(U, sub, [rec for rec in select if rec[1] <= U], stats)
    exits = sum(1 for (x, y), z in product.items() if {x, y} <= U and z not in U)
    diff = sum(old[k] != new[k] for k in new)
    changes = sum(states[k] != new_states[k] for k in new)
    assert changes <= 4*len(U)*exits
    assert diff <= 29*len(U)*exits
    for j in range(2):
        assert sum(d[j] for d in new.values()) <= sum(d[j] for d in old.values())+87*len(U)*exits
    stats["state changes"] += changes
    stats["deficit changes"] += diff
    stats["closed"] += not exits
    stats["restrictions"] += 1


def main():
    stats = Counter()
    rng = Random(1157963)
    plane = sorted(binary(7))
    examples = [(7, [B for j, B in enumerate(plane) if mask >> j & 1]) for mask in range(128)]
    for n, L in [(13, cyclic(13, [(0, 1, 4), (0, 2, 7)])), (15, binary(15))]:
        for keep in (1, .95, .88, .8, .7, .6, .5):
            examples.append((n, [B for B in sorted(L) if rng.random() < keep]))
    for n, S in examples:
        V = set(range(n))
        product, good = prepare(S, stats)
        for select in (good, [e for e in good if rng.random() < .6]):
            whole = deficits(V, S, select, stats)
            if n == 7:
                subsets = (set(C) for m in range(3, 8) for C in choose(V, m))
            else:
                subsets = [set(range(7))]+[set(rng.sample(range(n), rng.randrange(4, n+1)))
                                         for _ in range(35)]
            for U in subsets:
                restrict(V, S, product, select, U, whole, stats)
    print(stats)


if __name__ == "__main__":
    main()

