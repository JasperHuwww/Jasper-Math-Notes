"""Exact small graph checks for crossing-hall and crossing-tree."""
from collections import Counter
from itertools import product, combinations
from random import Random

from check_codex_latin_catalan import pairings, cross
from check_codex_crossing_rank import rank

rng = Random(197449)
stats = Counter()


def moves(n, E):
    move = [{} for _ in range(n)]
    M = [{} for _ in range(n)]
    for (x, y), s in E.items():
        M[s][x] = y
    for s, m in enumerate(M):
        assert len(set(m.values())) == len(m)
        for x, u in product(m, repeat=2):
            if x != u:
                move[s][x, m[u]] = (u, m[x])
    return move, M


def cut_test(n, E):
    # Exhaust submasks and check the permutation inequality for restricted arms.
    cells = list(E)
    board = list(product(range(n), repeat=2))
    for mask in range(1 << len(cells)):
        S = {c: E[c] for i, c in enumerate(cells) if (mask >> i) & 1}
        move, M = moves(n, S)
        for lm in range(1 << len(board)):
            H = {v for i, v in enumerate(board) if (lm >> i) & 1}
            L = sum(i in S and j not in H for a in move for i, j in a.items())
            rhs = sum((x, y) in S for m in M for x, y in product(m, m.values()))
            rhs -= sum((x, y) in H for m in M for x, y in product(m, m.values()))
            assert L+len(S) >= rhs
            stats["signed cut comparisons"] += 1


def path_check(n, E, h):
    # Use different input and output masks and a directed mask.
    B, M = moves(n, E)
    inv = [{y: x for x, y in m.items()} for m in M]
    D = list(product(range(n), repeat=2))
    step = []
    for move in B:
        g = {x: y for x, y in move.items() if x in E and rng.randrange(6)}
        step.append((g, {y: x for x, y in g.items()}))
    observed = 0
    for pairing in pairings(tuple(range(2*h))):
        for labels in product(range(n), repeat=h):
            word = [0]*(2*h)
            for s, (i, j) in zip(labels, pairing):
                word[i] = word[j] = s
            scalar = 0
            for x in range(n):
                y = x
                for i, s in enumerate(word):
                    y = (inv[s] if i % 2 else M[s]).get(y)
                scalar += y == x
            board = 0
            for start in D:
                y = start
                for i, s in enumerate(word):
                    y = step[s][i % 2].get(y)
                board += y == start
            assert board <= n*scalar
            stats["projected words"] += 1
            if cross(pairing):
                observed += board
                stats["interlaced words"] += 1
    stats["interlaced returns"] += observed


def kernel_check(n, E):
    B, M = moves(n, E)
    D = list(product(range(n), repeat=2))
    for coeffs in product((-1, 1), repeat=n):
        G = [[sum(c for a, c in zip(B, coeffs) if a.get(x) == y)
              for x in E] for y in D]
        outside = [z for y, z in zip(D, G) if y not in E]
        if all(not any(z) for y, z in zip(D, G) if y in E):
            assert rank(G) == rank(outside)
            stats["zero-block restrictions"] += 1
        stats["signed restrictions"] += 1


if __name__ == "__main__":
    for n in (2, 3, 4, 5):
        full = {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)}
        if n == 3:
            cut_test(n, dict(list(full.items())[:6]))
        for density in (2, 4, 6):
            J = {v: s for v, s in full.items() if rng.randrange(6) < density}
            for h in (2, 3):
                path_check(n, J, h)
            kernel_check(n, J)
    assert stats["interlaced returns"] > 0
    print(dict(stats))
