#!/usr/bin/env python3
"""Agent C (round 2): six-cycle relaxation with perfect cross-class prediction.

Model.  Labels split into two classes B, L (each label class with prob 1/2,
independently per slot, as for uniform labels on S = B u L with |B| = |L|).
Bias array: d = 0 on same-class pairs, |d| = 1 (skew) on cross-class pairs.
Error model for an independent triple: an error bit at a cell testing a
same-class label is a fair coin (independent across tests); testing a
cross-class label it is 0.  A comparison xi(e,l) = +1 iff exactly one of the
two opposite error bits is set.  Hence cross-class comparisons are always -1
and same-class comparisons are independent fair bits.

Six-cycle: slots 0..5 cyclically, consecutive slots share a row or a symbol
(adjacent: xi = -1 by the angular flip).  The 9 nonadjacent pairs form the
triangular prism: faces {0,2,4}, {1,3,5}, rungs (i,i+3).  Hard constraint:
an odd number of the 9 prism comparisons are +1.

Relaxation law on the cycle: for each class pattern, the free bits are the
monochromatic prism edges; draw them uniformly among assignments with an odd
number of +1 (cross edges are -1).  We check, for every one of the 64 patterns:
  (a) the parity constraint holds pointwise (by construction) and >= 2 free bits;
  (b) every free bit has marginal exactly 1/2;
  (c) each alternating face has the joint law of the independent triple
      (independent fair bits on its monochromatic edges, -1 elsewhere);
  (d) every wedge (two prism edges at a common slot) has P(both +1) equal to
      the independent-triple value;
  (e) the prism inequality 9(m-1) >= 4w + 6t of prism-errors (3) pointwise.
Then compute E J = 9p - 12W + 4T for the independent triple (prism-errors (4)
needs E J >= 1) and the square-bias count (at least one +1 among nine).
Exact rational arithmetic.  Finite check of a relaxation, not of a host.
"""
from fractions import Fraction as Fr
from itertools import product, combinations

PRISM = [(0, 2), (2, 4), (0, 4), (1, 3), (3, 5), (1, 5), (0, 3), (1, 4), (2, 5)]
FACES = [((0, 2), (2, 4), (0, 4)), ((1, 3), (3, 5), (1, 5))]


def wedges():
    out = []
    for e1, e2 in combinations(PRISM, 2):
        if set(e1) & set(e2):
            out.append((e1, e2))
    return out


WEDGES = wedges()
assert len(WEDGES) == 18


def law(pattern):
    free = [e for e in PRISM if pattern[e[0]] == pattern[e[1]]]
    assigns = []
    for bits in product([0, 1], repeat=len(free)):
        if sum(bits) % 2 == 1:
            a = {e: 0 for e in PRISM}
            for e, b in zip(free, bits):
                a[e] = b
            assigns.append(a)
    w = Fr(1, len(assigns))
    return free, [(w, a) for a in assigns]


def prism_slack(a):
    pos = [e for e in PRISM if a[e]]
    m = len(pos)
    w = sum(1 for e1, e2 in WEDGES if a[e1] and a[e2])
    t = sum(1 for f in FACES if sum(a[e] for e in f) == 2)
    return 9 * (m - 1) - 4 * w - 6 * t


ok = True
minfree = 99
for pattern in product('BL', repeat=6):
    free, L = law(pattern)
    minfree = min(minfree, len(free))
    if len(free) < 2:
        ok = False
        print('pattern with <2 free bits', pattern)
    for e in free:
        if sum(w for w, a in L if a[e]) != Fr(1, 2):
            ok = False
            print('marginal fail', pattern, e)
    for f in FACES:
        mono = [e for e in f if e in free]
        for bits in product([0, 1], repeat=3):
            target = Fr(1, 2 ** len(mono)) if all(bits[i] == 0 for i, e in enumerate(f) if e not in free) else Fr(0)
            got = sum(w for w, a in L if all(a[e] == bits[i] for i, e in enumerate(f)))
            if got != target:
                ok = False
                print('face fail', pattern, f, bits, got, target)
    for e1, e2 in WEDGES:
        target = Fr(1, 4) if (e1 in free and e2 in free) else Fr(0)
        got = sum(w for w, a in L if a[e1] and a[e2])
        if got != target:
            ok = False
            print('wedge fail', pattern, e1, e2, got, target)
    for w, a in L:
        if prism_slack(a) < 0:
            ok = False
            print('prism inequality fail', pattern, a)

# E J for an independent triple with i.i.d. classes (prob 1/2 each)
EJ = Fr(0)
EQ = Fr(0)
for cls in product('BL', repeat=3):
    pairs = [(0, 1), (0, 2), (1, 2)]
    mono = {p: cls[p[0]] == cls[p[1]] for p in pairs}
    p_sum = sum(Fr(1, 2) for p in pairs if mono[p])
    wsum = Fr(0)
    for r in range(3):
        inc = [p for p in pairs if r in p]
        if all(mono[p] for p in inc):
            wsum += Fr(1, 4)
    T = Fr(1, 8) if all(mono.values()) else Fr(0)
    J = 3 * p_sum - 4 * wsum + 4 * T
    EJ += Fr(1, 8) * J
    EQ += Fr(1, 8) * sum(Fr(1, 2) for p in pairs if mono[p])  # Q = sum of q = (1-|b|)/2
print('all 64 patterns pass checks (a)-(e):', ok, '; minimum number of free bits:', minfree)
print('E J =', EJ, '(prism-errors (4) requires >= 1)')
print('E Q =', EQ, '(prism-errors needs >= 3/14)')
# square-bias count: P(xi=+1) on a uniform disjoint pair must be >= 1/9
pplus = Fr(1, 2) * Fr(1, 2)  # same class w.p. 1/2, then +1 w.p. 1/2
print('P(xi=+1) on a disjoint pair =', pplus, '(square-bias needs >= 1/9)')
print('E|d| over S^2 =', Fr(1, 2), '(prism (1): <= 6/7); E d^2 =', Fr(1, 2), '(square bias: <= 7/9)')
