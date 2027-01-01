"""Finite diagnostics of the positive-proportion equality and list arguments.

The compactness, conditional variance, and transfer arguments are hand proofs.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

stats = Counter()


def sign(i, j):
    return (-1)**(((i >> 1)*(j & 1)) ^ ((i & 1)*(j >> 1)) ^ (j != 0))


# Recover the signs of the three exact bases in coordinates of the second.
V = range(4)
unit = [tuple(2*int(i == j) for j in V) for i in V]
U = [tuple(-sign(i, j) for j in V) for i in V]
W = [tuple(-sign(j, k) for j in V) for k in V]
for i, j, k in product(V, repeat=3):
    dot = sum(a*b for a, b in zip(U[i], W[k]))
    assert dot == -2*sign(k, i)
    for a, c in product((-1, 1), repeat=2):
        vec = [u+a*v+c*w for u, v, w in zip(U[i], unit[j], W[k])]
        assert (not any(vec)) == (k == i ^ j and a == sign(i, j) and c == sign(k, i))
        stats["signed sums"] += 1
    for bit in (1, -1):
        cand = [v+bit*w for v, w in zip(unit[j], W[k])]
        norm = sum(x*x for x in cand)
        assert norm in (4, 12)
        if norm == 12:
            assert sum(map(abs, cand)) == 6
        else:
            assert tuple(cand) == U[j ^ k] or tuple(-x for x in cand) == U[j ^ k]
        stats["completion candidates"] += 1

# Test the local table and its mixtures. Use b scaled by sqrt(2).
b = (2, -1, -1)
raw = [(0, x, x) for x in (1, 2)]
raw += [(x, 0, x) for x in (1, 2)] + [(x, x, 0) for x in (1, 2)]
full = [(i, j, (i+j) % 3) for i, j in product(range(3), repeat=2)]
sparse = Counter()
for bits in product(range(2), repeat=3):
    table = [tuple(3-x if bit and x else x for x, bit in zip(triple, bits))
             for triple in raw]
    assert all(sum(b[x] for x in e) == 0 for e in table)
    for a in range(3):
        assert len({(e[a], e[(a+1) % 3]) for e in table}) == 6
        assert Counter(e[a] for e in table) == {0: 2, 1: 2, 2: 2}
    for triple in table:
        sparse[triple] += Q(1, 8)
    stats["permuted sparse tables"] += 1
for num in range(25):
    a = Q(num, 48)
    mix = 3*a/(1+a)
    D = 1/(1+a)
    law = Counter({e: mix*w for e, w in sparse.items()})
    for e in full:
        law[e] += 1-mix
    assert sum(law.values()) == 9*D
    for j in range(3):
        pairs = Counter()
        for e, w in law.items():
            pairs[e[j], e[(j+1) % 3]] += w
        for x, y in product(range(3), repeat=2):
            assert pairs[x, y] == D*(1-a*b[x]*b[y]/2)
            stats["mixed pair checks"] += 1
    var = sum(w*sum(b[x] for x in e)**2 for e, w in law.items())/(18*D)
    assert var == 3*(1-2*a)

# Enumerate all quotient kernels and their answer distances.
for dim in range(2, 7):
    m = 1 << dim
    dual = range(1, m)
    mask = {a: sum(1 << x for x in range(m) if bin(x & a).count("1") % 2 == 0)
            for a in dual}
    kernels = Counter(mask[a] & mask[b] for a, b in combinations(dual, 2))
    assert set(kernels.values()) == {3}
    assert len(kernels)*6 == (m-1)*(m-2)
    for A, B in combinations(kernels, 2):
        joint = m//bin(A & B).count("1")
        assert joint in (8, 16)
        assert bin(A ^ B).count("1") == m//2-2*m//joint
        stats["kernel pairs"] += 1
    # Removed triangle mass from the joint zero atom.
    t = Q(1, 2*m)
    for K in kernels:
        hits = bin(K).count("1")
        assert (Q(hits, m)-t**3)/(1-t**3) == Q(1, 4)-3*t**3/(4*(1-t**3))
        stats["answer kernels"] += 1
print(dict(stats))
