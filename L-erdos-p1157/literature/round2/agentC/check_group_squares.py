#!/usr/bin/env python3
"""Agent C (round 2): the item-609 rectangle system in group (Cayley) hosts.

In a host whose cells satisfy t = x + b (any subset of a Cayley table of an
abelian group G), a rows x symbols rectangle (x,x';t,u) with labels
b=(x,t), b'=(x,u), s=(x',t), s'=(x',u) has b - b' = t - u = s - s'.
So the 609 family is supported on additive quadruples b - b' = s - s'
(b != b' in B, s != s' in L): a set of relative measure 1/|G| in B^2 x L^2.
NOTE: Cayley hosts have N = Theta(n^3) and are NOT half-regime hosts; this is
a structural model of the support of the rectangle measure only.

We decide over F_2 whether 'every such rectangle has R-product -1' is
satisfiable (Gaussian elimination with Python-int bitsets) for:
  G = F_2^k with B = {v_0 = 0}, L = {v_0 = 1}   (k = 2..5)
  G = Z_n with B = [0, n/2), L = [n/2, n)        (n = 4..24 even)
  G = F_2^k with B, L a random balanced split.
"""
import random


def solve(nvars, eqs):
    """eqs: list of (mask, rhs). Return True iff consistent."""
    pivots = {}  # pivot bit -> (mask, rhs)
    for mask, rhs in eqs:
        while mask:
            p = mask.bit_length() - 1
            if p in pivots:
                pm, pr = pivots[p]
                mask ^= pm
                rhs ^= pr
            else:
                pivots[p] = (mask, rhs)
                break
        else:
            if rhs:
                return False, len(pivots)
    return True, len(pivots)


def system(G, add, sub, B, L):
    idx = {}
    for b in B:
        for s in L:
            idx[(b, s)] = len(idx)
    eqs = []
    Lset = set(L)
    for b in B:
        for bp in B:
            if bp == b:
                continue
            for s in L:
                sp = sub(add(s, bp), b)  # s' = s - b + b'  => b - b' = s - s'
                if sp in Lset and sp != s:
                    m = (1 << idx[(b, s)]) ^ (1 << idx[(bp, s)]) ^ (1 << idx[(b, sp)]) ^ (1 << idx[(bp, sp)])
                    eqs.append((m, 1))
    return len(idx), eqs


print('F_2^k, B = {v_0=0}, L = {v_0=1}:')
for k in range(2, 6):
    G = list(range(2 ** k))
    B = [v for v in G if v & 1 == 0]
    L = [v for v in G if v & 1 == 1]
    nv, eqs = system(G, lambda a, b: a ^ b, lambda a, b: a ^ b, B, L)
    ok, rk = solve(nv, eqs)
    print(f'  k={k}: vars={nv}, equations={len(eqs)}, rank={rk}, satisfiable={ok}')

print('Z_n, B = [0,n/2), L = [n/2,n):')
for n in range(4, 25, 2):
    G = list(range(n))
    B = list(range(n // 2))
    L = list(range(n // 2, n))
    nv, eqs = system(G, lambda a, b: (a + b) % n, lambda a, b: (a - b) % n, B, L)
    ok, rk = solve(nv, eqs)
    print(f'  n={n}: vars={nv}, equations={len(eqs)}, satisfiable={ok}')

print('F_2^k, random balanced split:')
rng = random.Random(1157)
for k in range(2, 6):
    G = list(range(2 ** k))
    res = []
    for trial in range(5):
        perm = G[:]
        rng.shuffle(perm)
        B, L = perm[:len(G) // 2], perm[len(G) // 2:]
        nv, eqs = system(G, lambda a, b: a ^ b, lambda a, b: a ^ b, B, L)
        ok, rk = solve(nv, eqs)
        res.append(ok)
    print(f'  k={k}: satisfiable in trials: {res}')
