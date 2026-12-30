"""Exact checks for conditioning on a uniformly announced subset."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, log
from random import Random

rng = Random(1157349)
stats = Counter()


def info(channel):
    rows = Counter()
    cols = Counter()
    for (s, w), m in channel.items():
        rows[s] += m
        cols[w] += m
    den = sum(rows.values())
    return sum(m * log(m*den/(rows[s]*cols[w])) for (s, w), m in channel.items() if m) / den


def check(n, ell):
    # Fixed public b. A binary incidence has at most one representation
    # per input and output. Use row weights also to test the chain rule.
    ids = list(range(n))
    roots = list(range(n+3))
    ch = {(s, w): rng.randrange(3) for s in ids for w in roots}
    total = sum(ch.values())
    replicas = comb(n-1, ell-1)
    den = total * replicas
    joint = Counter()
    seen = Counter()
    both = Counter()
    conditional = 0.
    # After announcing J, generate two message values from each input.
    # Discard the larger conditional atoms at individual inputs.
    weighted = Counter()
    cap = rng.choice([Q(1, 2), Q(2, 3), Q(4, 5)])
    floor = Q(1, 5)
    eta = Q(1, 3)
    for J in combinations(ids, ell):
        sub = {(s, w): ch[s, w] for s in J for w in roots}
        if sum(sub.values()):
            conditional += sum(sub.values())/den * info(sub)
        for (s, w), m in sub.items():
            joint[J, w] += m
            seen[s] += m
            for j in J:
                both[s, j] += m
        mix = {s: rng.randrange(1, 8) for s in J}
        for u in (0, 1):
            raw = {(s, w): Q(m*(mix[s] if u else 8-mix[s]), 8)
                   for (s, w), m in sub.items()}
            out = {w: sum(raw[s, w] for s in J) for w in roots}
            kept = Counter()
            for s in J:
                h = sum(raw[s, w] for w in roots)
                keep = [w for w in roots if 0 < raw[s, w] <= cap*out[w]]
                g = sum(raw[s, w] for w in keep)
                if h and g >= floor*h:
                    for w in keep:
                        kept[s, w] = raw[s, w]*h/g
                    assert sum(kept[s, w] for w in roots) == h
                    stats["preserved light masses"] += 1
            for w in roots:
                post = sum(kept[s, w] for s in J)
                if not post or post < eta*out[w]:
                    continue
                actual = max(kept[s, w] for s in J)/post
                assert actual <= cap/(eta*floor)
                # Independent resampling within the conditional fibre.
                for s in J:
                    if kept[s, w]:
                        for j in J:
                            weighted[s, j] += kept[s, w]*kept[j, w]/post
                stats["output fibres"] += 1
        stats["public sets"] += 1
    assert abs(info(ch) - info(joint) - conditional) < 1e-10
    assert sum(seen.values()) == den and sum(weighted.values()) <= den
    stats["information identities"] += 1
    for s in ids:
        assert seen[s] == replicas * sum(ch[s, w] for w in roots)
        for j in ids:
            p = Q(ell-1, n-1) if s != j else Q(1)
            assert both[s, j] == seen[s]*p
            assert weighted[s, j] <= both[s, j]
            stats["pair comparisons"] += 1

    # Check the sharper small-atom bound through a fresh partial injection
    # with a separate weighted law, uniform independent replicas on J.
    pair = {(s, j): Q(both[s, j], ell) for s in ids for j in ids}
    bound = max(seen.values()) * Q(ell-1, ell*(n-1))
    diag = Q(den, ell)
    board = {(s, y): (s+y) % n for s in ids for y in ids if rng.randrange(5)}
    # Bad draws of two pushed vertices at a second fresh matching.
    errors = Counter()
    for y in ids:
        for i in ids:
            for j in ids:
                if i == j or (i, y) not in board or (j, y) not in board:
                    continue
                if ((i, (board[j, y]-i) % n) in board and
                        (j, (board[i, y]-j) % n) in board):
                    errors[i, j] += 1
    for y in ids:
        moved = Counter()
        for (s, j), val in pair.items():
            if (s, y) in board and (j, y) in board:
                moved[board[s, y], board[j, y]] += val
        assert sum(moved[i, i] for i in ids) <= diag
        assert all(moved[i, j] <= bound for i in ids for j in ids if i != j)
        assert sum(moved[k]*v for k, v in errors.items()) <= bound*sum(errors.values())
        stats["fresh injections"] += 1


for n in range(3, 10):
    for ell in sorted({1, 2, n//2, n-1, n}):
        for _ in range(2):
            check(n, ell)
print(dict(stats))
