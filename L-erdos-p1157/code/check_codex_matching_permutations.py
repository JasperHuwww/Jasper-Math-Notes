"""Exact pairing and conditioning checks. Not an asymptotic verification."""
from collections import Counter
from itertools import product


def pairs(points):
    if not points:
        yield ()
        return
    a = points[0]
    for i, b in enumerate(points[1:], 1):
        for rest in pairs(points[1:i]+points[i+1:]):
            yield ((a, b),)+rest


def pairing_check(m, counts):
    # A dummy point implements a random singleton when the size is odd.
    for q in (1, 4):
        partners = Counter()
        seen = 0
        src = range(m+m % 2)
        for pp in pairs(tuple(src)):
            pp = tuple((a, b) for a, b in pp if b < m)
            for state in product(range(4), repeat=len(pp)):
                # Two fixed states, one for each orientation, and two free states.
                free = [(b, a) if k == 3 else (a, b)
                        for (a, b), k in zip(pp, state) if k >= 2]
                seen += 1
                lead = dict(free)
                touched = set(lead) | set(lead.values())
                if 0 not in lead or any(x in touched for x in range(1, q)):
                    continue
                partners[lead[0]] += 1
        assert set(partners) == set(range(q, m))
        assert len(set(partners.values())) == 1
        assert 64*sum(partners.values()) >= seen
        counts["pairing outcomes"] += seen
        # Maximal error for every assignment of scalar signs.
        for table in product((-1, 1), repeat=m):
            a = sum(n*table[i] for i, n in partners.items())
            z = sum(partners.values())
            assert abs(a*m-z*sum(table)) <= 2*q*z
            counts["partner comparisons"] += 1
    # Conditional on the pairs of tokens and all other fixed positions.
    for mask in range(2**(m//2)):
        free = [j for j in range(m//2) if mask & (1 << j)]
        samples = Counter()
        for flips in product((False, True), repeat=len(free)):
            differences = tuple(((-1)**b)*(2*j+1) for j, b in zip(free, flips))
            samples[differences] += 1
        assert len(samples) == 2**len(free)
        for j in range(len(free)):
            assert sum(v[j] for v in samples) == 0
        counts["conditional assignments"] += len(samples)


if __name__ == "__main__":
    total = Counter()
    for m in range(5, 10):
        pairing_check(m, total)
    print(dict(total))
