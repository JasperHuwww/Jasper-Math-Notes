#!/usr/bin/env python3
"""Agent C (round 2): heuristic UPPER bounds (local search) for the minimum
violated fraction of the item-609 system on axis-parallel squares in B x L,
for Cayley-type models (see check_group_squares.py).  Upper bounds only:
finite evidence, not a proof of any lower bound.
Usage: python3 -I -B anneal_group_squares.py
"""
import random, math


def build(G, add, sub, B, L):
    idx = {}
    for b in B:
        for s in L:
            idx[(b, s)] = len(idx)
    Lset = set(L)
    cons = set()
    for b in B:
        for bp in B:
            if bp <= b:
                continue
            for s in L:
                sp = sub(add(s, bp), b)
                if sp in Lset and sp != s:
                    c = tuple(sorted((idx[(b, s)], idx[(bp, s)], idx[(b, sp)], idx[(bp, sp)])))
                    cons.add(c)
    cons = list(cons)
    inc = [[] for _ in range(len(idx))]
    for j, c in enumerate(cons):
        for v in c:
            inc[v].append(j)
    return len(idx), cons, inc


def anneal(nv, cons, inc, steps, rng):
    x = [rng.randint(0, 1) for _ in range(nv)]
    sat = [(x[a] ^ x[b] ^ x[c] ^ x[d]) == 1 for (a, b, c, d) in cons]
    viol = sum(1 for s in sat if not s)
    best = viol
    T0 = 2.0
    for it in range(steps):
        T = T0 * (1 - it / steps) + 1e-3
        v = rng.randrange(nv)
        delta = 0
        for j in inc[v]:
            delta += 1 if sat[j] else -1
        if delta <= 0 or rng.random() < math.exp(-delta / T):
            x[v] ^= 1
            for j in inc[v]:
                sat[j] = not sat[j]
            viol += delta
            best = min(best, viol)
    return best


rng = random.Random(1157)
print('Z_n, B=[0,n/2), L=[n/2,n): best violated fraction found')
for n in [6, 8, 12, 16, 20, 24, 32, 40]:
    nv, cons, inc = build(list(range(n)), lambda a, b: (a + b) % n, lambda a, b: (a - b) % n, list(range(n // 2)), list(range(n // 2, n)))
    best = min(anneal(nv, cons, inc, 200000, rng) for _ in range(2))
    print(f'  n={n}: constraints={len(cons)}, best violated fraction <= {best/len(cons):.4f}')
print('F_2^k, B={v0=0}, L={v0=1}:')
for k in [5, 6, 7]:
    G = list(range(2 ** k))
    nv, cons, inc = build(G, lambda a, b: a ^ b, lambda a, b: a ^ b, [v for v in G if not v & 1], [v for v in G if v & 1])
    best = min(anneal(nv, cons, inc, 300000, rng) for _ in range(2))
    print(f'  k={k}: constraints={len(cons)}, best violated fraction <= {best/len(cons):.4f}')
