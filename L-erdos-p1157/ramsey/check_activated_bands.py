"""Finite accounting checks for activated-bands.md, using integer arithmetic."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod
from random import Random

rng = Random(1157355)
stats = Counter()


def check_sublist(D, F, n):
    """Compare the second list relation with graph triangles using the sublist shadows."""
    I = range(n)
    for w in I:
        selected = {(u, y): D[y, u] for u, y in product(I, repeat=2)
                    if (y, u) in D and (y, w) in D and rng.randrange(4)}
        us = {(u, s): y for (u, y), s in selected.items()}
        xs = {(x, s) for (u, x), s in selected.items()}
        triangles = {(u, x, s) for u, x, s in product(I, repeat=3)
                     if (u, x) in selected and (u, s) in us and (x, s) in xs}
        image = {(u, x, s) for (u, y), s in selected.items() for x in I
                 if (u, x) in selected and (x, s) in F}
        assert triangles <= image and len(triangles) >= len(selected)
        for u, x, s in triangles:
            y = us[u, s]
            assert D[y, u] == s and (y, w) in D and (x, w) in D
        stats["sublist triangles"] += len(triangles)


def check_comparisons(fibres, D, E, P, n):
    arcs, vertices = Counter(), Counter()
    for (s, c, b, d), copies in fibres.items():
        stats["distinct-entry active copies"] += len(copies)
        assert all(len({v[k] for v in copies}) == len(copies) for k in range(3))
        slots = [(0, 1, b), (1, 2, c), (0, 2, d)]
        for v in copies:
            assert len(set(v)) == 3
            for i in v:
                vertices[s, i] += 1
            for l, h, k in slots:
                assert D[v[l], P[s, v[h]]] == k
                arcs[s, v[l], v[h], k] += 1
        for v, v1 in product(copies, repeat=2):
            if v == v1:
                continue
            stats["ordered active comparisons"] += 1
            pos = [(i, P[s, j]) in E for i, j in zip(v, v1)]
            rev = [(j, P[s, i]) in E for i, j in zip(v, v1)]
            assert any(pos[l] == pos[h] for l, h, k in slots)
            if sum(pos) < 2 and sum(rev) < 2:
                stats["forced double holes"] += 1
                assert any(not a and not b1 for a, b1 in zip(pos, rev))
            for l, h, k in slots:
                i, j, ip, jp = v[l], v[h], v1[l], v1[h]
                p, t = ip, P[s, j]
                assert D[i, t] == k and D[j, t] == s
                assert P[k, p] == P[s, jp]
                assert (pos[l], pos[h]) == ((i, P[s, p]) in E, (j, P[k, p]) in E)
                if pos[l] and pos[h] and len({i, j, ip, jp}) == 4:
                    arms = {(p, P[s, p]), (p, P[k, p]), (i, t), (j, t)}
                    cells = arms | {(i, P[s, p]), (j, P[k, p])}
                    assert len(cells) == 6 and arms <= D.keys() and cells <= E.keys()
                    assert E[i, P[s, p]] not in (s, k) and E[j, P[k, p]] not in (s, k)
                    assert len({a for a, _ in cells}) + len({a for _, a in cells}) + len(
                        {E[pair] for pair in cells}) <= 10
                    stats["disjoint positive centres"] += 1
    assert max(arcs.values(), default=0) <= 3*n
    assert max(vertices.values(), default=0) <= 3*n*n


def check_board(D, E, n):
    I = range(n)
    F = {(y, s) for (y, u), s in D.items()}
    H = {(s, u) for (y, u), s in D.items()}
    FE = {(y, s) for (y, u), s in E.items()}
    P = {(s, y): u for (y, u), s in D.items()}
    T = {(s, u): y for (y, u), s in D.items()}
    assert len(P) == len(T) == len(F) == len(H) == len(D)
    check_sublist(D, F, n)
    # Use B = raw / 4. Absolute raw entries are cubes, so (6) is integral after scaling.
    perm = rng.sample(I, n)
    raw = [[(8 if n >= 4 and j == perm[i] else (0 if n == 4 else 1))
            * rng.choice([-1, 1]) for j in I] for i in I]
    assert all(sum(a*a for a in v) <= n*16 for v in raw + list(zip(*raw)))
    all2 = one2 = both2 = 0
    fibres = defaultdict(list)
    marginals = [Counter() for _ in I4]
    sums = [[0]*5 for j in I]
    norms = [0, 0]
    for y, x, u in product(I, repeat=3):
        for i, (q, v) in enumerate((((y, u), (x, u)), ((u, y), (u, x)))):
            if q in D and v in D:
                norms[i] += sum((a*b)**2 for a, b in zip(raw[D[q]], raw[D[v]]))
    assert max(norms) <= n**4*4**4
    for y, x, u, w in product(I, repeat=4):
        cells = ((y, u), (y, w), (x, u), (x, w))
        if not all(cell in D for cell in cells):
            continue
        lam = s, c, b, d = tuple(D[cell] for cell in cells)
        for i in I4:
            marginals[i][lam[:i]+lam[i+1:]] += 1
        stats["ordered rectangles"] += 1
        q = 0
        for j in I:
            v = [raw[t][j] for t in lam]
            val = prod(v)
            q += val
            sums[j][0] += abs(val)
            for i in I4:
                sums[j][1+i] += abs(val)*(abs(v[i]) > 4)
        top = (s, w) in H
        low = (b, w) in H
        left = (x, s) in F
        all2 += q*q
        one2 += q*q*top
        both2 += q*q*top*low
        if top and left and len(set(lam)) == 4:
            z = T[s, w]
            fibres[lam].append((x, y, z))
            if low:
                stats["three marks, host bit "+str(int((x, c) in FE))] += 1
                if (x, c) in F:
                    stats["four marked"] += 1
    assert one2**2 <= all2*both2
    assert all(max(m.values(), default=0) <= n for m in marginals)
    for j in I:
        for i in range(5):
            factors = [sum({0: 0, 1: 1, 8: 16}[abs(raw[t][j])] for t in I
                           if l != i or abs(raw[t][j]) > 4) for l in range(1, 5)]
            assert sums[j][i]**4 <= n**4 * prod(factors)**3
            stats["Holder bounds"] += 1
    check_comparisons(fibres, D, E, P, n)
    stats["boards"] += 1


I4 = range(4)
for n in range(3, 10):
    for case in range(7):
        a, b, c = (rng.sample(range(n), n) for _ in range(3))
        full = {(a[i], b[j]): c[(i+j) % n] for i, j in product(range(n), repeat=2)}
        E = {k: v for k, v in full.items() if not case or rng.randrange(10) >= case}
        D = {k: v for k, v in E.items() if case in (0, 2, 4, 6) or rng.randrange(5)}
        for transpose in (False, True):
            check_board(D, E, n)
            D, E = ({(u, y): s for (y, u), s in M.items()} for M in (D, E))
assert stats["forced double holes"] > 0 and stats["disjoint positive centres"] > 0
print(dict(stats))

