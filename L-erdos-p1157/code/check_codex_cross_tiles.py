"""Finite accounting for cross-tiles, with all thresholds in counts."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(1157308)
stats = Counter()


def trial(n, m, mode):
    ids = list(range(n))
    if mode == 1:
        rng.shuffle(ids)
    label = lambda x, t: (t-x) % n if mode != 2 else x ^ t
    g = n//m
    board = {(x, t): label(x, t) for x, t in product(range(n), repeat=2)
             if not mode or rng.random() < .76}
    p = {(x, j): t for (x, t), j in board.items()}
    T = {(j, t): x for (x, t), j in board.items()}
    A = {i: ids[i] % g for i in ids}
    names = {(x, t): (A[i], x % g, rng.randrange(2) if mode else 0)
             for (x, t), i in board.items() if not mode or rng.random() < .93}
    X, Z = defaultdict(set), defaultdict(set)
    X0, Z0 = defaultdict(set), defaultdict(set)
    groups = defaultdict(set)
    for (x, t), B in names.items():
        i = board[x, t]
        groups[A[i]].add(B)
        X[B].add(x)
        Z[B].add(t)
        X0[i, B].add(x)
        Z0[i, B].add(t)
    overlap = max(sum(x in sets[B] for B in Bs)
                  for sets in (X, Z) for Bs in groups.values() for x in ids)
    top = max(len(U) for sets in (X, Z) for U in sets.values())
    for i in ids:
        for B, C in product(groups[A[i]], repeat=2):
            if B != C:
                assert not (X0[i, B] & X0[i, C] or Z0[i, B] & Z0[i, C])
            assert {p[x, i] for x in X0[i, B]} == Z0[i, B]
    fibres = defaultdict(lambda: defaultdict(list))
    for (x, t), j in board.items():
        for i in ids:
            if (i, t) not in T or (x, i) not in p or i == j:
                continue
            a, v = T[i, t], p[x, i]
            if (a, t) in names and (x, v) in names:
                B, C = names[x, v], names[a, t]
                fibres[a, j, v][A[i], B, C].append((x, i, t))
    # No angle assumption needed for this counting part.
    for h in (1, 2, 3):
        L = {}
        for Bs in groups.values():
            for B, C in product(Bs, repeat=2):
                count = Counter(board[x, t] for x in X[B] for t in Z[C] if (x, t) in board)
                L[B, C] = {j for j in count if count[j] >= h}
                assert len(L[B, C])*h <= len(X[B])*len(Z[C])
                stats['lists'] += 1
            for B in Bs:
                for j in ids:
                    assert sum(j in L[B, C] for C in Bs)*h <= overlap*len(X[B])
                    assert sum(j in L[C, B] for C in Bs)*h <= overlap*len(Z[B])
                    stats['degree pairs'] += 1
        good = defaultdict(set)
        for (a, j, v), bins in fibres.items():
            assert len(bins) <= g*overlap**2
            assert sum(len(c) for c in bins.values() if len(c)<h) <= (h-1)*g*overlap**2
            for (A0, B, C), records in bins.items():
                assert all(len({e[k] for e in records}) == len(records) for k in range(3))
                if len(records) < h:
                    continue
                assert j in L[B, C]
                for x, i, t in records:
                    assert x in X0[i, B] and t in Z0[i, C]
                    assert x in X[B] and t in Z[C] and A0 == A[i]
                    good[x, j].add(i)
                    stats['certified'] += 1
        for _ in range(30):
            xs = rng.choices(ids, k=2)
            js = rng.choices(ids, k=2)
            K = set(ids)
            for x, j in product(xs, js):
                K &= good[x, j]
            stats['positive tuples'] += bool(K)
            if n <= 8:
                missed = sum(i not in K and l not in K for i, l in product(ids, repeat=2))
                assert missed == (n-len(K))**2
                stats['sampling'] += 1
            for i in K:
                for j in js:
                    for x in xs:
                        b = names[x, p[x, i]]
                        c = names[T[i, p[x, j]], p[x, j]]
                        assert j in L[b, c]
        assert top <= n


for n, m in ((6, 2), (8, 2), (8, 4), (12, 3), (16, 4), (18, 6)):
    for mode in range(3 if n & (n-1) == 0 else 2):
        for _ in range(4):
            trial(n, m, mode)
            stats['boards'] += 1
print(dict(stats))
