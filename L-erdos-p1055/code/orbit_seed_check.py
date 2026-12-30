"""Direct finite checks for the residue criterion and the periodic phase formula.

Only the finite cases are checked. The prime certificate for the large
fixture and the exact first hit are in OrbitSeedExample.lean.
"""

from itertools import product
from math import gcd, isqrt, prod

B = 6277101771116950616574302776386774675195533691750830794171
M = 2**192
S = 24


def primes(y):
    return [p for p in range(2, y + 1)
            if all(p % i for i in range(2, isqrt(p) + 1))]


def apply(letters, seed):
    for d in letters:
        seed = d * seed - 1
        yield seed


def affine(letters):
    slope, offset = 1, 0
    for d in letters:
        slope, offset = d * slope, d * offset + 1
    return slope, offset


def direct(letters, p):
    return {b for b in range(1, p)
            if all(v % p for v in apply(letters, b))}


def via_suffix(letters, p):
    # Work in descending order, using only sums of proper prefix products.
    w = letters[::-1]
    result = set(range(p))
    for i in range(len(w) + 1):
        a = prod(w[i:])
        c = sum(prod(w[i:j]) for j in range(i, len(w)))
        result -= {b for b in range(p) if (a * b - c) % p == 0}
    return result


def phases(chunks, p):
    # A None period is a gap and its vertices are processed individually.
    bad = {0}
    d0, a0 = 1, 0
    roots = []
    for period, count in chunks:
        letters = count if period is None else period * count
        if prod(letters) % p == 0:
            return None
        if period is None:
            for d in letters:
                d0, a0 = d * d0, d * a0 + 1
                bad.add(a0 * pow(d0, -1, p) % p)
            continue
        base, offset = affine(period)
        if (base - 1) % p == 0:
            return None
        alpha = offset * pow(base - 1, -1, p) % p
        rho = (a0 + alpha) * pow(d0, -1, p) % p
        if not rho:
            return None
        roots.append(rho)
        for j in range(1, len(period) + 1):
            u, v = affine(period[:j])
            assert u * offset > (base - 1) * v
            if (u * alpha - v) % p == 0:
                return None
            delta = (v - u * alpha) * pow(u * d0, -1, p) % p
            bad.update((rho + delta * pow(base, -t, p)) % p for t in range(count))
        a, c = affine(letters)
        d0, a0 = a * d0, a * a0 + c
    return set(range(p)) - bad, len(roots) != len(set(roots))


def check_finite():
    comparisons = 0
    for s in range(5):
        for letters in product((2, 4, 6, 10, 122), repeat=s):
            for p in primes(43):
                got = direct(letters, p)
                assert got == via_suffix(letters, p)
                if p > s + 1 and prod(letters) % p:
                    assert len(got) >= p - s - 1
                comparisons += p
    period_cases = coincident = irregular = 0
    patterns = ((2,), (122, 2), (6, 4), (2, 2), (4, 10, 2))
    for first, last, gap in product(patterns, patterns, ((), (6,), (2, 4, 8))):
        chunks = ((first, 4), (None, gap), (last, 5))
        word = first * 4 + gap + last * 5
        for p in primes(137):
            result = phases(chunks, p)
            if result is None:
                irregular += 1
            else:
                got, same_root = result
                assert got == direct(word, p)
                coincident += same_root
                period_cases += 1
    assert min(coincident, irregular, period_cases - coincident) > 0
    print("seed-residue comparisons", comparisons)
    print("regular phase tests", period_cases, "with repeated centers", coincident,
          "progression exceptions", irregular)


def check_example():
    letters = (122, 2) * (S // 2)
    d, a = affine(letters)
    vertices = [B, *apply(letters, B)]
    assert M < B < 2 * M and 192 == 4 * 2 * S
    assert 2**S * d < M and vertices[-1] == d * B - a < M * M
    assert d == 244**12
    assert gcd(d, a) == 1
    orbit = [a]
    while orbit[-1]:
        orbit.append(orbit[-1] - gcd(orbit[-1], d))
    assert len(orbit) == S + 1
    assert [(d * B - x) // gcd(x, d) for x in orbit] == vertices[::-1]
    hits = [(p, i) for p in primes(1129) for i, x in enumerate(orbit[:-1])
            if (d * B - x) % (p * gcd(x, d)) == 0]
    assert hits == [(1129, 3)]
    print("fixture D, A", d, a, "hit (p, descending index)", hits)
    print("hit offset", orbit[3], "gcd", gcd(orbit[3], d))


if __name__ == "__main__":
    check_finite()
    check_example()
