"""Finite audit of the two-pivot injections, boxes and exact extensions."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random

from check_isolated_arcs import systems


def check(n, edges, rng, stats, keep=1):
    E = set(edges)
    rows = range(n)
    axes = range(3)
    orders = list(permutations(axes))
    at = {}
    deg = Counter()
    for e in E:
        for i in axes:
            deg[i, e[i]] += 1
        for i, j, k in orders:
            assert (i, j, e[i], e[j]) not in at
            at[i, j, e[i], e[j]] = e

    def cell(i, j, x, y):
        return at.get((i, j, x, y))

    def arm(root, h, k):
        return h[:k] + root[k:k+1] + h[k+1:]

    def actual(u):
        return tuple(v for v in zip(*u))

    B = [0]*3
    both = [0]*3
    D = Counter()
    d = Counter()
    for e, f in permutations(E, 2):
        for k in axes:
            if e[k] != f[k]:
                continue
            i, j = [a for a in axes if a != k]
            m = int(bool(cell(i, j, e[i], f[j]))) + int(bool(cell(i, j, f[i], e[j])))
            if m == 2:
                both[k] += 1
            if m == 0:
                B[k] += 1
                D[e, k] += 1
                for a in i, j:
                    d[a, k, e[a], f[a]] += 1
    assert sum(D.values()) == sum(B)
    for i, j in permutations(axes, 2):
        assert sum(d[i, j, x, y] for x in rows for y in rows) == B[j]

    roots = defaultdict(list)
    signed = 0
    for h in product(rows, repeat=3):
        data = [cell(i, j, h[i], h[j]) for i, j in ((1, 2), (0, 2), (0, 1))]
        signed += (-1)**data.count(None)
        if not all(data):
            continue
        root = tuple(e[k] for k, e in enumerate(data))
        if any(cell(i, j, root[i], root[j]) for i, j in combinations(axes, 2)):
            continue
        assert all(arm(root, h, k) in E for k in axes)
        if rng.random() <= keep:
            roots[root].append(h)
    # The exact signed angle count, with diagonal corrections.
    variances = [sum((2*deg[i, x]-n)**2 for x in rows) for i in axes]
    for k in axes:
        assert 4*(B[k]-both[k]-len(E)) == (n**3 - 2*n*len(E) - signed
                                          - sum(variances) + variances[k])
        stats["angle_identities"] += 1

    bound = max(1, n//5)
    nb = {}
    for i in axes:
        j, k = [a for a in axes if a != i]
        for x in rows:
            nb[i, x] = {y for y in rows if x == y or min(d[i, j, x, y], d[i, k, x, y]) >= bound}
        assert bound*(sum(len(nb[i, x]) for x in rows)-n) <= min(B[j], B[k])

    seen = set()
    bad_pivots = Counter()
    failed = Counter()
    low = 0
    area = n*sum(len(nb[0, u]) for u in rows)*sum(len(nb[1, v]) for v in rows)
    boxes = defaultdict(set)
    box_triangles = 0
    charge = 0
    expensive = 0
    degree_cost = 0
    keyed = set()
    common = Counter()
    pair_mass = Counter()
    for (edge, pivot), value in D.items():
        for i in axes:
            common[i, edge[i]] += value
    for i in axes:
        assert sum(common[i,x] for x in rows) == sum(B)
    for root, L in roots.items():
        m = len(L)
        a, b, c = root
        sections = actual(L)
        assert all(len(set(s)) == m for s in sections)
        for h in L:
            key = (a, h[0], h[1])
            assert key not in keyed
            keyed.add(key)
            assert cell(0,1,a,h[1])[2] == h[2]
            assert cell(0,1,h[0],h[1]) and cell(0,2,h[0],h[2])
            expensive += m*int(any(len(nb[i, h[i]]) > 2*m for i in (0, 1)))
            degree_cost += m*int(any(D[arm(root, h, k), w] > 2*m for k, w in product(axes, repeat=2)))
        for u, v in product(*sections[:2]):
            captured = [(i, j) for i, j, t in L if i in nb[0, u] and j in nb[1, v]]
            if not captured:
                continue
            used = boxes[b, u, v]
            assert used.isdisjoint(captured)
            used.update(captured)
            charge += len(captured)
            assert len(used) <= len(nb[0, u])*len(nb[1, v])
            ntri = sum(bool(cell(0, 1, i, j)) for i, _ in captured for _, j in captured)
            assert ntri >= len(captured)
            box_triangles += ntri
            stats["mixed_anchors"] += int((u, v) not in captured)
        for h in L:
            for i in axes:
                j, k = [x for x in axes if x != i]
                d1, d2 = D[arm(root,h,j),j], D[arm(root,h,k),k]
                if min(d1,d2) >= bound:
                    pair_mass[i,h[i]] += 1
                z = sum(q != h and not any(
                    cell(i,w,h[i],q[w]) or cell(i,w,q[i],h[w]) for w in (j,k))
                        for q in L)
                assert z <= min(d1,d2)
                stats["common_tests"] += 1
        for h, q in permutations(L, 2):
            stats["ordered"] += 1
            C = {arm(root, w, k) for w in (h, q) for k in axes}
            assert len(C) == 6 and all(len(set(s)) == 3 for s in actual(C))
            if cell(0,1,h[0],q[1]) and cell(0,2,h[0],cell(0,1,a,q[1])[2]):
                ex = C | {cell(0,1,h[0],q[1]), cell(0,2,h[0],q[2])}
                assert len(ex) == 8 and sum(len(set(s)) for s in actual(ex)) == 11
                stats["L_offdiag"] += 1
            hits = defaultdict(list)
            for i, j, k in orders:
                e = cell(i, j, h[i], q[j])
                if e is not None:
                    hits[k].append((i, j, e))
                    assert e not in C and sum(len(set(s)) for s in actual(C | {e})) == 10
                    stats["extensions7"] += 1
            if not hits:
                stats["blocked"] += 1
                for i in axes:
                    j, k = [a for a in axes if a != i]
                    key = (i, h[i], q[i], root[j], root[k])
                    assert key not in seen
                    seen.add(key)
                    bad_pivots[i, h[i], q[i]] += 1
                low += int(any(q[i] not in nb[i, h[i]] for i in (0, 1)))
                continue
            if len(hits) >= 2:
                for k, l in combinations(hits, 2):
                    for left, right in product(hits[k], hits[l]):
                        extended = C | {left[2], right[2]}
                        assert len(extended) == 8 and all(3 <= len(set(s)) <= 4 for s in actual(extended))
                        assert sum(len(set(s)) for s in actual(extended)) == 11
                        stats["different_axes"] += 1
                continue
            k, records = next(iter(hits.items()))
            for i, j, e in records:
                assert not cell(j, k, q[j], h[k])
                if len(records) == 2:
                    stats["same_axis_twice"] += 1
                x = cell(j, k, root[j], e[k])
                if x:
                    assert x[i] not in (root[i], h[i], q[i])
                    extended = C | {e, x}
                    assert len(extended) == 8 and sum(len(set(s)) for s in actual(extended)) == 11
                    stats["forced_exact"] += 1
                else:
                    middle = arm(root, h, j)
                    other = arm(root, q, j)
                    assert D[middle, i] and D[middle, j]
                    key = (i, j, k, middle, e, other)
                    assert key not in seen
                    seen.add(key)
                    failed[i, j, k, middle, e] += 1
                    stats["failed"] += 1
    for (i, x, y), z in bad_pivots.items():
        j, k = [a for a in axes if a != i]
        assert z <= d[i, j, x, y]*d[i, k, x, y]
    for (i, j, k, middle, e), z in failed.items():
        assert z <= D[middle, j]
    for pos, cnt in pair_mass.items():
        assert cnt*bound**2 <= common[pos]**2
        stats["square_tests"] += 1
    assert low <= 4*bound*sum(B)
    assert charge <= area and sum(map(len, boxes.values())) == charge
    assert 2*expensive <= n*n*sum(len(nb[i, x]) for i in (0, 1) for x in rows)
    assert 2*degree_cost <= 3*n*sum(B)
    stats["boards"] += 1
    stats["boxes"] += len(boxes)
    stats["charge"] += charge
    stats["box_triangles"] += box_triangles
    stats["lost_at_low_degree"] += low


def main():
    stats = Counter()
    rng = Random(4927082)
    for n, E in systems():
        check(n, E, rng, stats)
    for n in (8, 16):
        for k in range(45):
            # Thin addition, occasionally protecting the three arms at root zero.
            rate = (.10, .22, .45, .60)[k % 4]
            E = [(a, b, a^b) for a, b in product(range(n), repeat=2)
                 if (a or b) and ((k % 3 and (not a or not b or a == b)) or rng.random() < rate)]
            check(n, E, rng, stats, [1, .6, .9][k % 3])
    print(dict(stats))


if __name__ == "__main__":
    main()
