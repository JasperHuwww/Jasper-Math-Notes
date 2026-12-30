"""Finite accounting for five-crosses.md. No asymptotic removal constants."""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(1157363)
data = Counter()


def table(n):
    perm = [rng.sample(range(n), n) for _ in range(3)]
    p = rng.choice([.42, .61, .82, 1.])
    return {(perm[0][i], perm[1][j], perm[2][(i+j) % n])
            for i, j in product(range(n), repeat=2) if rng.random() < p}


def finite(n, E):
    data['boards'] += 1
    P = {(a, b): t for a, b, t in E}
    T = {(b, t): a for a, b, t in E}
    M = {(a, t): b for a, b, t in E}
    assert len(E) == len(P) == len(T) == len(M)
    faces = list(combinations(range(4), 3))

    def triples(item):
        return [tuple(item[k] for k in ix) for ix in faces]

    tri = set()
    for (a, s, t), (r, b, z) in product(E, repeat=2):
        if a != r and t == z and (r, s) in P:
            tri.add((a, s, r, b))
    for L in [tri, {v for v in tri if rng.randrange(2)},
              {(a, s, r, b) for a, s, r, b in tri
               if (a, b) not in P and (a, P[r, s]) not in M
               and (b, P[r, s]) not in T}]:
        f = [dict() for _ in faces]
        for q in L:
            for j, v in enumerate(triples(q)):
                assert v not in f[j]
                f[j][v] = q
        acc = [Counter() for _ in faces]
        for a, s, p, b in product(range(n), repeat=4):
            ts = triples((a, s, p, b))
            if not all(k in f[j] for j, k in enumerate(ts)):
                continue
            t, z = P[a, s], P[p, b]
            records = [(a, s, p, M[p, t]), (a, s, T[b, t], b),
                       (a, M[a, z], p, b), (T[s, z], s, p, b)]
            for j, k in enumerate(ts):
                assert f[j][k] == records[j] and records[j] in L
                acc[j][records[j]] += 1
            if t != z:
                assert len(set(records)) == 4
                assert (a, z) in M and (p, t) in M and (p, s) in P
                assert (s, z) in T and (b, t) in T
                data['independent lifts'] += 1
        for counts in acc:
            assert set(counts) == L and all(1 <= val <= n for val in counts.values())
            data['root degrees'] += len(counts)

    # Test (7) for positive and induced versions.
    coords = [(0, 1, set(P)), (0, 2, set(M)), (1, 2, set(T))]
    missing = {(0, 1, 0, 1), (0, 2, 0, 2), (1, 2, 1, 2)}
    for stage in range(4):
        seen = set()
        for e, h, k in product(E, repeat=3):
            a, s, t = e
            p, b, z = h
            r, d, c = k
            if stage <= 2 and t != z or stage <= 1 and p != r or stage == 0 and s != d:
                continue
            fixed = [(), (s,), k, ()][stage]
            free = [(a, t, r, c), (b, t, d, c), (a, s, p, b), e[:2]+h[:2]+k[:2]][stage]
            if stage < 3:
                for j, v in enumerate(triples(free)):
                    key = (j, fixed, v)
                    assert key not in seen
                    seen.add(key)
                    data['diagonal faces'] += 1
            if stage and (n > 5 or rng.randrange(3)):
                continue
            cells = (e, h, k)
            absent = {(i, j, x, y) for i in range(3) for j in range(3) if i != j
                      for x, y, R in coords if (cells[i][x], cells[j][y]) not in R}
            if stage == 0:
                assert absent <= missing
            if absent <= missing:
                data['positive stage '+str(stage)] += 1
            if absent == missing:
                data['induced stage '+str(stage)] += 1


def matchings(V):
    if not V:
        yield ()
        return
    i, W = V[0], V[1:]
    yield from matchings(W)
    for j in W:
        for rest in matchings(tuple(k for k in W if k != j)):
            yield ((i, j),)+rest


def component(V, edges):
    seen = {V[0]}
    for _ in V:
        for i, j in edges:
            if i in seen or j in seen:
                seen.update((i, j))
    return len(seen) == len(V)


def boundary(d, edges):
    for l in range(1, len(d)+1):
        for sub in combinations(d, l):
            S = {v for pair in sub for v in pair}
            if sum(i in S and j in S for i, j in edges) > 3*l-2:
                return False
    return True


def peel(V, d, left, right):
    if not d:
        return
    inp = {(v, k): (v, k) for v in V for k in [0, 1]}
    for k, colour in enumerate((left, right)):
        for i, j in colour:
            inp[j, k] = inp[i, k]
    equations = [{inp[v, k] for v in pair for k in [0, 1]} for pair in d]
    assert all(len(eq) == 4 for eq in equations)
    for fixed in combinations(set(inp.values()), 3):
        work = equations[:]
        while work:
            freq = Counter(a for eq in work for a in eq)
            single = [a for a in freq if freq[a] == 1 and a not in fixed]
            assert single
            work = [eq for eq in work if single[0] not in eq]
        data['peelings'] += 1


def inspect(V, D):
    edges = set().union(*D)
    if len(edges) != sum(map(len, D)) or not component(V, edges):
        return
    avail = [i for i in range(3) if boundary(D[i], edges)]
    data['connected diagrams'] += 1
    if len(edges) <= len(V)+1:
        assert avail
    if not avail:
        data['outside condition'] += 1
        return
    i = avail[0]
    peel(V, D[i], D[(i+1) % 3], D[(i+2) % 3])
    data['first colours'] += 1


for n in range(3, 8):
    for _ in range(12):
        finite(n, table(n))
for size in range(2, 6):
    V = tuple(range(size))
    for D in product(list(matchings(V)), repeat=3):
        inspect(V, D)
for size in range(6, 11):
    V = tuple(range(size))
    for _ in range(120):
        D = []
        for j in range(3):
            order = rng.sample(V, size)
            D.append(tuple(sorted(tuple(sorted(e)) for e in zip(order[::2], order[1::2])
                                  if rng.random() < .9)))
        inspect(V, D)
print(dict(sorted(data.items())))
