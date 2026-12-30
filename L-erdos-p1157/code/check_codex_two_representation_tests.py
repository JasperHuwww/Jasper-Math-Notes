"""Two parameterizations, conditional double hits and exact baseline prices."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from random import Random
from itertools import combinations

rng = Random(1157350)
counts = Counter()


def defects(board, v, t):
    """For every hidden vertex and matching pivot, store the probe image."""
    images = [dict() for _ in range(n)]
    for cell in board:
        images[cell[v]][cell[t]] = cell[3-v-t]
    hits = [set(row.values()) for row in images]
    err = Counter()
    for i, row in enumerate(images):
        for j, other in enumerate(images):
            err[i, j] = sum(row[k] in hits[j] and other[k] in hits[i]
                            for k in row.keys() & other.keys())
    return images, hits, err


def one_law(data, mass, masks):
    images, hits, err = data
    # Conditional masses in one common integer unit.
    v = w = full = Q(0)
    for h, row in mass.items():
        total = sum(row.values())
        mask = masks[h]
        nmiss = sum(m*len(mask-hits[i]) for i, m in row.items())
        active = [0]*n
        for i, m in row.items():
            for y, z in images[i].items():
                if z in mask:
                    active[y] += m
        positive = total*len(mask)-nmiss
        assert sum(active) == positive
        double = sum(m*k*err[i, j] for i, m in row.items() for j, k in row.items())
        assert positive**2 <= n*sum(x*x for x in active) <= n*(2*total*nmiss+double)
        if mask:
            assert positive**2*len(mask) <= n*(2*nmiss*positive+double*len(mask))
            x, y = Q(len(mask), n), Q(nmiss, n*total)
            assert x*x/(2+x)-y <= Q(double, 2*n*total**2)
            counts["sharpened charges"] += 1
        full += double
        w += nmiss
        v += total*len(mask)
        counts["conditional comparisons"] += 1
    return v, w, full


def graph_load(board, axis, pivot):
    v = 3-axis-pivot
    images, hits, errors = defects(board, axis, pivot)
    cell = {(r[axis], r[v]): r for r in board}
    load = Counter()
    for i, j in combinations(range(n), 2):
        ways = 0
        for y in images[i].keys() & images[j].keys():
            t, u = images[i][y], images[j][y]
            if u not in hits[i] or t not in hits[j]:
                continue
            witness = {cell[a, b] for a in (i, j) for b in (t, u)}
            assert len(witness) == 4
            assert sum(len({c[d] for c in witness}) for d in range(3)) <= 7
            load.update(witness)
            ways += 1
        assert ways == errors[i, j] == errors[j, i]
        counts["pair graph witnesses"] += ways
    assert all(m <= 2*(n-1) for m in load.values())
    counts["graph load tests"] += 1


def check(board):
    P = {(x, b): z for x, b, z in board}
    T = {(b, z): x for x, b, z in board}
    G = {(x, z) for x, b, z in board}
    assert len(board) == len(P) == len(T) == len(G)
    A = [set(x for x, j in P if j == b) for b in range(n)]
    V = {(b, s): {p for p in A[b] & A[s] if (s, P[p, b]) in T}
         for b in range(n) for s in range(n)}
    tips = defaultdict(dict)
    for (b, s), rows in V.items():
        for r in rows:
            t, c = P[r, b], P[r, s]
            a = T[s, t]
            if ((a, b) in P or (b, c) in T or (a, c) in G or rng.randrange(6) == 0):
                continue
            assert s not in tips[a, b, c]
            tips[a, b, c][s] = t
    for axis, pivot in ((1, 0), (1, 2), (0, 1), (2, 1)):
        graph_load(board, axis, pivot)
    M = sum(map(len, tips.values()))
    if not M:
        return
    l = min(map(len, tips.values()))
    scale = 1
    for i in range(2, n+1):
        scale *= i
    D = sum(len(V[b, s]) for (_, b, _), row in tips.items() for s in row)
    assert D*n**2 >= M*M
    assert len({(a, b, min(row)) for (a, b, c), row in tips.items()}) == len(tips)
    assert len({(b, c, min(row)) for (a, b, c), row in tips.items()}) == len(tips)

    first = defaultdict(Counter)
    second = defaultdict(Counter)
    first_mask = {}
    second_mask = {}
    left = Counter()
    right = Counter()
    def g(p, z):
        return 2*int((p, z) in G)-1

    for omega, row in tips.items():
        a, b, c = omega
        for s, t in row.items():
            h1 = (omega, s)
            for j, u in row.items():
                h2 = (b, s, j)
                assert P[a, j] == u and T[j, u] == a and P[T[b, u], j] == c
                assert not second[h2][u]
                m = scale//len(row)
                first[h1][j] += m
                second[h2][u] += m
                left[omega, s] += m
                right[omega, j] += m
                counts["ordered pairs"] += 1
                counts["distinct pairs"] += (s != j)
    assert left == right and set(left.values()) == {scale}
    assert all(m*l <= scale for row in second.values() for m in row.values())
    gdata = defects(board, 2, 1)
    rdata = defects(board, 0, 1)
    moved = defaultdict(Counter)
    for (b, s, j), row in second.items():
        for u, weight in row.items():
            r = T[b, u]
            assert not moved[b, s, j][r] and P[r, b] == u
            moved[b, s, j][r] = weight
    for axis in (0, 1):
        lifts = defects(board, 1, 2 if not axis else 0)
        images, hits, errors = lifts
        for (a, b, c), row in tips.items():
            outside = set(range(n)) - set(images[b])
            loading = Counter()
            allowed = {}
            for s in row:
                outputs = {P[p, b] if axis else p for p in V[b, s]}
                allowed[s] = {k: z for k, z in images[s].items()
                              if k in outside and z in outputs}
                loading.update(allowed[s].keys())
            common = sum(k*k for k in loading.values())
            assert common*len(outside) >= sum(loading.values())**2
            misses = sum(len(set(allowed[s].values())-hits[j]) for s in row for j in row)
            assert common <= 2*misses + sum(errors[s, j] for s in row for j in row)
            counts["outside comparisons"] += 1
    for sigma in (-1, 1):
        firstdata = defects(board, 1, 2 if sigma == -1 else 0)
        nbad = hit = pay = extra = actual = flip = 0
        other = {}
        for (omega, s), row in first.items():
            a, b, c = omega
            t = tips[omega][s]
            first_mask[omega, s] = (V[b, s] if sigma == -1 else {P[p, b] for p in V[b, s]})
            def X(j, u, p):
                bit = (p, j) in P if g(p, u) == sigma else (j, P[p, b]) in T
                return 2*int(bit)-1
            for p in A[b]:
                nbad += X(s, t, p) != g(p, c)*g(a, P[p, b])
            for j, m in row.items():
                u = tips[omega][j]
                miss = {p for p in V[b, s] if
                        ((p, j) not in P if sigma == -1 else (j, P[p, b]) not in T)}
                second_mask[b, s, j] = miss
                alt = {p for p in V[b, s] if
                       ((p, j) not in P if sigma == 1 else (j, P[p, b]) not in T)}
                other[b, s, j] = {P[p, b] for p in alt}
                for p in alt:
                    other_bit = g(T[b, u], P[p, b])
                    flip += m*(other_bit == g(p, u))
                    extra += m*(other_bit == -1)
                    actual += m*(g(p, u) == 1)
                    if g(p, u) == 1:
                        assert X(s, t, p) == 1 and X(j, u, p) == -1
                        counts["opposite after transport"] += 1
                for p in miss:
                    if g(p, u) == -1:
                        assert X(s, t, p) == 1 and X(j, u, p) == -1
                        counts["opposite predictions", sigma] += 1
                        hit += m
                for p in A[b]:
                    W = g(p, c)*g(a, P[p, b])
                    pay += m*int((X(s, t, p) == 1 and W == -1) or
                                 (X(j, u, p) == -1 and W == 1))
        v, w, _ = one_law(firstdata, first, first_mask)
        vv, ww, cost = one_law(gdata, second, second_mask)
        _, e2, c2 = one_law(rdata, moved, other)
        assert v == D*scale and w == vv and ww == hit <= pay == nbad*scale
        assert e2 == extra and abs(extra-actual) <= flip and hit+actual <= pay
        assert c2*l <= scale**2*n*n*sum(rdata[2].values())
        # The second, pre-square-root error in unnormalized units.
        assert cost*l <= scale**2*n*n*sum(gdata[2].values())
        counts["law pairs"] += 1
    counts["boards"] += 1


for n in (4, 5, 6, 7, 8, 9, 10, 12, 16):
    for trial in range(16):
        bias = rng.randrange(45, 80)
        check([(x, y, (x^y if n in (4, 8, 16) and trial % 4 else (x+y) % n))
               for x in range(n) for y in range(n) if rng.randrange(100) < bias])
assert all(counts["opposite predictions", s] > 0 for s in (-1, 1))
assert Q(1, 8)**4/(2+Q(1, 8)**2) == Q(1, 8256)
print(dict(counts))
