"""Recheck the finite obstructions by direct propagation of nonzero residues."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys

from period_check import local_test


def remaining(word, p, times=1):
    states = set(range(1, p))
    for _ in range(times):
        for a in reversed(word):
            states = {(a * x - 1) % p for x in states} - {0}
            if not states:
                return set()
    return states


def check_ends():
    # For p=7,41 the doubling map permutes residues with period 3,20.
    # At least one full period is required to test the whole run.
    for left, right in product([(2, 2), (8, 2), (6, 8)],
                               [(2, 2), (2, 4), (2, 8), (4, 6)]):
        for p, period in [(7, 3), (41, 20)]:
            assert pow(2, period, p) == 1
            for n in range(period, 2 * period):
                assert remaining(left + (2,) * n + right, p)
    print("All 12 pairs of ends pass at 7 and 41 in every phase")


def check_shards(cache):
    counts = Counter()
    for t in range(2, 13):
        for lo in range(1, 4**t+1, 262144):
            hi = min(lo+262143, 4**t)
            path = cache / f"cycles-v1-{t}-{lo}-{hi}.json"
            length, start, end, rows = json.loads(path.read_text())
            assert (length, start, end) == (t, lo, hi)
            for d, e, c, w, p in rows:
                assert p and p == local_test(w)
                assert not remaining(w, p, p)
                counts[p] += 1
    print("Direct recheck of all candidate obstructions", sorted(counts.items()))


if __name__ == "__main__":
    check_ends()
    assert local_test([2, 122]) is None
    assert local_test([14, 134]) is None
    if len(sys.argv) > 1:
        check_shards(Path(sys.argv[1]))
