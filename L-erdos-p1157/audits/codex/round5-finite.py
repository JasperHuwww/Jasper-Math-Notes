"""Independent finite tests for round 5. Standard library only, no input files."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def small_span(cells, h):
    return sum(len(set().union(*edges)) <= h + 3
               for edges in combinations(cells, h))


def stats(cells):
    # Each row pair defines an injective partial map between column labels.
    by_row = {}
    for x, y, z in cells:
        by_row.setdefault(x, {})[y] = z
    diag = cycle = path = 0
    for r, s in product(by_row.values(), repeat=2):
        inv = {z: y for y, z in r.items()}
        shift = {y: inv[s[y]] for y in r.keys() & s.keys() if s[y] in inv}
        for y, z in shift.items():
            diag += z in s
            cycle += shift.get(z) == y
            path += z in shift
    return diag, cycle, path


def latin_test(cells):
    a = len(cells)
    tagged = [frozenset(enumerate(t)) for t in cells]
    degree = Counter(v for e in tagged for v in e)
    quads = [set().union(*q) for q in combinations(tagged, 4)]
    n4 = sum(len(q) <= 7 for q in quads)
    inter = [q for q in quads if len(q) == 6]
    attached = sum(degree[v] - 2 for q in inter for v in q)
    n5 = small_span(tagged, 5)
    rows = [stats([tuple(c[i] for i in p) for c in cells])
            for p in permutations(range(3))]
    assert all(c == a + 4*len(inter) for d, c, h in rows)
    assert sum(d-a for d, c, h in rows) == 4*(n4 + 5*len(inter))
    assert sum(h-c for d, c, h in rows) == 2*(n5-attached)
    return rows, len(inter)


def partial_tables():
    # Enumerate arbitrary partial 3 by 3 tables on three symbols, including
    # ones which have no completion of order three.
    def extend(k, chosen):
        if k == 9:
            yield list(chosen)
            return
        yield from extend(k+1, chosen)
        i, j = divmod(k, 3)
        for z in range(3):
            if all(w != z or (x != i and y != j) for x, y, w in chosen):
                chosen.append((i, j, z))
                yield from extend(k+1, chosen)
                chosen.pop()
    return extend(0, [])


def check_tables():
    count = 0
    for tab in partial_tables():
        latin_test(tab)
        count += 1
    rng = Random(260529)
    for _ in range(80):
        tab = [(x, y, x ^ y) for x, y in product(range(4), repeat=2)
               if rng.randrange(5)]
        latin_test(tab)
    source = [(i, j, (i + j) % 3) for i, j in product(range(3), repeat=2)]
    other = [(i, j, i ^ j) for i, j in product(range(2), repeat=2)]
    for n in range(1, 10):
        a = rng.sample(source, n)
        b = rng.sample(other, 1 + n % 4)
        ab = [tuple(zip(c, d)) for c, d in product(a, b)]
        ra, ia = latin_test(a)
        rb, ib = latin_test(b)
        rab, iab = latin_test(ab)
        assert all(w == x*y for l, r, t in zip(ra, rb, rab)
                   for x, y, w in zip(l, r, t))
        assert iab == len(a)*ib + len(b)*ia + 4*ia*ib
    print("Latin tables", count, "exhaustive, 80 order-four, 9 product tests")


def check_grids():
    count = 0
    for t in range(1, 5):
        f = [(0, 0, 0)] + [edge for j in range(1, t+1)
                            for edge in [(0, j, j), (j, 0, j)]]
        private = [2] + [1, 0]*t
        d = f[:3]
        for bits in product([0, 1], repeat=len(f)):
            edges = {(i, j): {(k, x, y) for k, (x, y) in enumerate(zip(a, b))}
                     for i, a in enumerate(f) for j, b in enumerate(d)
                     if not (bits[i] and private[i] == private[j])}
            assert len(set().union(*edges.values())) == len(edges)+3
            assert len({i for i, j in edges}) == len(f)
            assert len({j for i, j in edges}) == 3
            if len(edges) == 6:
                for (i, j), (k, l) in combinations(edges, 2):
                    assert bool(edges[i, j] & edges[k, l]) == ((j-i) % 3 != (l-k) % 3)
            count += 1
    print("Trim sets", count)


def check_lifts():
    base = sorted({tuple(sorted((x, y, x ^ y))) for x, y in combinations(range(1, 8), 2)})
    weight = {}
    for q in combinations(range(7), 4):
        v = len(set().union(*(base[i] for i in q)))
        if v <= 7:
            weight[q] = 6 if v == 6 else 1
    rng = Random(78899)
    # Encode actual points by bits. Inspect every four-set, even those
    # involving internal triples or repeated projected blocks.
    for trial in range(3):
        masks, proj = [], []
        for h, e in enumerate(base):
            perm = [rng.sample(range(3), 3) if trial else list(range(3)) for _ in e]
            for x, y in product(range(3), repeat=2):
                coords = (x, y, (-x-y) % 3)
                masks.append(sum(1 << (3*a+p[c]) for a, p, c in zip(e, perm, coords)))
                proj.append(h)
        for a in range(1, 8):
            masks.append(7 << (3*a))
            proj.append(-1)
        lifts, pasch = Counter(), Counter()
        total = 0
        for a, b, c, d in combinations(range(len(masks)), 4):
            span = bin(masks[a] | masks[b] | masks[c] | masks[d]).count("1")
            if span > 7:
                continue
            w = 6 if span == 6 else 1
            total += w
            q = proj[a], proj[b], proj[c], proj[d]
            if q[-1] >= 0 and len(set(q)) == 4:
                lifts[q] += w
                pasch[q] += (span == 6)
        assert 12*total == 5*21*20*18
        assert lifts == {q: 27*w for q, w in weight.items()}
        if trial == 0:
            assert all(pasch[q] == 9 for q in weight if weight[q] == 6)
    print("Steiner systems", 3, "base four-sets per test", len(weight))


def check_plane():
    plane = [(a, b, (-a-b) % 3) for a, b in product(range(3), repeat=2)]
    constraints = []
    for i, j in combinations(range(9), 2):
        diff = [u for u in range(3) if plane[i][u] != plane[j][u]]
        if len(diff) != 2:
            continue
        u, v = diff
        cross = [k for k, x in enumerate(plane)
                 if (x[u], x[v]) in [(plane[i][u], plane[j][v]), (plane[j][u], plane[i][v])]]
        constraints.append((i, j, *cross))
    assert len(constraints) == 27
    # For each cross pair store the 512-bit set of patterns separating it.
    bits = [sum(1 << n for n in range(512) if n >> i & 1) for i in range(9)]
    all_patterns = (1 << 512) - 1
    good = all_patterns
    for i, j, k, l in constraints:
        good &= ~(bits[i] & bits[j]) | (bits[k] ^ bits[l])
    assert max(bin(n).count("1") for n in range(512) if good >> n & 1) == 3
    viable = 0
    for s in product([-1, 0, 1], repeat=9):
        masks = all_patterns
        for i, j, k, l in constraints:
            if s[i]+s[j] > 0:
                masks &= (bits[k] ^ bits[l]) if s[k]+s[l] == 0 else 0
        if masks:
            viable += 1
            assert sum(s) <= -max(map(abs, s))
    print("Plane", 3**9, "signs,", viable, "viable under some pattern")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_tables()
    check_grids()
    check_lifts()
    check_plane()
