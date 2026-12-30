"""Exact finite checks for path-differentials and many-tracks.
Does not test separability over a generic function field or the limiting gap.
"""
from collections import Counter
from itertools import product
from random import Random

from check_codex_affine_lines import Field

rng = Random(501182)
stats = Counter()


def orders():
    for R, T in ((2, 4), (3, 9), (4, 16), (5, 125), (9, 27)):
        for R, T in ((R, T), (T, R)):
            for a in range(-16, 17):
                if (R-T)*a >= 0:
                    continue
                for b in range(-110, 111):
                    lhs = [a+b, R*a+T*b, 0]
                    if lhs.count(min(lhs)) > 1:
                        assert a+b > 0 and R*a+T*b == 0
                        stats["tied valuations"] += 1
                    if a+b <= 0:
                        assert lhs[1] < min(lhs[0], lhs[2])
                        stats["forbidden valuations"] += 1


def chain(K, i, j):
    p, U, m = K.p, K.U, K.q-1
    P, Q = p**i, p**j
    add, sub, mul, inv = K.add, K.sub, K.mul, K.inv

    def power(x, n):
        y = 1
        for _ in range(n % m):
            y = mul[y][x]
        return y

    mu = [t for t in U if power(t, Q//P-1) == 1]
    forbidden = {mul[power(x, P-1)][power(y, Q-1)] for x, y in product(U, repeat=2)}
    c = next(t for t in U if t not in forbidden)
    H = [{s: {} for s in U} for _ in range(2)]
    for x, y in product(U, repeat=2):
        s = sub[mul[x][y]][mul[c][mul[power(x, P)][power(y, Q)]]]
        H[0][s][x] = y
        H[1][s][y] = x
    assert all(len(h) == m for side in H for h in side.values())
    for s, x, t in product(U, U, mu):
        assert H[0][s][mul[t][x]] == mul[inv[t]][H[0][s][x]]
        stats["deck checks"] += 1

    def path(word, a, direction):
        for k, s in enumerate(word):
            a = H[(direction+k) % 2][s][a]
        return a

    for l in (2, 3, 5, 9, 13):
        for step in range(40):
            # The signed differential vanishes in both orientations.
            nodes = [rng.choice(U) for _ in range(2*l)]
            tang = [rng.randrange(K.q) for _ in nodes]
            r = 0
            for k, x in enumerate(nodes):
                h = (k+1) % (2*l)
                y = nodes[h]
                dz = add[mul[x][tang[h]]][mul[y][tang[k]]]
                dlog = mul[dz][inv[mul[x][y]]]
                r = (add if k % 2 else sub)[r][dlog]
            assert r == 0
            stats["cycle differentials"] += 1
            half = [rng.choice(U) for _ in range(l)]
            word = (half+half[::-1] if step % 4 == 0 else
                    half+[rng.choice(U) for _ in range(l)])
            for direction in (0, 1):
                ends = {x: path(word, x, direction) for x in U}
                fixed = [x for x in U if ends[x] == x]
                if step % 4 == 0:
                    assert fixed == list(U)
                    stats["full retraces"] += 1
                seen = {}
                for x in fixed:
                    seen.setdefault(min(mul[x][t] for t in mu), []).append(x)
                assert all(len(orbit) == len(mu) for orbit in seen.values())
                # Count ordered distinct deck classes, using their actual sizes.
                f = [1]+[0]*6
                for orbit in seen.values():
                    for h in range(6, 0, -1):
                        f[h] += h*len(orbit)*f[h-1]
                for h in range(1, 7):
                    assert f[h] == f[h-1]*(len(fixed)-(h-1)*len(mu))
                    stats["track counts"] += 1
                if m <= 8:
                    for length in (1, 2, 4):
                        count = 0
                        for z in product(fixed, repeat=length):
                            if all(mul[z[e]][inv[z[d]]] not in mu
                                   for e in range(length) for d in range(e)):
                                count += 1
                        assert count == f[length]
                        stats["tuple enumerations"] += 1


if __name__ == "__main__":
    orders()
    for p, poly, i, j in [(3, [1, 0], 1, 2), (3, [1, 2, 0], 1, 2),
                          (2, [1, 1, 0, 0, 0, 0], 2, 4), (5, [2, 0], 1, 2)]:
        chain(Field(p, poly), i, j)
    print(dict(stats))
