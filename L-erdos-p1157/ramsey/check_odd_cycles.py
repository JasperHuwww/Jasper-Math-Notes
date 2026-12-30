"""Verify the exact two-matching charge by independent GF(2) elimination."""
from itertools import combinations, product
from math import gcd


def feasible(sigma, r, missing):
    n = len(sigma)
    one = 1 << (n*n)
    pivots = {}

    def add(eq):
        while eq and eq < 2*one:
            low = eq & -eq
            if low == one:
                return False
            if low not in pivots:
                pivots[low] = eq
                break
            eq ^= pivots[low]
        return True

    def v(i, j):
        return 1 << (i*n+j)

    for i in range(n):
        assert (i, i) not in missing and (i, sigma[i]) not in missing
        assert add(v(i, i)) and add(v(i, sigma[i]) ^ r[i]*one)
    for i, j in combinations(range(n), 2):
        if (i, j) not in missing and (j, i) not in missing:
            if not add(v(i, j) ^ v(j, i) ^ one):
                return False
        if (i, sigma[j]) not in missing and (j, sigma[i]) not in missing:
            if not add(v(i, sigma[j]) ^ v(j, sigma[i]) ^ ((1^r[i]^r[j])*one)):
                return False
    return True


def test(lengths, parities):
    sigma, r, offsets = [], [], []
    missing = set()
    for d, parity in zip(lengths, parities):
        start = len(sigma)
        offsets.append(start)
        sigma.extend(start+(i+1) % d for i in range(d))
        r.extend([parity] + [0]*(d-1))
        if parity != (d-1) % 2:
            if d == 2:
                return None
            for l in range(d):
                i = next(i for i in range(d) if (l-2*i) % d not in (0, 1))
                missing.add((start+i, start+(l-i) % d))
    for i, j in combinations(range(len(lengths)), 2):
        d, e = lengths[i], lengths[j]
        g = gcd(d, e)
        if ((e//g)*parities[i] + (d//g)*parities[j]) % 2:
            for a in range(g):
                missing.add((offsets[i], offsets[j]+a))
    assert feasible(sigma, r, missing)
    for pair in missing:
        assert not feasible(sigma, r, missing-{pair})
    return len(missing)


if __name__ == "__main__":
    n, checks = 0, 0
    for ds in ([d] for d in range(2, 20)):
        for terms in product((0, 1), repeat=len(ds)):
            count = test(ds, terms)
            if count is not None:
                n += 1
                checks += count
    for k, limit in ((2, 15), (3, 8)):
        for ds in combinations(range(2, limit+1), k):
            for terms in product((0, 1), repeat=k):
                count = test(ds, terms)
                if count is not None:
                    n += 1
                    checks += count
    print("solvable at bound", n, "inconsistent one-hole restorations", checks)
