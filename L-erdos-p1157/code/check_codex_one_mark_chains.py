"""Exact finite checks for one-mark-chains.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random

from check_codex_diffuse_columns import partial
from check_codex_extreme_rectangles import build


def pop(x):
    return bin(x).count("1")


def members(mask):
    while mask:
        j = mask & -mask
        yield j
        mask ^= j


def reference(m, deg):
    total = sum(deg)
    law = {0: 1-Q(2*total, m+1)}
    for mask in range(1, 1 << m):
        k = pop(mask)
        dsum = sum(deg[i] for i in range(m) if mask >> i & 1)
        law[mask] = 2*(Q((m+1)*dsum, k)-total)/((m+1)*comb(m, k))
    assert sum(law.values()) == 1
    for s, mass in law.items():
        lhs = pop(s)*mass + law[(1 << m)-1-s]
        lhs -= sum(law[s | j] for j in members((1 << m)-1-s))
        assert lhs == (s == (1 << m)-1)
        if s and pop(s) == 1:
            assert sum(v for t, v in law.items() if t & s) == deg[s.bit_length()-1]
    return law


def local_order(B, D, m):
    # Repair by a tournament chosen directly on actual active labels.
    bits = list(members(B))
    full = (1 << m)-1
    h = lambda s: s*s+(2*m-7)*s
    k = len(bits)
    assert sum(h(m-j) for j in range(k))-k*h(k) == (
        3*(m-1)*(m-2)*k-4*(m-2)*k*(k-1)-2*k*(k-1)*(k-2)//3)
    loss = sum(h(m-j) for j in range(k))-sum(h(pop(d)) for d in D.values())
    success = 0
    repaired = {i: D[i] | (full ^ B) for i in bits}
    for i, j in combinations(bits, 2):
        a, b = bool(D[i] & j), bool(D[j] & i)
        success += a and b
        if a == b:
            repaired[i] ^= j

    def order(lst):
        if not lst:
            return []
        r = lst[0]
        lo = [j for j in lst[1:] if repaired[j] & r]
        hi = [j for j in lst[1:] if repaired[r] & j]
        return order(lo)+[r]+order(hi)

    suffix = full
    cost = 0
    diffs = Counter()
    for i in order(bits):
        assert D[i] & i
        cost += pop(D[i] ^ suffix)
        diffs[suffix] += 1
        diffs[suffix ^ i] -= 1
        suffix ^= i
    diffs[full] -= 1
    diffs[full ^ B] += 1
    assert not any(diffs.values())
    assert cost <= loss+(4*m-7)*success
    return cost, success


def check(n, m, edges, exact=False):
    x, z = [dict() for _ in range(n)], [dict() for _ in range(n)]
    for r, i, s in edges:
        j = 1 << i
        assert j not in x[r] and j not in z[s]
        x[r][j] = s
        z[s][j] = r
    deg = [Q(sum(bool(sum(t) & (1 << i)) for t in x), n) for i in range(m)]
    goal = reference(m, deg)
    ed = bad = mass = 0
    for side, other in ((x, z), (z, x)):
        law = Counter(map(sum, side))
        if exact:
            assert all(law[t] == v*n for t, v in goal.items())
            assert all(len(set(k.values())) == len(k) for k in side)
        for t in side:
            k = len(t)
            mass += (3*(m-1)*(m-2)*k-4*(m-2)*k*(k-1)-2*k*(k-1)*(k-2)//3)
            cost, hit = local_order(sum(t), {i: sum(other[u]) for i, u in t.items()}, m)
            ed += cost
            bad += hit
    assert 3*ed <= 3*mass+16*(m-2)*bad
    if exact:
        assert ed == bad == mass == 0
        # The third pivot only needs testing on an existing row-symbol cross.
        for r, row in enumerate(x):
            rev = {u: j for j, u in row.items()}
            for i, s in row.items():
                for v in rev:
                    if v != s and i in z[v]:
                        assert s not in x[z[v][i]].values()
    for side in x, z:
        law = Counter(map(sum, side))
        assert sum(abs(law[t]-n*v) for t, v in goal.items()) <= 4*ed


def distinguished(m, rng):
    rect, f = build(m-1, rng)
    n = len(f)
    h = [0]*n
    edges = []
    for r, mask in enumerate(f):
        for i in range(m-1):
            if mask & (1 << i):
                s = rect[r][i]
                edges.append((r, i, s))
                h[s] |= 1 << i
    places = defaultdict(list)
    for s, val in enumerate(h):
        places[val].append(s)
    for r, mask in enumerate(f):
        s = places[((1 << (m-1))-1) ^ mask].pop()
        edges.append((r, m-1, s))
    check(n, m, edges, True)
    return len(edges)


def main():
    rng = Random(696)
    local = boards = general = 0
    for m in range(3, 5):
        for B in range(1 << m):
            codes = [[d for d in range(1 << m) if d & i] for i in members(B)]
            for slots in product(*codes):
                local_order(B, dict(zip(members(B), slots)), m)
                local += 1
    for edges in partial(3):
        check(3, 3, edges)
        boards += 1
    for m in range(3, 9):
        for _ in range(50):
            n = rng.randrange(1, 12)
            edges = [(x, i, z) for i in range(m)
                     for x, z in enumerate(rng.sample(range(n), n)) if rng.randrange(3)]
            check(n, m, edges)
            general += 1
    entries = sum(distinguished(m, rng) for m in range(3, 9))
    assert 16*Q(17, 16)**32 <= 2**8
    print(local, "local states,", boards, "order-three partial Latin squares,",
          general, "arbitrary systems,", entries, "constructed entries")


if __name__ == "__main__":
    main()
