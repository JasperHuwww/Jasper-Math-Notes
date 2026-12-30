"""Check the anchored-star directory and the shared forms, including nonempty filler sets."""
from itertools import combinations, product
from collections import defaultdict
from math import comb
from random import Random

rng = Random(11571050)


def binary():
    return [b for b in combinations(range(8), 4) if b[0] ^ b[1] ^ b[2] ^ b[3] == 0]


def witt():
    # Build a cyclic 4-(11,5,1) by exact cover of the 4-subset orbits.
    def shift(b, i):
        return tuple(sorted((x+i) % 11 for x in b))

    def rep(b):
        return min(shift(b, i) for i in range(11))

    needed = {rep(b) for b in combinations(range(11), 4)}
    candidates = {}
    for b in combinations(range(11), 5):
        if b == rep(b):
            covers = {rep(a) for a in combinations(b, 4)}
            if len(covers) == 5:
                candidates[b] = covers

    def search(left):
        if not left:
            return []
        r = min(left)
        for b, covers in candidates.items():
            if r in covers and covers <= left:
                result = search(left-covers)
                if result is not None:
                    return [b]+result
        return None

    return [shift(b, i) for b in search(needed) for i in range(11)]


def inversive():
    # Orbit of the subline over the field of order four in the projective line of order 17.
    def mul(a, b):
        out = 0
        while b:
            if b & 1:
                out ^= a
            b >>= 1
            a <<= 1
            if a >= 16:
                a ^= 19
        return out

    inv = {0: 16, 16: 0}
    for x in range(1, 16):
        inv[x], = (y for y in range(1, 16) if mul(x, y) == 1)
    sub = tuple(x for x in range(16) if mul(mul(x, x), mul(x, x)) == x)+(16,)
    result, stack = set(), [sub]
    while stack:
        b = stack.pop()
        if b in result:
            continue
        result.add(b)
        for g in (lambda x: 16 if x == 16 else x ^ 1,
                  lambda x: 16 if x == 16 else mul(x, 2), lambda x: inv[x]):
            stack.append(tuple(sorted(map(g, b))))
    return sorted(result)


def reduce_form(v, rows, q):
    v = dict(v)
    while v:
        j = min(v)
        if j not in rows:
            break
        a = v[j]
        for k, w in rows[j].items():
            b = (v.get(k, 0)-a*w) % q
            if b:
                v[k] = b
            else:
                v.pop(k, None)
    return v


def add_form(v, rows, q):
    w = reduce_form(v, rows, q)
    pivot = min(w)
    inv = pow(w[pivot], -1, q)
    rows[pivot] = {k: a*inv % q for k, a in w.items()}


def choose(m, R, S, q):
    i = next(i for i in range(m) if i not in R)
    j = next(j for j in range(m) if j not in S)
    for v in ({i: 1}, {j: 1}, {i: 1, j: 1}):
        if reduce_form(v, R, q) and reduce_form(v, S, q):
            return v
    raise AssertionError('No common extension')


def eval_at(points, u, q):
    total = 0
    for i, v in points:
        term = v
        for j, _ in points:
            if i != j:
                term = term*(u-j)*pow(i-j, -1, q) % q
        total += term
    return total % q


def verify(blocks, t, Q):
    q = 7
    r = len(blocks[0])
    M = 1+max(max(b) for b in blocks)
    assert len(set(blocks)) == len(blocks)
    table = defaultdict(list)
    for i, B in enumerate(blocks):
        for S in combinations(B, t):
            table[S].append(i)
    assert len(table) == comb(M, t) and all(len(v) == 1 for v in table.values())
    l = r-t+1
    d = (M-t+1)//l
    m = (t-1)*comb(r-1, t-2)*(d-1)*(Q-1)*Q
    fillers = (t-1)*comb(r-1, t-1)*(d-1)*(Q-1)*(Q-l)
    rows = {(i, y): {} for i, B in enumerate(blocks) for y in B}
    slots = defaultdict(set)
    unused = defaultdict(int)
    tests = forms = mixed = pairs = 0
    for A in combinations(range(M), t-1):
        above = [i for i, B in enumerate(blocks) if set(A) <= set(B)]
        assert len(above) == d
        for i, j in combinations(above, 2):
            B, D = blocks[i], blocks[j]
            X, U = [sorted(set(b)-set(A)) for b in (B, D)]
            for z in A:
                hits = set()
                for a, h in product(range(1, Q), range(Q)):
                    match = [(p, U[v]) for s, p in enumerate(X) for v in [(a*s+h) % Q] if v < l]
                    hits.update(combinations(match, 2))
                    for y in A:
                        R, S = rows[i, y], rows[j, y]
                        v = choose(m, R, S, q)
                        add_form(v, R, q)
                        add_form(v, S, q)
                        forms += 1
                        mixed += len(v) > 1
                    for b, k, leaves in ((B, i, X), (D, j, U)):
                        for p in leaves:
                            mate = [u if p == x else x for x, u in match if p in (x, u)]
                            if not mate:
                                unused[k, p] += 1
                                continue
                            rank = list(combinations([x for x in b if x != p], t-1)).index(A)
                            key = (mate[0], rank, A.index(z), a)
                            assert key not in slots[k, p]
                            slots[k, p].add(key)
                    tests += 1
                assert len(hits) == 2*comb(l, 2)**2
                pairs += len(hits)
    for k, p in rows:
        assert len(rows[k, p]) == m and unused[k, p] == fillers
        assert len(slots[k, p]) == (M-r)*comb(r-1, t-1)*(t-1)*(Q-1)
    sail = 0
    for i, B in enumerate(blocks):
        for H in combinations(B, t-2):
            for x in set(range(M))-set(B):
                for triple in combinations(sorted(set(B)-set(H)), 3):
                    w = triple[0]
                    for p in (*H, *triple):
                        S = tuple(sorted((*H, x, w if p in H else p)))
                        hit, = table[S]
                        assert x in blocks[hit] and p in blocks[hit]
                    sail += 1
    # The sum polynomial must vanish at all but the shifted pivot and at both crosses.
    for inputs in combinations(range(r), t):
        values = [rng.randrange(q) for _ in range(r)]
        poly = [(p, values[p]) for p in inputs]
        y = [eval_at(poly, p, q) for p in range(r)]
        for trial in combinations(range(r), t):
            assert [eval_at([(p, y[p]) for p in trial], a, q) for a in range(r)] == y
        assert sum((y[p]+p**t) % q == 0 for p in range(r)) <= t
        for z in range(t-1):
            for a, b in combinations(range(t-1, r), 2):
                g = [(p, int(p == z)) for p in range(t-1)]+[(a, 0)]
                assert eval_at(g, b, q) != 0
    print((t, r, M), Q, 'tests, forms, mixed, pairs, sails, fillers per point',
          tests, forms, mixed, pairs, sail, fillers)


if __name__ == '__main__':
    verify(binary(), 3, 2)
    verify(binary(), 3, 3)
    verify(witt(), 4, 2)
    verify(inversive(), 3, 3)
    verify(inversive(), 3, 5)

