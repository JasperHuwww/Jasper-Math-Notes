"""Finite accounting checks for the two-mark and occupied-centre arguments."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def audit(n, E, rng, stats, mode):
    arcs, xy, xz, yz = triangles(n, E)
    P = set(range(n)) if mode == 0 else {x for x in range(n) if rng.random() < .83}
    left = defaultdict(set)
    right = defaultdict(set)
    for x, i, t in E:
        if mode == 0 or (mode == 1 and rng.random() < .8) or (mode == 2 and i%2):
            left[t].add(i)
        if x in P and (mode == 0 or (mode == 1 and rng.random() < .8) or (mode == 2 and not i%2)):
            right[t].add(i)
    for t, p in product(range(n), P):
        U = {i for i in left[t] if (p, i) in xy}
        V = {i for i in right[t] if (p, i) in xy}
        bad = both = neither = 0
        for i, j in product(U, V):
            a = (yz[i, t], xy[p, j]) in xz
            b = (yz[j, t], xy[p, i]) in xz
            bad += a == b
            both += a and b
            neither += not a and not b
        diff = sum((x, z) in xz for x in (yz[i, t] for i in U) for z in (xy[p, j] for j in V))
        diff += sum((x, z) in xz for x in (yz[j, t] for j in V) for z in (xy[p, i] for i in U))
        assert diff-len(U)*len(V) == both-neither
        assert bad == both + neither
        stats["centre balances"] += 1
    groups = defaultdict(dict)
    comparisons = set()
    for a, j, v, x, i, t in arcs.values():
        if j in right[t] and i in left[t]:
            assert x in P
            assert t not in groups[a,j,v]
            groups[a,j,v][t] = x, i
            for p in P:
                if (p,j) in xy and (p,i) in xy:
                    assert (p,t,i,j) not in comparisons
                    comparisons.add((p,t,i,j))
                    left_bit = (p,v) in xz
                    angle_bit = (x,xy[p,i]) in xz
                    right_bit = (a,xy[p,j]) in xz
                    assert (left_bit != right_bit) == ((angle_bit == right_bit) ^ (angle_bit == left_bit))
    stats["triangles"] += sum(map(len, groups.values()))
    stats["first comparisons"] += len(comparisons)
    keys = [set(), set()]
    steps = [set(), set()]
    angle_keys = set()
    matching_edges = set()
    for (a,j,v), occ in groups.items():
        stats["largest group"] = max(stats["largest group"], len(occ))
        for x,i in occ.values():
            assert (a,x,i) not in matching_edges
            matching_edges.add((a,x,i))
    for (a,j,v), occ in groups.items():
        assert len({k for x,k in occ.values()}) == len(occ)
        assert len({x for x,k in occ.values()}) == len(occ)
        for t, u in product(occ, repeat=2):
            x,i = occ[t]
            p,l = occ[u]
            if (p,i) not in xy:
                continue
            w = xy[p,i]
            assert p in P and (p,u) in xz
            assert xy[x,i] == xy[p,l] == v
            if (a,p,i) in matching_edges:
                assert (p,t) in xz
            assert (x,i,p,j) not in angle_keys
            angle_keys.add((x,i,p,j))
            for h, val in enumerate((v, w)):
                assert (t,u,j,val) not in keys[h]
                keys[h].add((t,u,j,val))
            stats["records"] += 1
            stats["distinct occupied records"] += (p,t) in xz and t != u
            common = right[t] & right[u]
            assert j in common
            for k in common:
                if (p,k) not in xy:
                    continue
                q = xy[p,k]
                first = (yz[k,u],v) in xz
                second = (yz[k,t],w) in xz
                bridge = (a,q) in xz
                assert (first != second) == ((first == bridge) ^ (second == bridge))
                assert (p,u,l,k,t) not in steps[0]
                assert (p,t,i,k,j) not in steps[1]
                steps[0].add((p,u,l,k,t))
                steps[1].add((p,t,i,k,j))
                if k == j:
                    assert first and bridge and second == ((x,w) in xz)
                    stats["wrong diagonal"] += not second
                stats["endpoint tests"] += 1
                stats["nontrivial tests"] += len({t,u}) == 2 and len({i,l,j,k}) == 4
    stats["boards"] += 1


def main():
    stats = Counter()
    rng = Random(1157209)
    for n in (1, 2, 3):
        for E in partial_latin(n):
            audit(n, E, rng, stats, 0)
    for n in (5, 7, 8, 11, 13, 16, 23):
        for _ in range(10):
            x, y = (rng.sample(range(n), n) for __ in range(2))
            E = [(i,j,(x[i]+y[j]) % n) for i,j in product(range(n), repeat=2) if rng.random() < .57]
            for mode in range(3):
                audit(n, E, rng, stats, mode)
    for n in (8, 16, 32):
        for _ in range(6):
            E = [(i,j,i^j) for i,j in product(range(n), repeat=2) if rng.random() < .58]
            for mode in range(3):
                audit(n, E, rng, stats, mode)
    assert stats["largest group"] >= 10 and stats["nontrivial tests"] > 10
    print(dict(stats))


if __name__ == "__main__":
    main()

