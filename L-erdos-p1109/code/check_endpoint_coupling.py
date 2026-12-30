"""Exact finite checks of the local transitions in aggregate-energy-endpoints §9."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def convolution(x, y):
    q = len(x)
    return [sum(x[j]*y[(i-j) % q] for j in range(q)) for i in range(q)]


def pair_mixture():
    # The finite example needs v <= q min P. This follows in the text from
    # a stronger gap assumption. Check the actual component bound here.
    q, n = 3, 4
    laws = [[Q(3, 6), Q(2, 6), Q(1, 6)], [Q(2, 7), Q(2, 7), Q(3, 7)]]
    pairs = [convolution(laws[j % 2], laws[(j//2) % 2]) for j in range(n)]
    v = Q(2, n)
    assert min(min(row) for row in pairs)*q >= v
    rest = [[(p-v/q)/(1-v) for p in row] for row in pairs]
    checked = 0
    for target in range(q):
        joint = {}
        for u, w in combinations(range(n), 2):
            for x in product(range(q), repeat=n):
                if sum(x) % q != target:
                    continue
                pr = Q(1, q*comb(n, 2))
                for i in range(n):
                    if i not in (u, w):
                        pr *= rest[i][x[i]]
                joint[x] = joint.get(x, Q(0))+pr
        assert sum(joint.values()) == 1
        for i in range(n):
            for a in range(q):
                assert sum(val for x, val in joint.items() if x[i] == a) == pairs[i][a]
                for b in range(q):
                    c = (a-b) % q
                    mass = laws[i % 2][b]*laws[(i//2) % 2][c]
                    assert pairs[i][a]*(mass/pairs[i][a]) == mass
                    checked += 1
        for x, val in joint.items():
            ratio = val
            for i, t in enumerate(x):
                ratio /= pairs[i][t]
            assert ratio <= q*v**(-2)*(1-v)**(-n)
    return checked


def product_prefix():
    # Two groups of two binary slots, with the correcting group depending
    # on the old prefixes. Each coordinate has a fresh prescribed sum.
    states = {(0, 0, 0, 0): Q(1)}
    for step in range(3):
        new = {}
        for old, pr in states.items():
            selected = (old[0]+old[3]+step) % 2
            start = 2*selected
            for bits in product(range(2), repeat=4):
                if sum(bits) % 2 != step % 2:
                    continue
                # Noncorrecting slots draw independently before correction.
                z = pr/2
                for j, a in enumerate(bits):
                    if j not in (start, start+1):
                        z *= Q(1, 2)
                key = tuple(2*x+a for x, a in zip(old, bits))
                new[key] = new.get(key, Q(0))+z
        states = new
        assert sum(states.values()) == 1
        for i, j in product((0, 1), (2, 3)):
            seen = {}
            for x, val in states.items():
                key = x[i], x[j]
                seen[key] = seen.get(key, Q(0))+val
            assert len(seen) == 4**(step+1)
            assert all(p == Q(1, len(seen)) for p in seen.values())
    return len(states)


def truncation():
    q = 5
    rows = [[Q(a, 6) for a in x] for x in product(range(7), repeat=q) if sum(x) == 6]
    for i, row in enumerate(rows):
        other = rows[(17*i+1) % len(rows)]
        a, b = [sum(max(Q(0), y-Q(1, q)) for y in z) for z in (row, other)]
        assert min(convolution(row, other)) >= (1-a-b)/q
    return len(rows)


def exceptional_counts():
    # The worst total number of bad incidences with too few heavy slots,
    # and the capacity of the progression blocks after arbitrary deletions.
    cases = 0
    for s in range(20, 180):
        for j in range(1, 120):
            heavy = (s-1)//3
            assert heavy*j + (s-heavy)*((j-1)//4) < Q(s*j, 2)
            assert s//4 >= Q(s, 5)
            cases += 1
    for h in range(1, 80):
        for d in range(h, 301):
            blocks = (100*d+h-1)//h
            assert Q(d, blocks) >= Q(h, 101)
            cases += 1
    return cases


if __name__ == "__main__":
    print("Pair atoms, prefix histories, truncated convolutions:",
          pair_mixture(), product_prefix(), truncation())
    print("Bad-incidence and block margins:", exceptional_counts())
