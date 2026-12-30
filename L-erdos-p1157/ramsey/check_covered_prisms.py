"""Finite audit of the variable-root rule and output decoding in covered-prisms.md.

We use small local thresholds. The estimates requiring M to diverge are
hand proofs. All chosen slots, output witnesses and supports are checked.
"""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random

rng = Random(119703)
stats = Counter()


def trial(n, threshold, spare):
    # The first and last coordinates live in separate copies of the same range.
    def arms(inc):
        a, i, j = inc
        return {(a, j, i), (i, j, a), (i, 0, i)}

    def vertices(E):
        return {(k, v) for c in E for k, v in enumerate(c)}

    def cells(incs):
        return set().union(*(arms(inc) for inc in incs))

    def pair(r):
        return tuple(sorted(x[1] for x in r))

    def append_record(r):
        selected.append(r)
        for inc in r:
            if inc not in used:
                A[inc[0]] += 1
                I[inc[1]] += 1
                J[inc[2]] += 1
                used.add(inc)

    def verify():
        k = len(used)
        E = cells(used)
        v = len(vertices(E))
        assert len(E) == 2*k+len(I)
        assert v == 1+2*len(A)+len(J)+2*len(I)
        h = len(E)+3-v
        assert h >= 0 and h == 2+2*k-len(I)-len(J)-2*len(A)
        assert len(A) <= k/threshold+1
        assert len(forced) <= 2*len(A)
        return len(E), h

    origins = {n+a: [(n+a, i, (a ^ i)+1) for i in range(n)] for a in range(n)}
    full = cells(inc for l in origins.values() for inc in l)
    for i, j in combinations(range(3), 2):
        assert len({(e[i], e[j]) for e in full}) == len(full)
    seed = tuple(origins[n][:2])
    single = origins[n][2:2+spare]
    guard = [tuple(origins[n+r][:2]) for r in range(n//2, n//2 + 2*spare, 2)]
    bad_j = {u[2] for r in guard for u in r} | {u[2] for u in single}
    bad_i = {u[1] for u in single}
    bad_a = {r[0][0] for r in guard}
    assert len(bad_j) == 3*spare
    roots = {}
    slots = defaultdict(list)
    for a, l in origins.items():
        if a in bad_a:
            continue
        roots[a] = [inc for inc in l if inc[1] not in bad_i and inc[2] not in bad_j]
        for r in combinations(roots[a], 2):
            slots[pair(r)].append(r)
    assert min(len(l) for l in slots.values()) >= 2
    for repeat in range(10):
        selected = []
        used = set()
        I, J, A, fills = Counter(), Counter(), Counter(), Counter()
        forced = set()
        append_record(seed)
        oldW = 6
        exact = repeat % 2 == 0
        e = rng.randrange(21, 605)
        while True:
            d, h = verify()
            s, t = (h % 3, h//3) if exact else (0, 0)
            W = d + 2*s + 3*t
            assert W <= oldW+14
            oldW = W
            if W >= e-19:
                break
            missing = next((a for a in A if A[a] < threshold), None)
            old_deg = len(used)-len(I)
            if missing is not None:
                a = missing
                free = [x for x in roots[a] if x not in used]
                assert len(free) >= 2
                r = tuple(rng.sample(free, 2))
                fills[a] += 1
                assert fills[a] <= A[a]
                stats['fill'] += 1
            elif h >= 2:
                free = [a for a in roots if a not in A]
                assert free
                r = tuple(rng.sample(roots[rng.choice(free)], 2))
                stats['new'] += 1
            else:
                assert old_deg + len(used)-len(J) < 2*len(A)
                i = next(i for i in I if I[i] == 1)
                assert i not in forced
                forced.add(i)
                old = next(r for r in selected if i in pair(r))
                free = [r for r in slots[pair(old)] if r != old]
                r = rng.choice(free)
                assert any(x[1] == i and x not in used for x in r)
                stats['singleton'] += 1
            append_record(r)
            assert len(used)-len(I) >= old_deg
        assert 6 <= e-W <= 19
        x, y = next((u, v) for u in range(7) for v in range(5) if 3*u+4*v == e-W)
        chosen = set(rng.sample(single, x))
        records = rng.sample(guard, y+s)
        chosen.update(u for r in records[:y] for u in r)
        chosen.update(r[0] for r in records[y:])
        E = cells(used | chosen)
        assert len(E) == d+3*x+4*y+2*s
        assert 3+len(E)-len(vertices(E)) == h-s
        assert all((inc[1], 0, inc[1]) in E for inc in chosen | used)
        # Disjoint triangles on private coordinates.
        for k in range(t):
            lo = 3*n+2*k
            E.update({(lo+1, lo, lo), (lo, lo+1, lo), (lo, lo, lo+1)})
        assert len(E) == e and len(vertices(E)) <= e+3
        if exact:
            assert len(vertices(E)) == e+3
            stats['exact'] += 1
        stats['partial_'+str(s)] += 1
        stats['disjoint'] += t
        possible = {inc for a in origins for inc in origins[a] if arms(inc) <= E}
        assert possible == used | chosen and len(possible) <= e
        assert len({(a, j, i) for a, i, j in possible}) == len(possible)
        assert len({(i, j, a) for a, i, j in possible}) == len(possible)
        w = len(selected)-1-sum(fills.values())
        H = 1+2*sum(fills.values())+w+x+y+s+t
        assert 3*H+3+3*w+y >= e and w <= 3*len(A)
        stats['unions'] += 1


if __name__ == '__main__':
    for _ in range(4):
        for k in (6, 9, 15, 22):
            trial(64, k, 8)
    for d in range(0, 701):
        for dh in range(-2, 7):
            if d+dh >= 0:
                assert (d+dh)+(d+dh)%3-(d+d%3) <= 8
                stats['jump'] += 1
    print(dict(stats))
