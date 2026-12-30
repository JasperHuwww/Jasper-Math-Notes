"""Independent finite tests for fano-roots. No asymptotic removal test."""
from collections import Counter
from itertools import combinations as choose, permutations, product
from random import Random


def block(*v):
    assert len(set(v)) == 3
    return tuple(sorted(v))


def binary(n):
    return {block(x-1, y-1, (x ^ y)-1) for x, y in choose(range(1, n+1), 2)}


def cyclic(n, seeds):
    return {block(*[(a+x) % n for x in seed]) for a in range(n) for seed in seeds}


def replacement(system, old, mapping):
    return (system-old) | {block(*(mapping.get(x, x) for x in e)) for e in old}


def check(n, system, marks, stats, faces=True):
    points = range(n)
    pairs = {}
    for e in system:
        for i, j, k in permutations(e):
            assert (i, j) not in pairs
            pairs[i, j] = k

    def star(x, y):
        return pairs.get((x, y))

    pasches = []
    covered = set()
    mates = set()
    bad = 0
    good = []
    opp = Counter()
    through = Counter()
    for four in choose(system, 4):
        six = set().union(*four)
        if len(six) != 6:
            continue
        assert all(sum(x in line for line in four) == 2 for x in six)
        pasches.append(four)
        through.update(four)
        adj = {edge for line in four for edge in choose(line, 2)}
        opposite = set(choose(sorted(six), 2))-adj
        assert len(opposite) == 3
        opp.update(opposite)
        labels = [star(*edge) for edge in opposite if edge in pairs]
        bad += len(set(labels)) != len(labels)
        if len(set(labels)) == len(labels):
            good.append((four, opposite))
        for tri in choose(sorted(six), 3):
            if tri in four:
                continue
            assert tri not in system
            covered.add(tri)
            if set(choose(tri, 2)) <= adj:
                assert tri not in mates
                mates.add(tri)
                tri2 = block(*(star(*edge) for edge in choose(tri, 2)))
                assert tri2 in four and not set(tri2).intersection(tri)
    P = len(pasches)
    assert len(mates) == 4*P
    F = H = Hit = 0
    J = Counter()
    full = Counter()
    for seven in choose(points, 7):
        S = set(seven)
        inside = [e for e in system if set(e) <= S]
        assert len(inside) <= 7
        if len(inside) == 7:
            H += 1
            full.update(inside)
        for six in choose(inside, 6):
            F += 1
            Hit += bool(marks.intersection(six))
            assert sorted(sum(x in e for e in six) for x in seven) == [2]*3+[3]*4
            J.update(six)
    assert bad == 3*F-14*H
    assert 4*(F-Hit) <= (n-3)*len(system-marks)
    N = n*(n-1)*(n-2)-6*len(system)
    left = N-6*len(covered)
    assert 96*P+336*H+left == N+120*F

    hist = Counter()
    roots = marked = complete = 0
    seen = [set() for _ in range(4)]
    for a, c, t in permutations(points, 3):
        p, d, s = star(a, t), star(c, t), star(a, c)
        if s == t:
            continue
        X, Y, Z = star(c, p), star(a, d), star(t, s)
        score = sum(x is not None and x == y for x, y in choose([X, Y, Z], 2))
        hist[score] += 1
        if score != 3:
            continue
        roots += 1
        u = X
        assert len({a, c, t, p, d, s, u}) == 7
        marked += block(t, u, s) in marks
        complete += star(p, d) == s
        word = (a, c, p, d)
        for i in range(4):
            face = word[:i]+word[i+1:]
            assert face not in seen[i]
            seen[i].add(face)
        assert star(a, p) == star(c, d) == t
        assert star(c, p) == star(a, d) == u
    assert roots == 24*F and complete == 168*H and marked == 4*sum(J[e] for e in marks)
    assert hist[2] == 0 and hist[1]+3*hist[3] == 72*P
    assert hist[0] == left+24*(P-bad)

    C = loss = Cm = cost = 0
    for B in system:
        out = set(points)-set(B)
        tri_cost = 18*sum(B in four and bool(marks.intersection(four)) for four in pasches)
        cost += tri_cost
        edges = {e: star(*e) for e in choose(sorted(out), 2) if star(*e) in B}
        deg = Counter()
        for tri in choose(sorted(out), 3):
            if all(e in edges for e in choose(tri, 2)):
                deg.update(tri)
        assert sum(deg.values()) == 3*through[B]
        D = Counter()
        for four in choose(sorted(out), 4):
            pool = [e for e in choose(four, 2) if e in edges]
            for five in choose(pool, 5):
                colours = Counter(edges[e] for e in five)
                D[tuple(sorted(k for k in colours if colours[k] == 2))] += 1
        assert sum(D.values()) == J[B]
        height = Counter()
        R = 0
        for a, c in choose(B, 2):
            on = {t for t in out if star(c, star(a, t)) is not None and
                  star(c, star(a, t)) == star(a, star(c, t))}
            assert len(on) == 4*opp[a, c]
            for t in on:
                p, d, u = star(a, t), star(c, t), star(c, star(a, t))
                adjacent = {block(a, t, p), block(c, t, d)}
                four = adjacent | {block(c, p, u), block(a, d, u)}
                if marks.intersection(four):
                    cost += 3 if marks.intersection(adjacent) else 2
            R += len(on)//4
            height.update(on)
            missing = len(out-on-set(deg))
            assert 3*through[B]+len(on) == n-3-missing+2*J[B]+4*D[a, c]-8*full[B]
            loss += missing
        Cb = sum(h == 3 for h in height.values())
        C += Cb
        Cm += sum(h == 3 and any(block(a, t, star(a, t)) in marks for a in B)
                  for t, h in height.items())
        assert 6*through[B]+4*R <= 2*(n-3)+Cb+8*J[B]
        stats["two squares"] += sum(h == 2 for h in height.values())
        stats["links"] += 1
    R0 = sum(opp[e] for e in opp if e not in pairs)
    assert 36*P-4*R0 <= 2*len(system)*(n-3)+C+48*F
    assert cost <= 6*len(system)*(n-3)+3*Cm+144*Hit
    if len(pairs) == n*(n-1):
        assert 2*loss == left
        assert cost == sum([0, 102, 106, 108, 108][len(marks.intersection(f))]
                           for f in pasches)
        stats["mark tests"] += 1
        stats["STS"] += 1

    for trial in range(3):
        select = [record for j, record in enumerate(good) if trial == 0 or
                  (trial == 1 and marks.intersection(record[0])) or (trial == 2 and j % 3)]
        leaf_check(system, pairs, n, marks, select, Cm, Hit, pasches, trial, stats)
    if faces:
        pre = Counter()
        for a, c, p, d in product(points, repeat=4):
            t, u, v, w, s = star(a, p), star(c, p), star(c, d), star(a, d), star(a, c)
            if None in (t, u, v, w, s) or star(t, u) != s or star(v, w) != s:
                continue
            f, g = star(t, w), star(v, u)
            if f is None or g is None or t == v:
                continue
            assert len({t, u, v, w, s, f, g}) == (6 if f == g else 7)
            blocks = {block(t, u, s), block(v, w, s), block(t, w, f), block(v, u, g)}
            assert len(blocks) == 4 and blocks <= system
            pre[t, u, v, w, s] += 1
            stats["proper"] += 1
            stats["proper marked"] += blocks <= marks
            if star(p, d) == f == g:
                stats["proper full"] += 1
        assert max(pre.values(), default=0) <= n
    stats.update({"systems": 1, "Pasch": P, "six": F, "full": H,
                  "roots": roots, "marked roots": marked, "three squares": C})


def leaf_check(system, pairs, n, marks, select, Cm, Hit, pasches, trial, stats):
    from collections import defaultdict
    triangles = set()
    edges = defaultdict(set)
    r = 0
    bc = bu = 0
    holes = set()
    for four, opposite in select:
        six = set().union(*four)
        for B in four:
            for t in six-set(B):
                assert (B, t) not in triangles
                triangles.add((B, t))
        for a, c in opposite:
            for t in six-{a, c}:
                covered = (a, c) in pairs
                if not covered:
                    assert (t, a, c) not in holes
                    holes.add((t, a, c))
                if not marks.intersection(e for e in four if t in e):
                    bc += covered
                    bu += not covered
            if (a, c) not in pairs:
                r += 1
                continue
            B = block(a, c, pairs[a, c])
            for t in six-{a, c}:
                assert (a, c) not in edges[B, t]
                edges[B, t].add((a, c))
    assert not triangles.intersection(edges)
    M = len(system)*(n-3)
    counts = Counter(map(len, edges.values()))
    counts[0] = M-len(triangles)-len(edges)
    e0, e1, e2, e3 = (counts[i] for i in range(4))
    p = len(select)
    assert e0 >= 0 and M == 12*p+e0+e1+e2+e3
    assert 12*p-4*r == e1+2*e2+3*e3
    images = set()
    arcs = defaultdict(set)
    for (B, t), graph in edges.items():
        for c in B:
            nb = [x for e in graph if c in e for x in e if x != c]
            if len(nb) != 1:
                continue
            a, = nb
            s, = set(B)-{a, c}
            C = block(c, t, pairs[c, t])
            assert (C, s) not in triangles
            assert not any(c in pair for pair in edges.get((C, s), ()))
            assert (C, s, c, t) not in images
            images.add((C, s, c, t))
            if len(graph) == 2:
                assert pairs[a, pairs[s, t]] == pairs[s, pairs[a, t]]
                assert (t, c) not in arcs[C, s]
                arcs[C, s].add((c, t))
    assert len(images) == 2*(e1+e2) <= 6*e0+2*e1
    slots = Counter((C, s, c) for C, s, c, _ in images)
    assert all(v == 2 for v in slots.values())
    types = Counter(sum((c, t) in arcs.get((C, s), ()) for t in C) for C, s, c in slots)
    assert types[1] <= 2*types[0]+12*e3
    for (C, s), moves in arcs.items():
        if len(moves) == 3:
            label = "cyclic" if len({x for x, _ in moves}) == 3 else "transitive"
            stats[label] += 1
            if C == (0, 1, 2) and s == 3 and n == 16 and trial == 0:
                stats["template "+label] += 1
    assert sum(map(len, arcs.values())) == 2*e2 <= 3*e0+2*e1
    assert 15*M+18*e3-312*p+44*r == 3*(3*e0-e2)+2*(3*e0+2*e1-2*e2)
    degrees = Counter(x for x, _ in pairs)
    L2 = sum(v*(n-1-v) for v in degrees.values())
    missing = mixed = tri_missing = 0
    for B in system:
        for t in set(range(n))-set(B):
            lost = {x for x in B if (x, t) not in pairs}
            if (B, t) in triangles:
                tri_missing += len(lost)
                continue
            missing += len(lost)
            mixed += 0 < len(lost) < 3
            assert not any((B, t, x) in slots for x in lost)
            assert all(x not in lost and y not in lost for x, y in arcs.get((B, t), ()))
    assert tri_missing == 4*r and 2*(missing+tri_missing) == L2
    assert e2+missing <= 3*e0
    assert 2*e2+missing+mixed <= 3*e0+2*e1
    assert 624*p+5*L2+4*mixed <= 30*M+36*e3+128*r
    stats["missing inside"] += tri_missing
    stats["missing outside"] += missing
    stats["mixed targets"] += mixed
    if trial == 1:
        assert len(holes) == 4*r
        assert bc+bu == 2*sum([6, 3, 1, 0, 0][len(marks.intersection(f))]
                              for f, _ in select)
        assert 3*e3 <= 3*Cm+bc
        weights = [0, 23, 25, 26, 26]
        ksum = sum(weights[len(marks.intersection(f))] for f in pasches)
        assert 12*ksum <= 15*M+18*Cm+936*Hit+44*r
        t3 = sum(3 if marks.intersection({block(t, a, pairs[t, a]), block(t, c, pairs[t, c])})
                 else 2 for t, a, c in holes)
        assert 2*t3 == 24*r-2*bu
        assert 72*ksum+12*mixed+4*bu <= 90*M-15*L2+32*t3+108*Cm+5616*Hit
        stats["weighted leaf tests"] += 1
    stats["leaf images"] += len(images)
    stats["two-square arcs"] += 2*e2
    stats["selections"] += 1


def main():
    stats = Counter()
    rng = Random(1157957)
    plane = sorted(binary(7))
    for mask in range(128):
        S = {e for j, e in enumerate(plane) if mask >> j & 1}
        check(7, S, {e for e in S if 0 in e}, stats)
    for mask in range(128):
        marks = {e for j, e in enumerate(plane) if mask >> j & 1}
        check(7, set(plane), marks, stats, False)
    cases = [(9, {block(x, y, (-(x//3+y//3)) % 3*3+(-(x+y)) % 3)
                  for x, y in choose(range(9), 2)}),
             (13, cyclic(13, [(0, 1, 4), (0, 2, 7)])), (15, binary(15))]
    T = binary(15)
    for _ in range(4):
        seed = rng.sample(range(15), 2)
        two = [e for e in sorted(T) if seed[0] in e and seed[1] not in e]
        perm = dict(zip(seed, reversed(seed)))
        # A two-point trade on one alternating cycle.
        first = two[0]
        used = set(first)-set(seed)
        while True:
            ext = set().union(*(set(e)-set(seed) for e in T
                                if set(e) & set(seed) and set(e) & used))
            if ext == used:
                break
            used = ext
        old = {e for e in T if set(e) & used and set(e) & set(seed)}
        T = replacement(T, old, perm)
        cases.append((15, T))
    for n, S in cases:
        assert len(S)*6 == n*(n-1)
        for keep in (1, .95, .75, .5):
            R = {e for e in sorted(S) if rng.random() < keep}
            check(n, R, {e for e in sorted(R) if rng.random() < .6}, stats)
    for arrows in ({(0, 1), (0, 2), (1, 2)}, {(0, 1), (1, 2), (2, 0)}):
        S = {block(0, 1, 2)}
        new = iter(range(7, 16))
        for x in range(3):
            S.add(block(x, 3, 4+x))
            y, z = sorted({0, 1, 2}-{x})
            i, j = next(new), next(new)
            S.update({block(x, i, j), block(y, x+4, i), block(z, x+4, j)})
            for t, v in ((y, i), (z, j)):
                if (x, t) in arrows:
                    u = next(new)
                    S.update({block(3, v, u), block(x+4, t+4, u)})
        check(16, S, S, stats)
    assert stats["template cyclic"] == stats["template transitive"] == 1
    print(stats)


if __name__ == "__main__":
    main()

