"""Exact near-sum diagnostics for a transversal of prime-square fractions.

All frequencies are rational and all comparisons include equality at the
cutoff. The signed triangular sum vanishes on the cutoff itself. The diagonal
counts equal unordered index pairs. A second counter detects any reused index.
"""
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt, lcm, prod
from random import Random


def direct(freq, signs, n):
    energy = triangle = diagonal = repeats = abs_triangle = 0
    for i, j, k, l in product(range(len(freq)), repeat=4):
        t = (freq[i]+freq[j]-freq[k]-freq[l]) % 1
        tw = 2*n*min(t, 1-t)
        if tw > 1:
            continue
        energy += 1
        abs_triangle += 1-tw
        triangle += signs[i]*signs[j]*signs[k]*signs[l]*(1-tw)
        diagonal += sorted((i, j)) == sorted((k, l))
        repeats += len({i, j, k, l}) < 4
    return (energy, triangle, diagonal, abs_triangle, repeats)


def sweep(freq, signs, n):
    """O(r^2 log r) integer operations, including the repeated-index count."""
    assert n >= 2 and len(freq) == len(signs) and all(abs(s) == 1 for s in signs)
    den = lcm(2*n, *(f.denominator for f in freq))
    z = [int(f*den) % den for f in freq]
    w = den//(2*n)
    r = len(z)
    pairs = sorted(((z[i]+z[j]) % den, signs[i]*signs[j], i == j)
                   for i in range(r) for j in range(r))
    extended = [(t+d, s, eq) for d in (-den, 0, den) for t, s, eq in pairs]
    times = [t for t, s, eq in extended]
    pref = [[0] for _ in range(5)]
    for t, s, eq in extended:
        for a, b in zip(pref, (t, s, t*s, eq, 1-eq)):
            a.append(a[-1]+b)
    energy = tri = unsigned = unequal = 0
    for x, sign, eq in pairs:
        left = bisect_left(times, x-w)
        mid = bisect_right(times, x)
        right = bisect_right(times, x+w)
        def sub(i, a, b):
            return pref[i][b] - pref[i][a]
        energy += right-left
        tri += sign*((w-x)*sub(1, left, mid) + sub(2, left, mid)
                     + (w+x)*sub(1, mid, right) - sub(2, mid, right))
        unsigned += ((w-x)*(mid-left)+sub(0, left, mid)
                     + (w+x)*(right-mid)-sub(0, mid, right))
        if not eq:
            unequal += sub(4, left, right)
    # Among pairs of ordered unequal indices remove those sharing an endpoint.
    # Choose the shared endpoint and its two positions. A diagonal then
    # contributes twice, so add back the diagonal with both indices distinct.
    neighbours = [sum(i != j and min((t-u) % den, (u-t) % den) <= w
                      for j, u in enumerate(z)) for i, t in enumerate(z)]
    all_near = sum(neighbours)+r
    one_match = sum(all_near - 2*count - 1 for count in neighbours)
    diagonal = 2*r*r-r
    distinct = unequal-4*one_match+2*r*(r-1)
    assert 0 <= distinct <= energy-diagonal
    assert 0 <= tri <= unsigned <= w*energy
    return (energy, Q(tri, w), diagonal, Q(unsigned, w), energy-distinct)


def bins(ps, n):
    return Counter(a*n//(p*p) for p in ps for a in range(1, p*p))


def sample(ps, n, seed):
    counts = bins(ps, n)
    r = Random(seed)
    chosen = []
    for p in ps:
        t, _, a = max((counts[a*n//(p*p)], r.random(), a)
                      for a in range(1, p*p) if a % p)
        chosen.append((Q(a, p*p), t))
    return [f for f, t in chosen], Counter(t for f, t in chosen)


if __name__ == "__main__":
    rng = Random(1109)
    tests = 0
    # Deliberately include duplicate points, antipodes, the wrap at zero,
    # and many exact-cutoff cases.
    for n in (2, 3, 5, 9, 20):
        for r in range(1, 8):
            for _ in range(3):
                freq = [Q(rng.randrange(-2*n, 2*n), 2*n) for _ in range(r)]
                signs = [rng.choice((-1, 1)) for _ in freq]
                assert sweep(freq, signs, n) == direct(freq, signs, n)
                tests += 1
    print("lattice cases", tests)
    for x in (29, 47, 101, 251):
        ps = [p for p in range(x//2+1, x+1)
              if all(p % q for q in range(2, isqrt(p)+1))]
        for n in (isqrt(isqrt(x**15)), 2*x*x):
            freq, hist = sample(ps, n, 1109)
            signs = [rng.choice((-1, 1)) for _ in freq]
            result = sweep(freq, signs, n)
            if len(ps) <= 8:
                assert result == direct(freq, signs, n)
            e, t, d, u, a = result
            print("X", x, "bins", n, "selected occupancy", dict(hist),
                  "energy", e, "diagonal", d, "any reuse", a,
                  "signed", round(float(t), 4), "unsigned", round(float(u), 4))

