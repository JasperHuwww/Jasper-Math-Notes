"""Local finite checks for ternary splitting, query samples and letter costs."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product, combinations, combinations_with_replacement
from math import comb
from random import Random

rng = Random(1157502)
stats = Counter()


def shattered(rows, cols, minimum):
    """Enumerate *all* subsets with the stated witness count in the family."""
    ok = 0
    for j in range(len(cols) + 1):
        for sub in combinations(cols, j):
            hist = Counter()
            for row in rows:
                word = tuple(row[c] for c in sub)
                if 3 not in word:
                    hist[word] += 1
            if len(hist) == 3**j and min(hist.values()) >= minimum:
                ok += 1
    return ok


def tree(rows, cols, minimum, check_children):
    """Return law of number of splits. Skip keeps all rows even if ignored."""
    if not cols:
        assert len(rows) >= minimum
        return {0: Fraction(1)}
    i = cols[0]
    groups = [[row for row in rows if row[i] == s] for s in range(3)]
    if min(map(len, groups)) < minimum:
        stats['skips'] += 1
        law = tree(rows, cols[1:], minimum, check_children)
    else:
        stats['splits'] += 1
        law = Counter()
        for group in groups:
            for j, p in tree(group, cols[1:], minimum, check_children).items():
                law[j + 1] += p / 3
    if check_children:
        verify(rows, cols, law, minimum)
    return law


def verify(rows, cols, law, minimum):
    total = shattered(rows, cols, minimum)
    assert sum(law.values()) == 1
    assert total >= sum(p * Fraction(3, 2)**j for j, p in law.items())
    stats['shattering bounds'] += 1


# Include partial profiles, repeated rows, ignored letters, and all sample orders.
base = list(product(range(4), repeat=2))
for board in combinations_with_replacement(base, 4):
    for order in [(0, 1), (1, 0)]:
        tree(board, order, 1, True)
for _ in range(120):
    m = rng.randrange(3, 8)
    rows = [tuple(rng.randrange(4) for _ in range(m))
            for _ in range(rng.randrange(30, 190))]
    tree(rows, tuple(rng.sample(range(m), m)), rng.randrange(2, 8), True)


def sample(rows, n, length, minimum):
    # Determine the minimum split probability over every reachable partial path.
    def find_minimum(family, pool, steps):
        good = []
        bad = []
        for i in pool:
            groups = [[row for row in family if row[i] == s] for s in range(3)]
            if min(map(len, groups)) < minimum:
                bad.append(i)
            else:
                good.append((i, groups))
        b = Fraction(len(good), len(pool))
        if steps > 1:
            for i, groups in good:
                for group in groups:
                    b = min(b, find_minimum(group, pool - {i}, steps - 1))
            for i in bad:
                b = min(b, find_minimum(family, pool - {i}, steps - 1))
        return b

    b = find_minimum(rows, set(range(n)), length)
    if 0 < b < 1:
        stats['nontrivial min probability'] += 1
    cost = 0
    count = 0
    for order in permutations(range(n), length):
        law = tree(rows, order, minimum, False)
        verify(rows, order, law, minimum)
        cost += sum(p / 2**j for j, p in law.items())
        count += 1
    assert cost <= count * (1 - b/2)**length
    stats['sample orders'] += count


for dims in [4, 5, 6]:
    # Repeated coordinates and a partially missing coordinate.
    rows = [(*r, r[0], 3 if r[0] == 1 else r[1])
            for r in product(range(3), repeat=dims)]
    sample(rows, dims + 2, 3, 2)


def shadows(n, density):
    # H on columns and symbols, with the original row as its match colour.
    V = range(n)
    H = {(y,b): (b-y) % n for y,b in product(V, repeat=2)
         if rng.random() < density}
    full = [(y,b,y1,b1) for (y,b),(y1,b1) in product(H, repeat=2)
            if H[y,b] == H[y1,b1] and (y,b1) in H and (y1,b) in H]
    R = len(full)
    for _ in range(200):
        Y = rng.sample(V, rng.randint(1,n))
        B = rng.sample(V, rng.randint(1,n))
        match = Counter(H[p] for p in product(Y,B) if p in H)
        size = sum(match.values())
        holes = len(Y)*len(B) - size
        pairs = sum(t*t for t in match.values())
        restricted = sum(y in Y and b in B and z in Y and c in B
                         for y,b,z,c in full)
        assert size*size <= n*pairs
        assert pairs <= restricted + 2*len(Y)*holes
        assert restricted <= R
        stats['hole tests'] += 1
    ledger = Counter()
    for y,j,a,b in product(V,repeat=4):
        if (y,a) not in H or (y,b) not in H:
            continue
        u,v = (H[y,a]+j) % n, (H[y,b]+j) % n
        if (j,u) in H and (j,v) in H:
            ledger[a,u,b,v] += 1
    nu5 = sum(t*t for t in ledger.values())
    for threshold in (1, 2, 3):
        for m in (1, 2, 3):
            mass = 0
            hot = {(a,u,b) for (a,u,b,v),t in ledger.items() if t > threshold}
            for sample_set in combinations(V, m):
                mass += len({(a,u) for a,u,b in hot if b in sample_set})
            assert mass * n * threshold**2 <= comb(n,m)*m*nu5
            stats['sample collision tests'] += 1


for n in (3, 5, 8, 11, 14):
    for density in (.3, .6, .9, 1):
        shadows(n, density)
assert stats['nontrivial min probability']
print(dict(stats))
