"""Exact finite checks of the keys and sign implications in square-synchronization."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def verify(n, rng):
    # Partial Latin systems with small, large and unrestricted label sets.
    axes = [rng.sample(range(n), n) for _ in range(3)]
    p, t, l = {}, {}, {}
    for x, b in product(range(n), repeat=2):
        z = axes[2][(axes[0][x] + axes[1][b]) % n]
        if rng.randrange(2):
            p[b, x] = z
            t[b, z] = x
            l[x, z] = b
    group = rng.sample(range(n), rng.randrange(2, n+1))

    def g(x, z):
        return 2 * int((x, z) in l) - 1

    def flip(b, x, y):
        return int(g(x, p[b, y]) == g(y, p[b, x]))

    count = Counter(hosts=1)
    label, symbol = defaultdict(dict), defaultdict(dict)
    key1, key2 = set(), set()
    for b, s in product(group, repeat=2):
        for a in range(n):
            if (s, a) not in p or (b, a) in p:
                continue
            z = p[s, a]
            if (b, z) not in t:
                continue
            r = t[b, z]
            if (s, r) not in p:
                # The flip at z fails since neither cross exists.
                assert (b, a) not in p
                count["domain_errors"] += 1
                continue
            c = p[s, r]
            if (a, c) in l or (b, c) in t:
                assert flip(s, a, r) or (b, c) in t and (s, z) in t
                count["domain_errors"] += 1
                continue
            assert (b, s, c) not in key1 and (b, s, a) not in key2
            key1.add((b, s, c))
            key2.add((b, s, a))
            label[b, s][a] = z, r, c
            symbol[b, z][s] = a, r, c
            count["triangles"] += 1
    for (b, s), rows in label.items():
        loads = [set(), set(), set()]
        for a, x in product(rows, repeat=2):
            z, r, c = rows[a]
            u, y, d = rows[x]
            bad = int(g(x, c) == g(a, d))
            assert bad == (flip(s, x, r) ^ flip(s, a, y) ^ flip(b, r, y))
            for seen, key in zip(loads, [(x, r), (a, y), (r, y)]):
                assert key not in seen
                seen.add(key)
            count["same_label"] += 1
    cross_keys, skew_keys, first_keys, second_keys = set(), set(), set(), set()
    for (b, z), slots in symbol.items():
        for s, j in product(slots, repeat=2):
            a, r, c = slots[s]
            x, y, d = slots[j]
            assert r == y and l[r, z] == b
            assert (g(x, c), g(a, d)) == (g(t[j, z], p[s, r]), g(t[s, z], p[j, r]))
            for keys, key in ((cross_keys, (r, z, s, j)), (skew_keys, (a, x, b, z)),
                              (first_keys, (b, s, a, x)), (second_keys, (b, j, x, a))):
                assert key not in keys
                keys.add(key)
            count["same_symbol"] += 1
    return count


def sign_implications():
    count = Counter()
    for a, b, c, d, u, v in product((-1, 1), repeat=6):
        # Shared-label products and shared-symbol tests with errors.
        assert (u != v) <= (a != -c) + (b != -d) + (a*b != u) + (c*d != v)
        assert (u != v) <= (a != -b) + (a != u*c) + (b != v*d) + (c != -d)
        assert (u*v*c == -1) <= (u != a*b) + (v != b*d) + (c != a*d)
        count["sign_tests"] += 3
    return count


if __name__ == "__main__":
    rng = Random(6236619)
    total = sign_implications()
    for n in range(3, 26):
        for _ in range(8):
            total.update(verify(n, rng))
    print(dict(total))
