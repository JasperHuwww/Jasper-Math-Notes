"""Exact finite checks for the two-sided probe lift with all defects kept."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157343)
stats = Counter()


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def prod(values):
    result = 1
    for v in values:
        result *= v
    return result


def tensor(x, k):
    return [prod(t) for t in product(x, repeat=k)]


def lifted(values, m, n):
    result = [0]*(2*n)
    for p, z in m.items():
        result[p] = result[n+z] = values[p]
    return result


def check(n, cyclic=True):
    ids = range(n)
    keep = rng.choice([.42, .53, .59, .66, .72])
    a0, b0, c0 = [rng.sample(list(ids), n) for _ in range(3)]
    p = [{i: c0[(a0[i]+b0[b]) % n if cyclic else a0[i] ^ b0[b]]
          for i in ids if rng.random() < keep} for b in ids]
    t = [{z: i for i, z in pb.items()} for pb in p]
    g = [[2*int(any(pb.get(i) == z for pb in p))-1 for z in ids] for i in ids]
    active = [[int(x in pb) for x in ids] + [int(z in tb) for z in ids]
              for pb, tb in zip(p, t)]
    tips = defaultdict(list)
    for b, s in product(ids, repeat=2):
        for r, u in p[b].items():
            if u not in t[s] or r not in p[s]:
                continue
            a, c = t[s][u], p[s][r]
            if a not in p[b] and c not in t[b] and g[a][c] == -1:
                tips[a, b, c].append((s, u))
    stats['tips'] += len(tips)
    stats['multiple tips'] += sum(len(v) > 1 for v in tips.values())
    counts = Counter((b, s) for (a, b, c), v in tips.items() for s, _ in v)
    weights = {key: min(Q(13), Q(n, d)) for key, d in counts.items()}
    J = {}
    for b, s in product(ids, repeat=2):
        js = {i: int(i in p[s] and z in t[s]) for i, z in p[b].items()}
        J[b, s] = lifted(js, p[b], n)
        for i, y in p[s].items():
            q, w = int(i in p[b]), int(y in t[b])
            if q:
                diff = int(p[b][i] in t[s]) - (1-w)
                assert J[b, s][i] == q*(1-w)+diff
                stats['row angular defects'] += int(diff != 0)
            if w:
                diff = int(t[b][y] in p[s]) - (1-q)
                assert J[b, s][n+y] == w*(1-q)+diff
                stats['symbol angular defects'] += int(diff != 0)
            f, h = 2*q-1, 2*w-1
            assert 4*q*(1-w) == 1+f-h-f*h
            assert 4*w*(1-q) == 1-f+h-f*h
            stats['two orientations'] += 1
    for s, ps in enumerate(p):
        for x in ids:
            assert sum(J[b, s][x] for b in ids) == (
                sum(g[x][z] > 0 for z in ps.values()) if x in ps else 0)
    if n > 6:
        return
    k = rng.randrange(1, 4)
    indices = list(product(range(2*n), repeat=k))
    corners = list(product((0, 1), repeat=k))
    R = [[rng.randrange(-5, 6) for _ in indices] for _ in ids]
    C = [tensor(v, k) for v in active]
    for b, s in product(ids, repeat=2):
        table = dict(zip(indices, R[s]))
        lift = dict(zip(indices, C[s]))
        s1, s2, s3 = 0, 0, 0
        for rows in product(p[b], repeat=k):
            images = [tuple(n+p[b][i] if side else i
                            for side, i in zip(side_bits, rows))
                      for side_bits in corners]
            value = sum(table[pt] for pt in images)
            predicted = prod(active[s][i]+active[s][n+p[b][i]] for i in rows)
            assert predicted == sum(lift[pt] for pt in images)
            s1 += value**2
            s2 += value*prod(J[b, s][i] for i in rows)
            s3 += value*predicted
            stats['lift tuples'] += 1
        copied_r = []
        copied_a = []
        for point in indices:
            if any(not active[b][i] for i in point):
                copied_r.append(0)
                copied_a.append(0)
                continue
            rows = tuple(i if i < n else t[b][i-n] for i in point)
            copied_r.append(sum(table[tuple(n+p[b][i] if side else i
                for side, i in zip(side_bits, rows))] for side_bits in corners))
            copied_a.append(prod(active[s][i]+active[s][n+p[b][i]] for i in rows))
        assert dot(R[s], copied_r) == s1
        assert dot(R[s], tensor(J[b, s], k)) == s2
        assert dot(R[s], copied_a) == s3
        assert s2*s2 <= s1*(sum(J[b, s])//2)**k
        stats['adjunction tests'] += 1
    for (a, b, c), v in tips.items():
        test = lifted({i: (1+g[i][c]*g[a][z])//2 for i, z in p[b].items()}, p[b], n)
        for s, u in v:
            terms = {}
            for i, z in p[b].items():
                I, H = active[s][i], active[s][n+z]
                terms[i] = (I+H, g[i][u]*(H-I))
                assert sum(terms[i]) == 2*(H if g[i][u] == 1 else I)
            for rows in product(terms, repeat=k):
                actual = prod(2*test[i] for i in rows)
                split = sum(prod(terms[i][side] for side, i in zip(bits, rows))
                            for bits in corners)
                assert abs(actual-split) <= (2**(k-1))*sum(
                    abs(2*test[i]-sum(terms[i])) for i in rows)
                stats['product expansions'] += 1
                stats['repetitions'] += int(len(set(rows)) < k)
    # Test the column factorization by a quadratic form in a label vector.
    x = [rng.randrange(-3, 4) for _ in ids]
    for _ in range(3):
        trace, energy, left, count, support = Q(0), Q(0), Q(0), 0, 0
        coord = rng.choice(indices)
        direct = [Q(0)]*n
        for (a, b, c), v in tips.items():
            kept = [s for s, _ in v if rng.randrange(3)]
            if not kept:
                continue
            m = len(kept)
            support += 1
            count += m
            w = lifted({i: (1+g[i][c]*g[a][z])//2 for i, z in p[b].items()}, p[b], n)
            val = prod(w[i] for i in coord)
            trace += sum(weights[b, s]**2 for s in kept)/(n*n*m)
            col = sum(weights[b, s]*x[s] for s in kept)
            energy += col**2/(n*n*m)
            left += col*val/(n*n)
            for s in kept:
                direct[s] += weights[b, s]*val/(n*n)
        assert left == dot(x, direct)
        assert left**2 <= energy*count/(n*n)
        assert trace*n*n <= 169*support
        assert all(0 <= v <= 1 for v in direct)
        stats['weighted projections'] += 1


for n in range(2, 10):
    for _ in range(16):
        check(n, n not in (4, 8) or bool(rng.getrandbits(1)))
assert all(stats.values())
print(dict(stats))
