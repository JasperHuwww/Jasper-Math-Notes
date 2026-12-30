"""Exact finite accounting for tournament-lifts.md. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, lcm
from random import Random

from check_codex_pivots import partial_latin


def tournament(h, mask):
    return tuple((v, u) if mask >> i & 1 else (u, v)
                 for i, (u, v) in enumerate(combinations(range(h), 2)))


def lists(n, G, group, counts):
    index = defaultdict(list)
    for (x, z), s in G.items():
        for (y, w), t in G.items():
            if (x, w) in G and (y, z) in G:
                index[s, G[x, w], G[y, z], t].append((x, z))
    load = Counter(e for J in index.values() for e in J)
    assert max(load.values(), default=0) <= n*n
    # Equation (3) without the final common normalization.
    # Only use lists with l >= |C|/2, in arbitrary row classes.
    d = lcm(*range(1, n+1))
    sizes = Counter(group)
    atoms = Counter()
    for J in index.values():
        assert all(len({e[i] for e in J}) == len(J) for i in range(2))
        parts = defaultdict(list)
        for x, z in J:
            parts[group[x]].append((x, z))
        for g, V in parts.items():
            if 2*len(V) >= sizes[g]:
                for (x, _), (_, w) in product(V, repeat=2):
                    atoms[x, w] += d//len(V)
    assert max(atoms.values(), default=0) <= 2*d*n*n
    counts['lists'] += len(index)
    counts['cross atoms'] += len(atoms)
    return index


def lift(n, G, index, h, arcs, counts):
    def mark(X, Z):
        if len(set(X)) < h or any((X[i], Z[j]) not in G for i, j in arcs):
            return 0
        extra = {G[X[i], Z[j]] for i, j in arcs}
        assert G[X[0], Z[0]] not in extra
        return 2 if len(extra) == len(arcs) else 1

    diag = defaultdict(list)
    for (x, z), s in G.items():
        diag[s].append((x, z))
    rows, cols = defaultdict(set), defaultdict(set)
    marks = {}
    for M in diag.values():
        for edges in product(M, repeat=h):
            X, Z = zip(*edges)
            rows[X].add(Z)
            cols[Z].add(X)
            marks[X, Z] = mark(X, Z)
    assert len(marks) <= n**(h+1)
    assert sum(a == 1 for a in marks.values()) <= comb(len(arcs), 2)*n**h
    for N in (rows, cols):
        for ns in N.values():
            assert len(ns) <= n
            assert all(len({x[i] for x in ns}) == len(ns) for i in range(h))
    # Count by the opposite anchor and independently by the four labels.
    actual = Counter()
    for X, Z in marks:
        for Y in cols[Z]:
            for W in rows[X]:
                if (Y, W) in marks:
                    actual[marks[Y, W]] += 1
    expected = Counter()
    for J in index.values():
        for group in permutations(J, h):
            X, Z = zip(*group)
            expected[mark(X, Z)] += 1
    assert sum(actual.values()) == sum(len(J)**h for J in index.values())
    assert all(actual[v] == expected[v] for v in (1, 2))
    counts['boxes'] += len(marks)
    counts['walks'] += sum(actual.values())
    counts['marked'] += actual[1]+actual[2]
    counts['collisions'] += actual[1]
    if h == 3 and len({u for u, v in arcs}) == 3:
        counts['clean cycles'] += actual[2]


def template(h, a, b, arcs, counts):
    E = set()
    for i, j in product(range(a), range(b)):
        for r in range(h):
            E.add(((i, r), (i, j), (j, r)))
        for r, t in arcs:
            E.add(((i, r), (i, j, r, t), (j, t)))
    assert len(E) == a*b*(h+len(arcs))
    span = sum(len(set(part)) for part in zip(*E))
    assert span-len(E) == h*(a+b)-(h-1)*a*b
    for p in range(3):
        q, r = (p+1) % 3, (p+2) % 3
        shadow = {(e[q], e[r]) for e in E}
        assert len(shadow) == len(E)
        star = defaultdict(list)
        for e in E:
            star[e[p]].append((e[q], e[r]))
        for edges in star.values():
            for (x, z), (y, w) in combinations(edges, 2):
                assert (x, w) not in shadow or (y, z) not in shadow
                counts['template angles'] += 1
    if len(E) <= 24:
        for Q in combinations(E, 4):
            assert sum(len(set(part)) for part in zip(*Q)) > 7
            counts['four-sets'] += 1
    counts['templates'] += 1


def main():
    rng = Random(1157215)
    counts = Counter()

    def audit(n, E):
        G = {(x, z): s for x, s, z in E}
        assert len(G) == len(E)
        index = lists(n, G, [rng.randrange(2) for _ in range(n)], counts)
        for h, mask in ((2, 0), (3, 0), (3, 2)):
            lift(n, G, index, h, tournament(h, mask), counts)
        counts['hosts'] += 1

    for n in range(1, 4):
        for E in partial_latin(n):
            audit(n, E)
    for n in range(4, 8):
        for j in range(10):
            audit(n, [(x, s, (x+s) % n) for x, s in product(range(n), repeat=2)
                      if j == 0 or rng.randrange(10) >= j])
    for h in range(2, 6):
        for mask in range(1 << comb(h, 2)):
            for a, b in ((1, 1), (2, 3), (3, 3)):
                template(h, a, b, tournament(h, mask), counts)
    assert counts['clean cycles'] and counts['collisions']
    print(dict(sorted(counts.items())))


if __name__ == '__main__':
    main()
