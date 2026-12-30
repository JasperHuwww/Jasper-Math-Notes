"""Bounds for adjacent intersections, class triples and grouped traces."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(1157309)
out = Counter()


def trial(n, m, form):
    rows = range(n)
    g = n//m
    mask = list(rows)
    if form == 1:
        rng.shuffle(mask)
    def lab(x, z):
        return x ^ z if form == 2 else (z-x) % n
    A = {i: mask[i] % g for i in rows}
    mark = {}
    X, Z, groups = defaultdict(set), defaultdict(set), defaultdict(set)
    for x, z in product(rows, repeat=2):
        i = lab(x, z)
        if form and rng.random() < .18:
            continue
        a = A[i]
        t = (a, x % g, rng.randrange(2) if form else 0)
        mark[x, z] = t
        groups[a].add(t)
        X[t].add(x)
        Z[t].add(z)
    def overlap(sets):
        return max(sum(v in sets[s] for s in grp) for grp in groups.values() for v in rows)
    b = max(overlap(X), overlap(Z))
    h = max(len(U) for sets in (X, Z) for U in sets.values())
    low = max(2, m//2)
    count, misses, fibre = Counter(), Counter(), Counter()
    zeta = defaultdict(set)
    for x, y, z, t in product(rows, repeat=4):
        S, T, U, V = [mark.get(e) for e in ((x, z), (x, t), (y, z), (y, t))]
        if not (S and T and U and V):
            continue
        a, c, d, f = word = (S[0], T[0], U[0], V[0])
        count[word] += 1
        gaps = [len(X[S]&X[T]), len(X[U]&X[V]), len(Z[S]&Z[U]), len(Z[T]&Z[V])]
        for j, v in enumerate(gaps):
            if v < low:
                misses[word, j] += 1
        if min(gaps) < low:
            continue
        fibre[x, z, c, d] += 1
        zeta[c, d].add((x, z, S, T, U))
    assert max(count.values(), default=0) <= n*m**3
    assert max(misses.values(), default=0) <= (low-1)*b*b*n*m*m
    assert max(fibre.values(), default=0) <= m*m
    out['words'] += len(count)
    out['thin corner cases'] += len(misses)
    if not zeta:
        return
    P, Q = max(zeta, key=lambda a: len(zeta[a]))
    def assign(grp, sets):
        return {v: rng.choice(deck) for v in rows
                if (deck := [s for s in grp if v in sets[s]])}
    xt = assign(groups[P], X)
    zu = assign(groups[Q], Z)
    triples = defaultdict(set)
    for x, z, S, T, U in zeta[P, Q]:
        if xt[x] == T and zu[z] == U:
            triples[T, S[0], U].add((x, z))
    by = [Counter() for _ in range(3)]
    def key(w, j):
        return w[:j]+w[j+1:]
    for w in triples:
        for j in range(3):
            by[j][key(w, j)] += 1
    for j in [0, 2]:
        assert max(by[j].values(), default=0)*low**2 <= (h*b)**2
    assert max(by[1].values(), default=0) <= h*h
    used = [set(), set(), set()]
    selected = {}
    for w in sorted(triples, key=lambda t: -len(triples[t])):
        if any(key(w, j) in used[j] for j in range(3)):
            continue
        for j in range(3):
            used[j].add(key(w, j))
        selected[w] = triples[w]
    if not selected:
        return
    coarse = {(T, U): a for T, a, U in selected}
    fine = {e: a for (T, a, U) in selected for e in selected[T, a, U]}
    reduced = {e: a for e, a in fine.items() if mask[lab(*e)]//g < (m+1)//2}
    def entries(E):
        W = Counter()
        M = defaultdict(dict)
        for (x, z), a in E.items():
            M[z][x] = a
        for p, q in product(M.values(), repeat=2):
            c = Counter((p[x], q[x]) for x in p.keys() & q.keys())
            for (a, y), (d, j) in product(c, repeat=2):
                W[a, j, y, d] += c[a, y]*c[d, j]
        return W
    R, S = entries(reduced), entries(coarse)
    assert all(v <= h**4*S[k] for k, v in R.items())
    def fourth(D):
        by = defaultdict(dict)
        for (i, j, a, d), v in D.items():
            by[i, j][a, d] = v
        return sum(sum(row[x]*col[x] for x in row.keys() & col.keys())**2
                   for row, col in product(by.values(), repeat=2))
    assert fourth(R) <= h**16*fourth(S)
    if form == 0:
        assert len(selected) == g*g and len(fine) == n*n
        assert entries(fine) == Counter({k: m**4*v for k, v in S.items()})
        out['full equality boards'] += 1
    out['traces'] += 1
    out['nonzero traces'] += bool(R)
    out['triples'] += len(selected)


for n, m in ((6, 2), (6, 3), (8, 2), (8, 4), (9, 3), (12, 4)):
    for form in range(3 if n == 8 else 2):
        for _ in range(5):
            trial(n, m, form)
            out['boards'] += 1
print(dict(out))
