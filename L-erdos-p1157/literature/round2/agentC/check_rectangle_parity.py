#!/usr/bin/env python3
"""Agent C (round 2): rectangle parity systems on K_{m1,m2}.

Variables x[b][s] in F_2 (R = (-1)^x).  A rectangle (b,b',s,s'), b != b',
s != s', is *violated* (for the target 'all products -1') when
x[b][s]+x[b'][s]+x[b][s']+x[b'][s'] = 0, i.e. R-product +1.

Part 1. Complete family: exact minimum violated fraction for small m1 x m2,
        compared with Lemma C1: >= 1/2 - 1/(2(max(m1,m2)-1)).
        Switching normalisation: first row and column fixed to 0.
Part 2. Cone lemma (Lemma C3) on random targets omega: inc5/5 <= minviol <= inc5 + slack.
Part 3. The 'two-bicoloured' family F* (b in B1, b' in B2, s in L1, s' in L2)
        is satisfiable with every constraint -1 (Counterexample C5).
Part 4. Cyclic K_{2,t} chains (t odd) have minimum violation exactly 1 of t
        and the full chain is the only nonzero dependence (Wang-Yu Thm 2.1/2.4 type).
"""
from fractions import Fraction as Fr
from itertools import product, permutations
import random


def rects(m1, m2):
    out = []
    for b in range(m1):
        for bp in range(b + 1, m1):
            for s in range(m2):
                for sp in range(s + 1, m2):
                    out.append((b, bp, s, sp))
    return out


def min_violation(m1, m2, omega=None):
    """omega: dict rect -> target parity (1 means product should be -1)."""
    R = rects(m1, m2)
    if omega is None:
        omega = {r: 1 for r in R}
    free = [(b, s) for b in range(1, m1) for s in range(1, m2)]
    best = None
    for bits in product([0, 1], repeat=len(free)):
        x = [[0] * m2 for _ in range(m1)]
        for (b, s), v in zip(free, bits):
            x[b][s] = v
        viol = 0
        for (b, bp, s, sp) in R:
            if (x[b][s] ^ x[bp][s] ^ x[b][sp] ^ x[bp][sp]) != omega[(b, bp, s, sp)]:
                viol += 1
        if best is None or viol < best:
            best = viol
    return Fr(best, len(R))


print('Part 1: complete family, all targets -1')
for m1, m2 in [(2, 2), (2, 3), (2, 4), (2, 5), (3, 3), (3, 4), (3, 5), (4, 4), (4, 5), (5, 5)]:
    mv = min_violation(m1, m2)
    bound = Fr(1, 2) - Fr(1, 2 * (max(m1, m2) - 1))
    print(f'  {m1}x{m2}: min violated fraction = {mv} = {float(mv):.4f}; Lemma C1 bound {bound}; ok={mv >= bound}')


def key(b, bp, s, sp):
    if b > bp:
        b, bp = bp, b
    if s > sp:
        s, sp = sp, s
    return (b, bp, s, sp)


def inc5(m1, m2, omega):
    tot = 0
    odd = 0
    for b0 in range(m1):
        for s0 in range(m2):
            for b, bp in permutations([i for i in range(m1) if i != b0], 2):
                for s, sp in permutations([j for j in range(m2) if j != s0], 2):
                    D = [key(b0, b, s0, s), key(b0, bp, s0, s), key(b0, b, s0, sp), key(b0, bp, s0, sp), key(b, bp, s, sp)]
                    tot += 1
                    odd += sum(omega[r] for r in D) % 2
    return Fr(odd, tot)


print('Part 2: cone lemma on random targets')
rng = random.Random(1157)
allok = True
for trial in range(40):
    m1, m2 = rng.choice([(3, 4), (4, 4), (4, 5), (3, 5)])
    R = rects(m1, m2)
    # random target close to a coboundary: coboundary plus sparse noise
    y = [[rng.randint(0, 1) for _ in range(m2)] for _ in range(m1)]
    p = rng.choice([0.0, 0.05, 0.1, 0.2, 0.5])
    omega = {}
    for (b, bp, s, sp) in R:
        v = y[b][s] ^ y[bp][s] ^ y[b][sp] ^ y[bp][sp]
        if rng.random() < p:
            v ^= 1
        omega[(b, bp, s, sp)] = v
    mv = min_violation(m1, m2, omega)
    ic = inc5(m1, m2, omega)
    slack = Fr(1, m1) + Fr(1, m2)  # rectangles touching the base row/column
    good = (ic / 5 <= mv <= ic + slack)
    allok &= good
print('  40 random targets: inc5/5 <= minviol <= inc5 + 1/m1 + 1/m2 :', allok)


print('Part 3: F* = {b in B1, b2 in B2, s in L1, s2 in L2}')
for h1, h2 in [(2, 2), (3, 3), (5, 4)]:
    B1, B2 = range(h1), range(h1, 2 * h1)
    L1, L2 = range(h2), range(h2, 2 * h2)
    rng2 = random.Random(h1 * 10 + h2)
    psi = [rng2.randint(0, 1) for _ in range(2 * h2)]
    x = [[psi[s] ^ (1 if (b >= h1 and s >= h2) else 0) for s in range(2 * h2)] for b in range(2 * h1)]
    allneg = all((x[b][s] ^ x[bp][s] ^ x[b][sp] ^ x[bp][sp]) == 1 for b in B1 for bp in B2 for s in L1 for sp in L2)
    # density of F* among all rectangles of K_{2h1,2h2} with b<b', s<s'
    frac = Fr(h1 * h1 * h2 * h2, len(rects(2 * h1, 2 * h2)))
    # violated fraction of the SAME R on the complete family
    R = rects(2 * h1, 2 * h2)
    v = Fr(sum(1 for (b, bp, s, sp) in R if (x[b][s] ^ x[bp][s] ^ x[b][sp] ^ x[bp][sp]) == 0), len(R))
    print(f'  h=({h1},{h2}): all F* products -1: {allneg}; F* density {frac}; same R violates {v} of complete family')


print('Part 4: cyclic K_{2,t} chains')
for t in [3, 5, 7, 9]:
    chain = [(0, 1, i, (i + 1) % t) for i in range(t)]
    # exhaustive over x[0][*], x[1][*] with x[0][*]=0 normalisation
    best = t
    for bits in product([0, 1], repeat=t):
        viol = sum(1 for (b, bp, s, sp) in chain if (bits[s] ^ bits[sp]) == 0)
        best = min(best, viol)
    # dependencies: subsets of the chain whose edge multiset is even
    deps = 0
    for mask in range(1, 2 ** t):
        cnt = {}
        for i in range(t):
            if mask >> i & 1:
                for e in [(0, i), (1, i), (0, (i + 1) % t), (1, (i + 1) % t)]:
                    cnt[e] = cnt.get(e, 0) + 1
        if all(c % 2 == 0 for c in cnt.values()):
            deps += 1
    print(f'  t={t}: min violated = {best} of {t}; number of nonzero dependencies = {deps}')
