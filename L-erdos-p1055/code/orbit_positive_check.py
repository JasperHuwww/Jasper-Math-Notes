"""Finite exclusions for sums of 6 through 9 powers of two. Python 3.8+.

Each row represents a multiset of exponents modulo m up to translation.
The product of the full-order primes is only an index for finding matches.
No bound on the number of intermediate matches or survivors is imposed.
"""
from itertools import combinations_with_replacement, product
from math import isqrt, prod

BOUND = 47521
STEPS = (12, 5, 3, 7, 11, 13, 2, 2, 3, 3, 5)
LIMITS = {6: 2640, 7: 4620, 8: 7280, 9: 9900}


def probes(bound, final_modulus, limit):
    for p in range(3, bound + 1, 2):
        if any(p % d == 0 for d in range(3, isqrt(p) + 1, 2)):
            continue
        if pow(2, final_modulus, p) != 1:
            continue
        powers = [1]
        a = 2
        while a != 1:
            powers.append(a)
            a = (2 * a) % p
        r = len(powers)
        if r <= limit:
            yield p, r, powers, {(-a) % p for a in powers}


def canonical(row, m):
    return min(tuple(sorted((a - z) % m for a in row)) for z in row)


def lifts(row, m, t, divisor):
    """Pin one zero, then try all lifts that sum to zero modulo divisor."""
    if divisor == 1:
        for y in product(*(range(a, m * t, m) for a in row[1:])):
            yield (0,) + y
        return
    choices = {a: [(u, pow(2, u, divisor)) for u in range(a, m * t, m)]
               for a in set(row)}
    mid = (len(row) + 1) // 2
    table = {}
    for y in product(*(choices[a] for a in row[1:mid])):
        key = (-1 - sum(w for _, w in y)) % divisor
        table.setdefault(key, []).append(tuple(u for u, _ in y))
    for z in product(*(choices[a] for a in row[mid:])):
        key = sum(w for _, w in z) % divisor
        for y in table.get(key, ()):
            yield (0,) + y + tuple(u for u, _ in z)


def layers(k, limit, tests, steps=STEPS):
    m = 1
    state = set()
    for t in steps:
        new = [f for f in tests if f[1] <= limit and m * t % f[1] == 0
               and m % f[1] != 0]
        if m == 1:
            rows = ((0,) + y for y in combinations_with_replacement(range(t), k - 1))
            checks = new
        else:
            divisor = prod(p for p, r, _, _ in new if r == p - 1)
            rows = (y for row in state for y in lifts(row, m, t, divisor))
            checks = [f for f in new if f[1] != f[0] - 1]
        state = {canonical(y, m * t) for y in rows
                 if all(sum(h[u % r] for u in y) % p not in bad
                        for p, r, h, bad in checks)}
        m *= t
        yield m, state
        if not state:
            return
    raise RuntimeError("survivors remain")


if __name__ == "__main__":
    tests = list(probes(BOUND, prod(STEPS), max(LIMITS.values())))
    print("terms modulus rotated")
    for k, limit in LIMITS.items():
        for m, state in layers(k, limit, tests):
            print(k, m, len(state), flush=True)
