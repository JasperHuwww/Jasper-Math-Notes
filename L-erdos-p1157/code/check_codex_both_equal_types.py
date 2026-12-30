"""Both constant types, pooled masks, orientation changes and fresh positives."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157357)
stats = Counter()


def activation(n, E, hidden, test, pivot):
    move = [dict() for i in range(n)]
    for e in E:
        move[e[hidden]][e[pivot]] = e[test]
    hit = [set(d.values()) for d in move]
    double = [[sum(move[i][k] in hit[j] and move[j][k] in hit[i]
                   for k in move[i].keys() & move[j].keys()) for j in range(n)]
              for i in range(n)]
    return move, hit, double


def charge(n, data, weights, strip):
    move, hit, double = data
    m, d = sum(weights.values()), len(strip)
    act = [sum(w for i, w in weights.items() if move[i].get(k) in strip)
           for k in range(n)]
    occ = [sum(w for i, w in weights.items() if z in hit[i]) for z in strip]
    success = sum(occ)
    defect = sum(w*u*double[i][j] for i, w in weights.items() for j, u in weights.items())
    assert sum(act) == success
    assert success**2 <= n*sum(x*x for x in act)
    assert sum(x*x for x in act) <= 2*sum(x*(m-x) for x in occ)+defect
    assert d*success**2 <= n*(2*success*(d*m-success)+d*defect)
    stats["two-draw bounds"] += 1
    stats["empty strips"] += not d
    return success


def check(n, E):
    ix = range(n)
    P = {(x, b): z for x, b, z in E}
    T = {(b, z): x for x, b, z in E}
    G = {(x, z) for x, b, z in E}
    strips = [{x for x in ix if (x, b) in P and rng.randrange(8)} for b in ix]
    tips = defaultdict(dict)
    for r, b, t in E:
        for s in ix:
            if (s, t) not in T or (r, s) not in P:
                continue
            a, c = T[s, t], P[r, s]
            if ((a, b) not in P and (b, c) not in T and (a, c) not in G
                    and rng.randrange(9)):
                tips[a, b, c][s] = t
    if not tips:
        return
    stats["boards"] += 1
    def sign(x, z):
        return 2*int((x, z) in G)-1
    def bits(s, p, z):
        return (int((p, s) in P), int((s, z) in T))

    # Positive incidence at a first 00. Push across the unused axis.
    for axis in (0, 2):
        forward = activation(n, E, 1, axis, 2-axis)
        backward = activation(n, E, axis, 1, 2-axis)
        maps, hit, _ = forward
        for (a, b, c), row in tips.items():
            for s in row:
                U = {p if axis == 0 else P[p, b] for p in strips[b]
                     if bits(s, p, P[p, b]) == (0, 0)}
                for k in ix:
                    pushed = Counter(maps[j][k] for j in row if k in maps[j])
                    pulled = {i for i in ix if maps[i].get(k) in U}
                    after = charge(n, backward, pushed, pulled)
                    before = errors = 0
                    for j in row:
                        if k not in maps[j]:
                            continue
                        for i in pulled:
                            pos = maps[i][k] in hit[j]
                            opp = maps[j][k] in hit[i]
                            before += 1-pos
                            errors += pos == opp
                    assert abs(after-before) <= errors
                    stats["fresh pushes"] += 1

    for sigma in (-1, 1):
        pool = {}
        second = defaultdict(Counter)
        for (a, b, c), row in tips.items():
            counts = Counter()
            paid = set()
            def prediction(s, p):
                t = row[s]
                return bits(s, p, P[p, b])[int(sign(p, t) != sigma)]
            for s, j in product(row, repeat=2):
                k = b, s, j
                u = row[j]
                assert u not in second[k]
                second[k][u] = Q(1, len(row))
                mask = [set(), set()]
                for p in strips[b]:
                    z = P[p, b]
                    first, other = bits(s, p, z), bits(j, p, z)
                    W = int(sign(p, c) == sign(a, z))
                    counts["error"] += prediction(s, p) != W
                    counts["ordered"] += prediction(s, p) == 1 and prediction(j, p) == 0
                    if first == (1, 1) and other == (0, 0):
                        counts["cross"] += 1
                        assert (s, j, p) not in paid
                        paid.add((s, j, p))
                    for i in (0, 1):
                        if first[0] != first[1] or first[i] == other[i]:
                            continue
                        counts["same", i] += 1
                        if other[0] == other[1]:
                            continue
                        mask[i].add(p)
                        counts["pool", i] += 1
                        if sign(p, u) == (sigma if i == 0 else -sigma):
                            entry = (s, j, p) if first[i] else (j, s, p)
                            assert entry not in paid
                            assert prediction(entry[0], p) == 1 and prediction(entry[1], p) == 0
                            paid.add(entry)
                            stats["reordered hits" if not first[i] else "direct hits"] += 1
                if k in pool:
                    assert pool[k] == mask
                pool[k] = mask
            for i in (0, 1):
                assert counts["pool", i] == counts["same", i]-2*counts["cross"]
            squared_errors = 0
            for p in strips[b]:
                W = int(sign(p, c) == sign(a, P[p, b]))
                errs = sum(prediction(s, p) != W for s in row)
                squared_errors += errs*errs
                stats["conditional squares"] += 1
            assert len(paid) <= counts["ordered"] == counts["error"]-squared_errors
            stats["direct 11-00"] += counts["cross"]
            stats["charged fibres"] += 1
        gdata = activation(n, E, 2, 0, 1)
        rdata = activation(n, E, 0, 2, 1)
        for (b, s, j), row in second.items():
            for i, mask in enumerate(pool[b, s, j]):
                if sigma == (-1)**(1-i):
                    charge(n, gdata, row, mask)
                else:
                    moved = {T[b, u]: w for u, w in row.items()}
                    charge(n, rdata, moved, {P[p, b] for p in mask})


for n in (4, 5, 6, 7, 8, 9, 12, 16):
    for trial in range(13):
        ratio = rng.randrange(47, 80)
        add = (lambda x, b: x ^ b) if n in (4, 8, 16) and trial % 2 else lambda x, b: (x+b) % n
        check(n, [(x, b, add(x, b)) for x in range(n) for b in range(n)
                  if rng.randrange(100) < ratio])


def phi(v):
    return v*v/(2+v)


def price(x):
    return x*x+x*x/(4+x)


assert price(Q(1, 4)) < Q(1, 10)
assert 1-4/(2+Q(1, 10))**2 < Q(1, 4)
assert phi(price(Q(1, 8))) == Q(1681, 9007680) > Q(1, 5359)
assert 8*phi(price(Q(1, 8))) > Q(1, 670)
b = phi(price(Q(1, 8)))
assert b/(1-8*b) == Q(1681, 8994232)
assert 8*b/(1-8*b) == Q(1681, 1124279) > Q(1, 669)
for i, j in product(range(51), repeat=2):
    a, c = price(Q(i, 200)), Q(j, 200)
    assert c+2*phi(max(Q(0), a-2*c)) >= 2*phi(a)
    stats["rational prices"] += 1
assert all(stats[k] for k in ["direct hits", "reordered hits", "direct 11-00"])
print(dict(stats))
