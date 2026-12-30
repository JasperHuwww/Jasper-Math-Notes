"""Exact checks for the local repair and cube difference estimates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb
from random import Random


def flip(c, i):
    return Counter({x ^ (1 << i): a for x, a in c.items()})


def lap(c, m):
    b = Counter({x: m*a for x, a in c.items()})
    for i in range(m):
        b.subtract(flip(c, i))
    return b


def checkchart(cols, signs, other):
    m, n = len(cols), len(signs)
    b = tau = kappa = mono = edits = 0
    full = (1 << m) - 1
    errors = Counter()
    for x, a in enumerate(signs):
        bits = [a >> i & 1 for i in range(m)]
        old = [other[col[x]] for col in cols]
        assert all((u >> i & 1) == bits[i] for i, u in enumerate(old))
        repaired = old.copy()
        for i, j in combinations(range(m), 2):
            c, d = (old[i] >> j) & 1, (old[j] >> i) & 1
            ch = int(c != bits[i]) + (bits[i] != bits[j]) + (bits[j] != d)
            kappa += abs(ch-1)
            mono += (ch == 0)
            if ch == 1:
                continue
            if bits[i] == bits[j]:
                assert c == d
                repaired[i] ^= 1 << j
                b += 1
            else:
                if c != bits[i]:
                    repaired[i] ^= 1 << j
                    b += 1
                if d != bits[j]:
                    repaired[j] ^= 1 << i
                    b += 1

        def before(i, j):
            return bool(repaired[i] & (1 << j))

        def sorted_group(lst):
            if not lst:
                return []
            p = lst[0]
            below = [i for i in lst[1:] if before(i, p)]
            above = [i for i in lst[1:] if before(p, i)]
            assert 1+len(below)+len(above) == len(lst)
            return sorted_group(below)+[p]+sorted_group(above)

        cycle_count = sum(bits[i] == bits[j] == bits[k] and
                          before(i, j) == before(j, k) == before(k, i)
                          for i, j, k in combinations(range(m), 3))
        tau += cycle_count
        tot = sum((2*bin(u).count("1")-m)**2 for u in repaired)
        tot += (2*sum(bits)-m)**2
        assert 3*(tot+8*cycle_count) == (m+1)*(m+2)*m
        order = sorted_group([i for i in range(m) if bits[i]])
        order += sorted_group([i for i in range(m) if not bits[i]])
        suffix = full
        cost = 0
        for i in order:
            suffix ^= 1 << i
            desired = suffix | (a & (1 << i))
            cost += bin(repaired[i] ^ desired).count("1")
            u = old[i]
            while u != desired:
                j = ((u ^ desired) & -(u ^ desired)).bit_length()-1
                assert j != i
                errors[u] += 1
                errors[u ^ (1 << i)] -= 1
                u ^= 1 << j
                errors[u] -= 1
                errors[u ^ (1 << i)] += 1
                edits += 1
        assert cost <= 2*cycle_count
    expected = lap(Counter(other), m)
    expected[full] -= n
    expected[0] -= n
    for a in signs:
        expected[full ^ a] += 2
    expected.subtract(errors)
    assert not any(expected.values())
    return kappa, mono, b, tau, edits


def check(cols, f):
    m, n = len(cols), len(f)
    h = [0]*n
    inv = [[0]*n for _ in cols]
    for i, col in enumerate(cols):
        for x, z in enumerate(col):
            inv[i][z] = x
            h[z] |= f[x] & (1 << i)
    k, hits, b, tau, edits = [sum(pair) for pair in zip(
        checkchart(cols, f, h), checkchart(inv, h, f))]
    total = n*m*(m-1)
    pairs = sum((2*bin(u).count("1")-m)**2-m for u in f+h)//2
    assert 2*k == total-3*pairs+4*hits
    assert b <= 2*k
    assert 24*(m-1)*tau <= 4*m*(m+1)*k + 12*m*(m-1)*b
    assert edits*(m-1) <= 4*m*m*k
    for arr in f, h:
        target = Counter(arr)
        l1 = sum(abs(Q(target[u], n)-Q(1, (m+1)*comb(m, bin(u).count("1"))))
                 for u in range(1 << m))
        assert l1*total <= 9*m**3*k


def inversion(m, sign):
    # Walsh inversion for Delta_0 Delta_1 delta_empty, using symmetry.
    def value(x):
        return sum(Q(4*(-1)**(bin(s & x).count("1")), 2*r+sign*2*(-1)**r)
                   for s in range(3, 1 << m, 4)
                   for r in [bin(s).count("1")])/(1 << m)
    law = Counter({x: value(x) for x in range(1 << m)})
    assert sum(map(abs, law.values())) <= 2
    out = lap(law, m)
    for x in law:
        out[x] += 2*sign*law[(1 << m)-1-x]
        assert out[x] == {0: 1, 1: -1, 2: -1, 3: 1}.get(x, 0)
        assert law[x] == -law[x ^ 1]


def main():
    rng = Random(695)
    count = 0
    assert 4*Q(13, 16)**16 < Q(1, 4)
    for m in range(3, 9):
        for sign in (-1, 1):
            inversion(m, sign)
    # Include repeated and distinct columns.
    for cols in product(list(permutations(range(2))), repeat=3):
        for arr in product(range(8), repeat=2):
            check(cols, list(arr))
            count += 1
    for m in range(3, 9):
        for _ in range(100):
            n = rng.randrange(3, 17)
            cols = [rng.sample(range(n), n) for _ in range(m)]
            check(cols, [rng.randrange(1 << m) for _ in range(n)])
            count += 1
    print(count, "paired charts and 12 exact inversions passed")


if __name__ == "__main__":
    main()
