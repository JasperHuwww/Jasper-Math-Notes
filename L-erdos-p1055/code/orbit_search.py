"""Reproduce the finite K=1, m=40 witness. Run with --search to repeat discovery.

The bounded search uses a probable-prime filter only. The reported chain is
verified separately by Lucas certificates in OrbitWitness.lean, with no reliance
on this filter. No packages, network access, random state or file writes.
"""
import argparse
from math import gcd, prod


M = 2**40
STEPS = 10
BASE = M + 22431
UP = (44, 2, 20, 2, 6, 52, 2, 8, 2, 8)
SMALL = prod(range(2, 80))


def candidate(n):
    """Filter candidates above M. Passing this test does not certify primality."""
    if gcd(n, SMALL) != 1:
        return False
    d, r = n - 1, 0
    while d % 2 == 0:
        d, r = d // 2, r + 1
    for base in (2, 3, 5, 7, 11, 13, 17, 19):
        x = pow(base, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def extend(p, remaining, budget):
    if not remaining:
        return ()
    # Reserve a multiplier of at least two for every later step.
    # The cap 64 is a search heuristic. This search is not exhaustive.
    cap = min(64, budget >> (remaining - 1))
    for a in range(2, cap + 1, 2):
        q = a * p - 1
        if q < M**2 and candidate(q):
            tail = extend(q, remaining - 1, budget // a)
            if tail is not None:
                return (a,) + tail
    return None


def search():
    for offset in range(1, 40001, 2):
        b = M + offset
        if candidate(b):
            word = extend(b, STEPS, (M - 1) >> STEPS)
            if word is not None:
                return b, word
    raise RuntimeError("No candidate in the bounded search")


def reconstruct(b, word):
    terms = [b]
    for a in word:
        terms.append(a * terms[-1] - 1)
    terms.reverse()
    D = prod(word)
    A = D * b - terms[0]
    assert len(word) == STEPS and 40 <= 4 * STEPS
    assert all(a >= 2 and a % 2 == 0 for a in word)
    assert 2**STEPS * D < M and 0 <= A < D
    assert all(M < p < M**2 for p in terms)
    assert D * b < M**2 + M and D * b - A < M**2
    x, orbit, heights = A, [], []
    for p in terms:
        h = gcd(D, x)
        assert h * p + x == D * b
        orbit.append(x)
        heights.append(h)
        if x:
            x -= h
    assert orbit[-1] == 0 and len(set(orbit)) == STEPS + 1
    assert sum(heights) == D + A
    for i, y in enumerate(orbit):
        for j in range(i + 1, len(orbit)):
            gap = y - orbit[j]
            assert 0 < gap < heights[j] and heights[j] % (2 * heights[i]) == 0
            assert gcd(heights[j], gap) == heights[i]
    print(f"K=1 m=40 s={STEPS} D={D} A={A} b={b}")
    print("u =", terms)
    print("x =", orbit)
    print("h =", heights)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", action="store_true", help="repeat the bounded search")
    if parser.parse_args().search:
        if search() != (BASE, UP):
            raise RuntimeError("Search differed from the certified witness")
    reconstruct(BASE, UP)
