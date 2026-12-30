"""Check the finite identities of twisted-translations.md.

No finite test here implies irreducibility, descent or uniform point counts.
"""
from collections import Counter
from itertools import product
from math import gcd
from random import Random
from check_codex_affine_lines import Field


def verify(K, i, j, cnt):
    F, U, q, p = K.F, K.U, K.q, K.p
    a, d, m, inv = K.add, K.sub, K.mul, K.inv
    rng = Random(97242+q)
    P, Q = p**i, p**j
    D = Q//P-1

    def power(x, n):
        y = 1
        for _ in range(n % (q-1)):
            y = m[y][x]
        return y

    def summ(seq):
        v = 0
        for x in seq:
            v = a[v][x]
        return v

    mu = [t for t in U if power(t, D) == 1]
    forbidden = {m[power(x, P-1)][power(y, Q-1)] for x, y in product(U, repeat=2)}
    c = next(t for t in U if t not in forbidden)
    forward, backward = {s: {} for s in U}, {s: {} for s in U}
    info = {}
    for x, y in product(U, repeat=2):
        z = m[x][y]
        w = m[c][m[power(x, P-1)][power(y, Q-1)]]
        s = m[z][d[1][w]]
        assert s == d[z][m[c][m[power(x, P)][power(y, Q)]]]
        forward[s][x] = y
        backward[s][y] = x
        info[x, y] = s, w, z
    assert all(len(move) == len(U) for move in [*forward.values(), *backward.values()])
    powers = {t: (power(t, Q-1), power(t, 1-P), power(t, Q-P)) for t in U}
    for (x, y), (s, w, z) in info.items():
        for l, b, delta in powers.values():
            assert info[m[l][x], m[b][y]] == (m[delta][s], w, m[delta][z])
            cnt["scaled cells"] += 1
        for t in mu:
            assert info[m[t][x], m[inv[t]][y]] == (s, w, z)
            cnt["deck translates"] += 1

    # Constant term gives a nontrivial additive character. Count exact integer
    # exponents before evaluating any roots of unity.
    hist = {}
    for b in F:
        ex = [0]*p
        for _, _, u in powers.values():
            ex[m[b][u] % p] += 1
        hist[b] = ex
    mass = [0]*p
    for b in F:
        for _, _, u in powers.values():
            assert hist[b] == hist[m[b][u]]
            cnt["coset identities"] += 1
        for s, t in product(range(p), repeat=2):
            mass[(s-t) % p] += hist[b][s]*hist[b][t]
    assert len(set(mass[1:])) == 1
    assert mass[0]-mass[1] == q*gcd(q-1, Q-P)*(q-1)

    # Prime-to-p character projections used to isolate the edges in the
    # critical derivative. This checks distinctness on the finite subgroups.
    rows = [t for t in U if power(t, P-1) == 1]
    cols = [t for t in U if power(t, Q-1) == 1]
    assert min(len(rows), len(cols)) > 1
    gauge = []
    for h in range(10):
        edge = ((h+1)//2 % 5, h//2)
        gauge.append([t if vertex == edge[side] else 1 for side, torus in enumerate((rows, cols))
                      for vertex in range(5) for t in torus])
    assert len(set(map(tuple, gauge))) == 10
    cnt["gauge pairs"] += 45

    # The polynomial derivative alone can vanish for a nontrivial offset.
    for w in U:
        for degree in range(1, 16):
            val = power(w, degree)
            deriv = m[degree % p][power(w, degree-1)]
            test = a[val][m[d[1][w]][deriv]]
            assert m[w][test] == a[m[w][val]][m[deriv][m[w][d[1][w]]]]
            b = m[d[1][w]][power(w, p*degree)]
            assert a[b][m[d[1][w]][d[0][power(w, p*degree)]]] == 0
            cnt["derivative identities"] += 1

    def step(v, s, t):
        x1, x2, y1, y2, u1, u2, v1, v2 = v
        r, l = backward[s][y1], backward[s][y2]
        g, h = forward[s][x1], forward[s][x2]
        return (r, l, g, h, d[v1][a[t][offset(r, y1)]], d[v2][a[t][offset(l, y2)]],
                a[u1][a[t][offset(x1, g)]], a[u2][a[t][offset(x2, h)]])

    degree = 0

    def offset(x, y):
        _, w, z = info[x, y]
        return m[z][power(w, degree)]

    def fixed(word, flip):
        roots = []
        for x in U:
            z = x
            for b, s in enumerate(word):
                z = (backward if (b+flip) % 2 else forward)[s][z]
            if z == x:
                roots.append(x)
        return [(x, y) for x in roots for y in roots if m[y][inv[x]] not in mu]

    successful = 0
    nonzero = 0
    for attempt in range(4000):
        word = [rng.choice(U) for _ in range(10)]
        if attempt % 29 == 0:
            word[5:] = reversed(word[:5])
        p1, p2 = fixed(word, 0), fixed(word, 1)
        if not (p1 and p2):
            continue
        degree = rng.choice([0, 2, 3, 5])
        base = rng.choice(p1)+rng.choice(p2)
        f = [rng.choice(F) for _ in range(3)]
        f.append(d[a[f[0]][f[1]]][f[2]])
        phase = 0
        for slot, z in enumerate(base):
            inc = 0
            for b, s in enumerate(word):
                if (b+slot//2) % 2:
                    x = backward[s][z]
                    inc = d[inc][offset(x, z)]
                    z = x
                else:
                    y = forward[s][z]
                    inc = a[inc][offset(z, y)]
                    z = y
            assert z == base[slot]
            phase = a[phase][m[f[slot]][inc]]
        for _ in range(3):
            start = base+tuple(rng.choice(F) for _ in range(4))
            v = start
            for s in word:
                t = rng.choice(F)
                old = v
                v = step(v, s, t)
                assert step(v, s, t) == old
                cnt["matching involutions"] += 1
            assert v[:4] == base
            assert summ(m[f[l]][d[v[4+l]][start[4+l]]] for l in range(4)) == phase
            cnt["return phases"] += 1
        successful += 1
        nonzero += phase != 0
        if successful == 160:
            break
    assert successful >= 100
    cnt["nonzero phases"] += nonzero
    cnt["fields"] += 1


if __name__ == "__main__":
    counts = Counter()
    for p, poly, i, j in [(3, [1, 0], 1, 2), (3, [1, 2, 0], 1, 2),
                          (2, [1, 1, 0, 0], 2, 4), (2, [1, 1, 0, 0, 0, 0], 2, 4),
                          (5, [2, 0], 1, 2)]:
        verify(Field(p, poly), i, j, counts)
    assert counts["nonzero phases"] > 0
    print(dict(counts))
