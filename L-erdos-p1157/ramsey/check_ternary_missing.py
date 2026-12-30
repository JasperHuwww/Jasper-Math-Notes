"""Exact local checks for ternary-missing. No limit or MDHJ verification."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from check_ternary_surjective import V, record


def check_tables():
    profiles = Counter()
    freq = Counter()
    masks = set()
    mins = {}
    for arr in product(V, repeat=9):
        tab = record(arr)
        cols = len(set(arr))
        profile = tuple(sorted(x[0] for x in tab))
        D = sum(t[1]+t[2] for t in tab)
        partial = [t[3] == t[4] == 0 for t in tab]
        both = [m == 0 or r*s > 0 for m, n, b, r, s in tab]
        p6 = [min(6, 2*m, 3*n, 3*b) for m, n, b, r, s in tab]
        third = sum(sorted(p6)[:2]) >= 6 and all(
            min(min(tab[d][1:3]) for d in V if d != c) >= 2
            for c in V if partial[c])
        common = cols == 3 or (cols == 2 and
                               all(not t[0] or not partial[c]
                                   for c, t in enumerate(tab)))
        freq["all"] += 1
        if cols == 1:
            assert not third and not common
            continue
        if cols == 3:
            assert D >= 10
        if common:
            freq["common"] += 1
            if both[0] and both[1]:
                freq["two named"] += 1
        if all(both):
            assert D >= 10 and common
            freq["all present repeat"] += 1
        if profile == (0, 4, 5):
            assert all(both)
        if profile in [(0, 4, 5), (1, 4, 4), (3, 3, 3)]:
            assert third
        if third:
            assert common and D >= 10
            profiles[profile] += 1
        for c, (m, n, b, r, s) in enumerate(tab):
            masks.add((m, n, r > 0))
            d = n+b
            mins[m] = min(mins.get(m, 9), d)
            assert d <= 2*m and 3*m <= 4*d
            assert (r == 0) == (n == m)
            if all(tab[z][3] == 0 for z in V if z != c):
                assert n == 3
            if common and partial[c]:
                assert D-d >= 8
                assert all(tab[z][0] > 0 for z in V if z != c)
                freq["partial"] += 1
                if third:
                    assert sum(p6)-p6[c] >= 8
    assert [mins[i] for i in range(9)] == [0, 2, 3, 4, 4, 5, 5, 6, 6]
    assert freq["all"] == 3**9
    assert sum(profiles.values()) == 15666
    print("counts", dict(freq))
    print("third", sum(profiles.values()), "profiles", dict(sorted(profiles.items())))
    return sorted(masks)


def check_mixtures(masks):
    # All one-colour laws of denominator six on the distinct (m,n,repeat) data.
    den = 6
    def score(m, n):
        return min(Q(1), Q(m, 3), Q(n, 2))

    records = set()
    for mix in combinations_with_replacement(masks, den):
        a, b, c = map(sum, zip(*mix))
        records.add((Q(a, den), Q(b, den), c > 0))
    tests = 0
    cases = Counter()
    for m, n, r in records:
        p = score(m, n)
        f = max(-1, (p-Q(1, 2))/m) if m else -1
        assert -1 <= f <= Q(1, 6) and m*f >= p-Q(1, 2)
        for u, v, s in records:
            # At the distinguished hit r_i>0 and n_i >= 2.
            if n+v > 3 or (r and v > 1) or (s and n > 1):
                continue
            q = score(u, v)
            g = max(-1, (q-Q(1, 2))/u) if u else -1
            assert f+g <= 0
            cases[int(r)+int(s)] += 1
            tests += 1
    print("mixtures", len(records), "comparisons", tests, "by repeats", dict(cases))


if __name__ == "__main__":
    check_mixtures(check_tables())
