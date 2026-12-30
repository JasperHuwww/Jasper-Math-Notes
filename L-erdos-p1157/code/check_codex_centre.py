"""Finite accounting checks for centre-split.md, allowing every angle error."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random
from check_codex_pivots import partial_latin


def triangles(n, E):
    xy = {(i, j): t for i, j, t in E}
    xz = {(i, t): j for i, j, t in E}
    yz = {(j, t): i for i, j, t in E}
    assert len(xy) == len(xz) == len(yz) == len(E)
    arcs = {}
    for a, s, t in E:
        for b in range(n):
            if (b, t) not in yz or (a, b) in xy:
                continue
            r = yz[b, t]
            if (r, s) not in xy:
                continue
            c = xy[r, s]
            if (a, c) not in xz and (b, c) not in yz:
                arcs[t, r, a] = a, b, c, r, s, t
    return arcs, xy, xz, yz


def dual(tr):
    a, b, c, r, s, t = tr
    return c, b, a, t, s, r


def record(tr, p, xy, xz):
    a, b, c, r, s, t = tr
    z = xy[p, b]
    return tr, p, z, (p, t) in xz, (r, z) in xz, ((p, c) in xz) == ((a, z) in xz)


def orientation(n, E, data, family, stats):
    arcs, xy, xz, yz = data
    total = Counter()
    neg = Counter()
    for tr in arcs.values():
        a, b, c, r, s, t = tr
        for p in range(n):
            if (p, b) not in xy or (p, s) not in xy:
                continue
            _, _, z, sign, opp, same = record(tr, p, xy, xz)
            neg[sign] += not same
            total[sign, 'bad'] += ((r, xy[p, s]) in xz) == ((p, c) in xz)
    covered = set()
    for tr in arcs.values():
        a, b, c, r, s, t = tr
        covered.add((b, s, t))
        covered.add((s, b, t))
    for p, t in product(range(n), repeat=2):
        sign = (p, t) in xz
        B = [i for i in range(n) if (p, i) in xy and (i, t) in yz]
        pairs = [(yz[b, t], xy[p, s]) for b, s in product(B, repeat=2)]
        total[sign, 'bias'] += 2*sum(pair in xz for pair in pairs)-len(pairs)
        for b, s in product(B, repeat=2):
            left = (yz[b, t], xy[p, s]) in xz
            right = (yz[s, t], xy[p, b]) in xz
            total[sign, 'K'] += left and right
            total[sign, 'comp'] += not (left or right)
            total[sign, 'unused'] += left == right and (b, s, t) not in covered
    for bit in (True, False):
        assert total[bit, 'K'] - total[bit, 'comp'] == total[bit, 'bias']
        residual = total[bit, 'K'] + total[bit, 'comp'] - total[bit, 'unused']
        assert abs(residual-2*neg[bit]) <= 2*total[bit, 'bad']
        stats['bit tests'] += 1
        stats['occupied words' if bit else 'missing words'] += total[bit, 'K']
    extras = set()
    cycles = 0
    for t, r, a in arcs:
        for p in range(n):
            keys = [(t, r, a), (t, a, p), (t, p, r)]
            if any(k not in arcs or arcs[k] not in family for k in keys):
                continue
            triples = [arcs[k] for k in keys]
            records = [record(tr, i, xy, xz) for tr, i in zip(triples, (p, r, a))]
            assert all(bit and not opp and (i, tr[4]) not in xy
                       for tr, i, z, bit, opp, same in records)
            assert sum(same for *_, same in records) in (1, 3)
            if records[0][-1]:
                extras.add(records[0][:3])
            cycles += 1
    assert 3*len(extras) >= cycles
    stats['ordered directed cycles'] += cycles
    stats['positive cycle tests'] += len(extras)
    return extras, neg, total


def marked_check(n, data, D, stats):
    arcs, xy, xz, yz = data
    bias = hit = miss = 0
    for p, t in xz:
        A = [b for b in range(n) if (b, t) in yz and (p, b) in xy]
        S = [b for b in A if (yz[b, t], b, t) in D]
        B = [b for b in S if (p, b, xy[p, b]) in D]
        for b, s in product(B, S):
            first = (yz[b, t], xy[p, s]) in xz
            second = (yz[s, t], xy[p, b]) in xz
            hit += first and second
            miss += not (first or second)
            bias += int(first) + int(second) - 1
        stats['asymmetric marked rectangles'] += len(B) != len(S) and bool(B)
    assert hit == miss + bias
    neg = bad = 0
    for a, b, c, r, s, t in arcs.values():
        if not {(a, s, t), (r, b, t), (r, s, c)} <= D:
            continue
        for p in range(n):
            if (p, t) not in xz or (p, b) not in xy or (p, s) not in xy:
                continue
            z = xy[p, b]
            if (p, b, z) not in D:
                continue
            neg += ((p, c) in xz) != ((a, z) in xz)
            bad += ((p, c) in xz) == ((r, xy[p, s]) in xz)
            stats['marked occupied comparisons'] += 1
    assert neg <= hit + miss + bad
    stats['ordered three-mark hits'] += hit


def trial(n, E, rng, stats, full=True):
    data = triangles(n, E)
    arcs, xy, xz, yz = data
    flip = [(t, b, a) for a, b, t in E]
    other = triangles(n, flip)
    assert set(other[0].values()) == {dual(tr) for tr in arcs.values()}
    family = {tr for tr in arcs.values() if full or rng.random() < .84}
    g = [[1 if (x, z) in xz else -1 for z in range(n)] for x in range(n)]
    gram_x = [[sum(a*b for a, b in zip(row, col)) for col in g] for row in g]
    gram_z = [[sum(g[x][i]*g[x][j] for x in range(n)) for j in range(n)]
              for i in range(n)]
    fourth = sum(v*v for row in gram_x for v in row)
    assert fourth == sum(v*v for row in gram_z for v in row)
    for b in range(n):
        positions = [(i, z) for i, t, z in E if t == b]
        sq = sum(sum(g[a][z]*g[i][c] for i, z in positions)**2
                 for a, c in product(range(n), repeat=2))
        trace = sum(gram_x[i][j]*gram_z[z][w] for i, z in positions
                    for j, w in positions)
        assert sq == trace <= fourth
        stats['matrix tests'] += 1
    Z, neg, total = orientation(n, E, data, family, stats)
    U, neg2, alt = orientation(n, flip, other, {dual(tr) for tr in family}, stats)
    X = {(dual(tr), p, z) for tr, z, p in U}
    assert Z.isdisjoint(X)
    for bit in (True, False):
        assert total[bit, 'K'] == alt[bit, 'K']
    pos = set()
    base = set()
    for tr in family:
        for p in range(n):
            if (p, tr[1]) not in xy:
                continue
            _, _, z, bit, opp, same = record(tr, p, xy, xz)
            key = tr, p, z
            if same:
                pos.add(key)
            if (bit and (p, tr[4]) in xy) or (opp and (tr[4], z) in yz):
                base.add(key)
    assert not (X | Z) & base and X | Z <= pos
    assert len(pos) >= len(base) + len(X) + len(Z) - neg[True] - neg2[True]
    costs = Counter()
    groups = defaultdict(list)
    for s in range(n):
        for i, j in permutations(range(n), 2):
            if (i, s) not in xy or (j, s) not in xy:
                continue
            if (i, xy[j, s]) in xz and (j, xy[i, s]) not in xz:
                groups[s, xz[i, xy[j, s]]].append((i, j))
    for (s, b), pairs in groups.items():
        for (i, j), (k, l) in permutations(pairs, 2):
            if len({i, j, k, l}) < 4:
                continue
            def S(u, v):
                return (u, xy[v, s]) in xz
            if any(S(u, v) == S(v, u) for u, v in product((i, j), (k, l))):
                continue
            tr = l, b, xy[k, s], k, s, xy[l, s]
            if arcs.get((xy[l, s], k, l)) != tr or S(i, l) != S(j, k):
                continue
            _, _, z, bit, opp, same = record(tr, i, xy, xz)
            assert bit != opp and z == xy[j, s] and (s, z) in yz
            assert same == (S(i, k) != S(j, l))
            deg = sorted(sum(S(u, v) for v in (i, j, k, l) if v != u)
                         for u in (i, j, k, l))
            assert same == (deg in ([0, 2, 2, 2], [1, 1, 1, 3]))
            if not same:
                for sig in (True, False):
                    costs[sig, bit == sig] += 1
            stats['clean arc pairs'] += 1
            stats['diamonds'] += same
    for bit in (True, False):
        assert costs[bit, True] <= neg[bit] and costs[bit, False] <= neg2[bit]
    marks = {e for e in E if rng.random() < .80}
    marked_check(n, data, marks, stats)
    marked_check(n, other, {(t, b, a) for a, b, t in marks}, stats)
    stats['systems'] += 1


if __name__ == '__main__':
    rng = Random(1157175)
    counts = Counter()
    for E in partial_latin(3):
        trial(3, E, rng, counts)
    for n in (6, 8, 11, 14, 17, 22):
        for k in range(12):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            rho = rng.uniform(.41, .72)
            E = [(p[i], q[j], r[(i+j) % n]) for i, j in product(range(n), repeat=2)
                 if rng.random() < rho]
            trial(n, E, rng, counts, k % 2 == 0)
    print(dict(counts))
