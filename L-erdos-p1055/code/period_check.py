"""Exact local tests for periodic prime-chain ratios, with atomic scan shards.

Build period_scan.cpp as a local executable. Run
  python3 period_check.py /path/to/period_scan /path/to/cache 11
The search is deterministic. A completed shard is the recovery unit.
"""
from pathlib import Path
from math import gcd, prod
import json
import subprocess
import sys


def primes_of(n):
    assert n > 0
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        yield n


def order(a, p):
    assert a % p != 0
    h = p - 1
    for q in primes_of(h):
        while h % q == 0 and pow(a, h//q, p) == 1:
            h //= q
    return h


def local_test(word):
    # Descending order: u_i+1 = a_i * u_{i+1}, with +1 on the left a sum.
    d, c, data = 1, 0, []
    for a in word:
        assert a >= 2 and a % 2 == 0
        data.append((d, c))
        c += d
        d *= a
    g = gcd(d-1, c)
    e = (d-1)//g
    numerators = [(c//g + e*y)//x for x, y in data]
    assert all(x*n == c//g + e*y for (x, y), n in zip(data, numerators))
    for n in numerators:
        if gcd(n, d) != 1:
            return next(primes_of(gcd(n, d)))
    for p in primes_of(e):
        if g % p != 0 or len({y % p for _, y in data}) == p:
            return p
    # All other primes except the divisors of the numerators admit
    # the rational fixed cycle itself. For the exceptions test cosets.
    for p in sorted({p for n in numerators for p in primes_of(n)}):
        h = order(d, p)
        forbidden = {pow(x*n, h, p) for (x, _), n in zip(data, numerators)}
        if len(forbidden) == 1+(p-1)//h:
            return p
    return None


def scan(exe, cache, max_length):
    cache.mkdir(parents=True, exist_ok=True)
    for t in range(2, max_length + 1):
        passed, total = [], 0
        for lo in range(1, 4**t+1, 262144):
            hi = min(lo+262143, 4**t)
            path = cache / f"cycles-v1-{t}-{lo}-{hi}.json"
            if not path.exists():
                raw = subprocess.check_output([exe, str(t), str(lo), str(hi)], text=True)
                entries = []
                for line in raw.splitlines():
                    d, e, c, *word = map(int, line.split())
                    assert len(word) == t and prod(word) == d and lo*2**t <= d <= hi*2**t
                    assert sum(prod(word[:i]) for i in range(t))*e == (d-1)*c
                    entries.append([d, e, c, word, local_test(word)])
                temp = path.with_suffix(".part")
                temp.write_text(json.dumps([t, lo, hi, entries]))
                temp.replace(path)
            tt, start, end, rows = json.loads(path.read_text())
            assert (tt, start, end) == (t, lo, hi)
            total += len(rows)
            passed += [r for r in rows if r[-1] is None]
        print(t, total, len(passed), passed[:5], flush=True)


if __name__ == "__main__":
    scan(str(Path(sys.argv[1]).resolve()), Path(sys.argv[2]), int(sys.argv[3]))
