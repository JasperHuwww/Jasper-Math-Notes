"""Projection tests for the three-copy gluing and its simultaneous variant."""
from collections import defaultdict
from itertools import combinations
from fractions import Fraction as Q
from random import Random

from check_codex_extreme_rectangles import build


def audit(triples):
    # Edges carry their constituent ID in addition to three point names.
    counts = [0, 0, 0]
    for pivot in range(3):
        stars = defaultdict(list)
        pairs = {}
        for edge, constituent in triples:
            i, x, z = (edge[(pivot+j) % 3] for j in range(3))
            assert (x, z) not in pairs
            pairs[x, z] = constituent
            stars[i].append((x, z, constituent))
        for star in stars.values():
            for (x, z, a), (u, v, b) in combinations(star, 2):
                counts[0] += 1
                if (x, v) in pairs and (u, z) in pairs:
                    counts[1] += 1
                    counts[2] += int(len({a, b, pairs[x, v], pairs[u, z]}) > 1)
    return counts


def ring(length, old, new):
    edges = []
    for r in range(length):
        for x, z, i in old:
            edges.append((((r, x), (r, z), (-1, i)), (0, r)))
        for x, z, j in new:
            edges.append((((r, x), ((r+1) % length, z), (r, j)), (1, r)))
    return edges


def simultaneous(k, mod, shifts):
    assert len(shifts) == k and 0 not in shifts
    # A two-element Latin table at every projected constituent tests both
    # genuine internal hits and the exclusion of mixed hits.
    out = []
    for r in range(mod):
        for a in range(2):
            for b in range(2):
                out.append((((r, a), (r, b), (r, a ^ b)), (-1, r)))
                for i in range(3):
                    for s in shifts:
                        points = [None]*3
                        points[i] = (-s, a ^ b)
                        points[(i+1) % 3] = (r, a)
                        points[(i+2) % 3] = ((r+s) % mod, b)
                        out.append((tuple(points), (i, s, r)))
    return out


def strips(mod, old):
    out = []
    for r in range(mod):
        for x, z, j in old:
            out.append((((r, x), (r, z), (r, j)), (-1, r)))
            for i in range(3):
                pts = [None]*3
                pts[i] = (-1, j)
                pts[(i+1) % 3] = (r, x)
                pts[(i+2) % 3] = ((r+1) % mod, z)
                out.append((tuple(pts), (i, r)))
    return out


def main():
    one = [(0, 0, 0)]
    bad = audit(ring(2, one, one))
    assert bad[2] == 1
    assert audit(ring(3, one, one))[2] == 0
    assert audit(simultaneous(2, 13, [1, 2]))[2] > 0
    tries = hits = 0
    assert audit(simultaneous(2, 37, [1, 3]))[2] > 0
    for mod in range(3, 37):
        a, b, c = audit(simultaneous(1, mod, [1]))
        assert not c
        assert b == 4*mod*6
        tries += a
        hits += b

    rng = Random(708)
    for m in (3, 4):
        t, colour = build(m, rng)
        n = len(t)
        old = [(x, z, j) for x, row in enumerate(t) for j, z in enumerate(row)
               if colour[x] & (1 << j)]
        for length in (3, 4):
            a, b, c = audit(ring(length, old, old))
            assert b == c == 0
            tries += a
            a, b, c = audit(strips(length, old))
            assert b == c == 0
            tries += a
    for m in range(3, 100):
        a = sum(Q(x, m)**2 for x in range(m+1))/(m+1)
        b = sum(Q(x, m)**3 for x in range(m+1))/(m+1)
        assert Q(9, 2)-12*a-2*b+Q(4, m) == Q(3, 2*m)
    print(tries, "positive-template angles,", hits, "internal hits, no mixed hits")
    print("Two-copy and both multi-shift controls produced mixed hits")


if __name__ == "__main__":
    main()
