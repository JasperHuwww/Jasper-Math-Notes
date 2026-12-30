"""Independent one-direction prediction and coordinate change audit."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

from check_codex_paired_directions import latin, choose


def audit_faces(records, n, P, counts):
    for r in range(n):
        S = [t for t in records if t[0] == r]
        if not S:
            continue
        # The degree cutoff is set by the actual mass at this anchor.
        size = len(S)
        deg = [Counter((t[1], t[k]) for t in S) for k in range(2, 8)]
        assert all(max(v.values()) <= n for v in deg)
        S = [t for t in S if all(4*n*n*deg[k-2][t[1], t[k]] >= size for k in (4, 5))]
        S, _ = choose(S, (1, 6), 4)
        S, _ = choose(S, (1, 7), 5)
        assert 32*len(S)*n**6 >= size**3
        # Table (15) in position indices from (r,s,x,b,c,d,y,z).
        forms = [((1, 3, 4, 5), (2, 6, 7)), ((1, 3, 7, 6), (2, 5, 4)),
                 ((1, 4, 7, 2), (6, 5, 3))]
        for axis, (key, trg) in enumerate(forms):
            face = [{} for j in range(4)]
            forward = [{} for _ in range(5)]
            inverse = [{} for _ in range(3)]
            for t in S:
                a, b, c, d = row = tuple(t[j] for j in key)
                x, y, z = cell = tuple(t[j] for j in trg)
                assert P[[(x, y), (x, z), (z, x)][axis]] == [z, y, y][axis]
                for h, ((i, j), v) in enumerate((((a, b), x), ((a, c), y), ((a, d), z),
                                                ((c, d), x), ((b, d), y))):
                    assert forward[h].setdefault((i, j), v) == v
                    if h < 3:
                        assert inverse[h].setdefault((i, v), j) == j
                for pos in range(4):
                    triple = row[:pos]+row[pos+1:]
                    assert triple not in face[pos]
                    face[pos][triple] = cell
            seen = set()
            for row in product(range(n), repeat=4):
                cells = tuple(p.get(row[:k]+row[k+1:]) for k, p in enumerate(face))
                if None in cells:
                    continue
                a, b, c, d = row
                (X, Y, _), (x1, y1, z), (x2, y2, z2), (x, y, _) = cells
                assert (X, Y, x, y, z) == (x1, y2, x2, y1, z2)
                assert tuple(tab[a, v] for tab, v in zip(inverse, (x, y, z))) == (b, c, d)
                assert (cells, a) not in seen
                seen.add((cells, a))
                if x != X:
                    assert y != Y and len(set(cells)) == 4
                    counts["boxes " + "ZYX"[axis]] += 1
                else:
                    assert len(set(cells)) == 1
                    counts["collapsed"] += 1
            assert len(seen) >= len(S)


def test(n, E, counts):
    P, T, A = latin(E), latin((x, z, y) for x, y, z in E), latin((y, z, x) for x, y, z in E)
    M, L = {}, {}
    pool = defaultdict(Counter)
    for x, b in product(range(n), repeat=2):
        i = x, b
        M[i] = {P[x, t]: P[b, t] for t in range(n) if (x, t) in P and (b, t) in P}
        L[i] = {T[x, d]: T[b, d] for d in range(n) if (x, d) in T and (b, d) in T}
        for (r, s), (c, y) in product(M[i].items(), L[i].items()):
            pool[r, s, c][y] += 1
    H = {k: v.most_common(1)[0][0] for k, v in pool.items()}
    failure = sum(sum(v.values())-v[H[k]] for k, v in pool.items())
    DY = sum(sum(v.values())**2-sum(q*q for q in v.values()) for v in pool.values())
    assert failure**2 <= n**3*DY
    cutoff = max(1, n//3)
    records = defaultdict(list)
    for i, t in M.items():
        x, b = i
        if min(len(t), len(L[i])) < cutoff:
            continue
        for (r, s), (c, y) in product(t.items(), L[i].items()):
            if y != H[r, s, c] or (x, y) not in P:
                continue
            d, z = P[x, c], P[x, y]
            assert M[i][z] == d
            records[z, d].append((r, s, x, b, c, d, y, z))
    p = sum(map(len, records.values()))
    pairs = trials = 0
    first_paid = set()
    second_paid = set()
    selected = defaultdict(set)
    for (z, d), group in records.items():
        freq = Counter(t[2:4] for t in group)
        assert max(freq.values()) <= n
        for t in group:
            r, s = t[:2]
            i = t[2:4]
            for j, mul in freq.items():
                xp, bp = j
                for c0 in L[i].keys() & L[j].keys():
                    trials += 1
                    pairs += mul
                    y0 = L[i][c0]
                    if y0 != L[j][c0]:
                        key = (i, j, z, c0, r)
                        assert key not in first_paid and M[i][z] == M[j][z]
                        first_paid.add(key)
                        continue
                    assert M[i[::-1]][s] == r and L[i[::-1]][y0] == c0
                    if H[s, r, y0] != c0:
                        key = (i[::-1], s, y0, d, bp)
                        assert key not in second_paid
                        second_paid.add(key)
                        continue
                    v = P[bp, y0]
                    assert P[xp, c0] == v
                    X = A[H[s, r, T[bp, v]], v]
                    assert X == xp and P[X, T[bp, d]] == z
                    assert t not in selected[bp, v]
                    selected[bp, v].add(t)
    assert pairs*n**3 >= (cutoff*p)**2
    assert trials*n >= pairs
    assert len(first_paid) <= n*DY and len(second_paid) <= n**2*failure
    assert sum(map(len, selected.values())) + len(first_paid) + len(second_paid) == trials
    if selected:
        keep = max(selected.values(), key=len)
        assert len(keep)*n**2 >= trials - n*DY - n**2*failure
        audit_faces(sorted(keep), n, P, counts)
    counts['boards'] += 1
    counts['paired probes'] += pairs
    counts['trials'] += trials
    counts['disagreement'] += len(first_paid)
    counts['inverse error'] += len(second_paid)
    counts['recoveries'] += sum(map(len, selected.values()))


def main():
    stats = Counter()
    rng = Random(147856)
    for n in range(2, 8):
        plus = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        test(n, plus, stats)
        for _ in range(3):
            test(n, [e for e in plus if rng.randrange(4)], stats)
    pi = list(permutations(range(3)))
    prod = [(i, j, pi.index(tuple(p[k] for k in q))) for i, p in enumerate(pi)
            for j, q in enumerate(pi)]
    test(6, prod, stats)
    for _ in range(6):
        test(6, [e for e in prod if rng.randrange(6)], stats)
    for n in range(4, 9):
        for _ in range(5):
            grid = list(product(range(n), repeat=3))
            rng.shuffle(grid)
            used, cells = set(), []
            for t in grid:
                pairs = {(j, t[:j]+t[j+1:]) for j in range(3)}
                if used.isdisjoint(pairs):
                    cells.append(t)
                    used.update(pairs)
            test(n, cells, stats)
    print(dict(stats))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
