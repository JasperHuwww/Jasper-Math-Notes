"""Exact small checks for the pinned laws and the weighted sail charge."""
from itertools import product, combinations
from math import prod
from random import Random


def pinned():
    # Marginal masses 7/12 and 5/12. The integer parameter k represents t=k/4.
    # Use the six weight-two columns plus the two diagonals.
    letters = [e for e in product(range(2), repeat=4) if sum(e) in (0, 2, 4)]
    def weight(e, k):
        return k if sum(e) == 2 else (28 if not e[0] else 20)-3*k
    def column_product(sample, k):
        return prod(weight(e, k) for e in sample)
    def hit(sample, mask):
        return all(mask >> (2*i+j) & 1 for i, j in zip(*sample))
    samples = list(product(letters, repeat=2))
    scenarios = 0
    for r, mask in product(range(4), range(16)):
        winning = [x for x in samples if hit(x, mask)]
        for w, v in product((2, 4, 7), (0, 3, 5)):
            # Values beyond the positivity interval exercise polynomial identities.
            moment = first = second = collapsed = 0
            for block in product(range(2), repeat=2):
                mult = 3**(2-sum(block))
                groups = {}
                for x in winning:
                    outside = tuple(e for e, b in zip(x, block) if not b)
                    inside = tuple(e for e, b in zip(x, block) if b)
                    pins = tuple(e[r] for e in inside)
                    groups.setdefault((outside, pins), []).append(inside)
                for (outside, pins), completions in groups.items():
                    # The common scale 140^2 clears all possible pin denominators.
                    denom = prod(20 if p else 28 for p in pins)
                    ext = mult * column_product(outside, w)
                    left = sum(column_product(x, 3) for x in completions)
                    right = sum(column_product(x, v) for x in completions)
                    first += ext*left
                    second += ext*right
                    moment += ext*left*right*(140**2//denom)
                for x, y in product(winning, repeat=2):
                    if any((e[r] != f[r] if b else e != f)
                           for e, f, b in zip(x, y, block)):
                        continue
                    collapsed += mult*prod(
                        weight(e, 3)*weight(f, v)*(140//(20 if e[r] else 28))
                        if b else 140*weight(e, w) for e, f, b in zip(x, y, block))
            mixed = lambda t: sum(prod(3*weight(e, w)+weight(e, t) for e in x)
                                  for x in winning)
            assert first == mixed(3) and second == mixed(v)
            assert moment == collapsed
            scenarios += 1
    print("Pinned moment identities", scenarios)


def sails(n, blocks, colours):
    pair = [[0]*n for _ in range(n)]
    kept = []
    for edge, c in zip(blocks, colours):
        if c:
            kept.append((edge, c))
            for x, y in combinations(edge, 2):
                assert pair[x][y] == 0
                pair[x][y] = pair[y][x] = c
    e = len(kept)
    r = sum(c == 1 for _, c in kept)
    m = n-1
    h = n*m//2-3*e
    d = [row.count(1)-row.count(2) for row in pair]
    D = sum(t*t for t in d)
    L = 0
    a = [0]*n
    for x in range(n):
        for (i, j, k), c in kept:
            u, v, w = pair[x][i], pair[x][j], pair[x][k]
            if u and v and w:
                num = (u == c)+(v == c)+(w == c)
                L += num == 3
                a[x] += num % 2
    A = sum(a)
    assert 2*A <= 8*L + 12*e + 4*m*h - D
    assert 144*r*(e-r) >= 36*e*e-n*D
    assert 16*r*(e-r) <= n*m*m+4*h*m*m+4*sum((m+abs(t))*z for t, z in zip(d, a))
    assert 32*m*L >= 4*e*e-n*m*m-48*m*e-20*m*m*h
    if n >= 39:
        assert 52*m*L >= 12*e*e-3*n*m*m-78*m*e-38*m*m*h


def exercise():
    rng = Random(115705)
    total = 0
    for n in (7, 15, 63, 127):
        blocks = [(i-1, j-1, (i ^ j)-1)
                  for i, j in combinations(range(1, n+1), 2) if i ^ j > j]
        assert len(blocks) == n*(n-1)//6
        if n == 7:
            cases = product(range(3), repeat=len(blocks))
        else:
            cases = [[rng.choices((0, 1, 2), (missing, red, 100-red))[0] for _ in blocks]
                     for missing, red in product((0, 1, 5, 25), (0, 25, 50, 75, 100))]
        for c in cases:
            sails(n, blocks, c)
            total += 1
    assert 58**2 - 57*59 == 1
    assert 91**2 - 90*92 == 1
    print("Sail charges", total, "including 2187 exhaustive Fano cases")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    pinned()
    exercise()
