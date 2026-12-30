"""Exact finite tests for permutation-masks.md and the shortest word obstruction."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product

from check_dihedral_words import dihedral, reduced
from check_triple_joins import cyclic
from check_prism_chart import direct


def projected(mask, x, perms):
    return tuple(tuple(s[a] if b else a for a, b in zip(x, mask)) for s in perms)


def hits(words, test):
    return all(w in test for w in words)


def split_check(m, n):
    # Assigning each column to first, second or common has weights 3, 2, 1
    # for first activity 1/2, second 2/3 and combined 5/6.
    perms = list(permutations(range(m)))
    domain = list(product(range(m), repeat=n))
    nr = 0
    for bitset in range(1, 1 << len(domain)):
        test = {v for i, v in enumerate(domain) if bitset >> i & 1}
        first = total = combined = 0
        for split in product((False, True), repeat=n):
            l = sum(split)
            for x1 in product(range(m), repeat=l):
                partial = projected((True,)*l, x1, perms)

                def splice(w, y):
                    a, b = iter(w), iter(y)
                    return tuple(next(a) if z else next(b) for z in split)

                common = {y for y in product(range(m), repeat=n-l)
                          if all(splice(w, y) in test for w in partial)}
                first += len(common)
                for bits in product((False, True), repeat=n-l):
                    for y in product(range(m), repeat=n-l):
                        if hits(projected(bits, y, perms), common):
                            total += 3**l * 2**sum(bits)
            for x in domain:
                if hits(projected(split, x, perms), test):
                    combined += 5**l
        # The proof requires the intersection, a sufficient event only.
        assert total <= combined
        assert first == sum(hits(projected(bits, x, perms), test)
                            for bits in product((False, True), repeat=n) for x in domain)
        nr += 1
    return nr


def mixture_check():
    a = [(0, 0, 1), (1, 1, 0)]
    b = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (2, 2, 2)]
    laws = [a, b]
    weights = (Q(2, 7), Q(5, 7))
    activation = Q(11, 13)
    products = list(product(range(len(a)), range(len(b))))
    fields = [tuple(row[0] for row in table) for table in laws]
    perms = []
    for field, table in zip(fields, laws):
        perms.append([next(p for p in permutations(range(len(table)))
                           if tuple(field[j] for j in p) == col) for col in zip(*table)])
    reference = Counter()
    got = Counter()
    for i, law in enumerate(laws):
        for row in law:
            reference[row] += weights[i]*activation/len(law)
            reference[(row[0],)*3] += weights[i]*(1-activation)/len(law)
    for x in products:
        for active in (False, True):
            labels = [tuple(perms[i][s][x[i]] if active else x[i] for i in range(2))
                      for s in range(3)]
            for i, field in enumerate(fields):
                row = tuple(field[y[i]] for y in labels)
                got[row] += weights[i]*(activation if active else 1-activation)/len(products)
    assert got == reference and sum(reference.values()) == 1
    return len(got)


def cyclic_compare():
    for law, predicate, expected in [
        (["000", "111", "001", "110"], {"00", "11"}, (36, 24)),
        (["111", "222", "333", "112", "231", "323"], {"12", "23", "31"}, (27, 30))
    ]:
        avg = [x[k:]+x[:k] for x in law for k in range(3)]
        assert tuple(sum(all(a+b in predicate for a, b in zip(x, y))
                         for x, y in product(dist, repeat=2)) for dist in [3*law, avg]) == expected


def shortest(t):
    m = len(t)
    count = 0
    # Rotate to E_0. Odd and even slots are forced by noncrossing.
    for p in permutations(range(1, m)):
        pos = (0,)+p
        for neg in permutations(range(m)):
            if all(not reduced(entry for g, u in zip(pos, neg)
                               for entry in ((t[g][h], 1), (u, -1))) for h in range(m)):
                count += 1
    return count


def slice_check():
    n = 6
    m = 3
    perms = list(permutations(range(m)))
    words = set(permutations([0, 0, 1, 1, 2, 2]))
    expected = Counter(projected([b], [x], perms) for b in (True, False) for x in range(m))
    nr = 0
    for w in words:
        for J in combinations(range(n), m):
            if len({w[j] for j in J}) != m:
                continue
            assert Counter(projected([j in J], [w[j]], perms) for j in range(n)) == expected
            nr += 1
    return nr


if __name__ == "__main__":
    print("completion tests", split_check(2, 3)+split_check(3, 2))
    print("mixture atoms", mixture_check(), "balanced pairs", slice_check())
    cyclic_compare()
    counts = [shortest(t) for t in (cyclic(3), cyclic(4), direct(cyclic(2), cyclic(2)),
                                    cyclic(6), dihedral(3))]
    assert [bool(x) for x in counts] == [True, True, False, True, False]
    print("shortest counts", counts)
