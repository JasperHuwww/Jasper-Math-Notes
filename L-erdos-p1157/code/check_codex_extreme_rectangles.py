"""Construct the extremal rectangles, then inspect them without the port data."""
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from math import comb, factorial
from random import Random


def bits(mask):
    while mask:
        i = mask & -mask
        yield i
        mask ^= i


def lcm(a, b):
    from math import gcd
    return a // gcd(a, b) * b


def size(m):
    n = 1
    for d in range(m):
        for e in range(m-d):
            n = lcm(n, factorial(m+1)//(factorial(d)*factorial(e)*factorial(m-1-d-e)))
    return n


def orders(side, copies):
    r = len(list(bits(side)))
    arcs = {}
    paths = []
    for _ in range(copies):
        mask = 0
        order = []
        while side != mask:
            for i in bits(side ^ mask):
                key = (mask, i)
                if key not in arcs:
                    j = len(order)
                    assert copies % (comb(r, j)*(r-j)) == 0
                    arcs[key] = copies // (comb(r, j)*(r-j))
                if arcs[key]:
                    arcs[key] -= 1
                    order.append(i)
                    mask |= i
                    break
            else:
                raise AssertionError("depleted prefix")
        paths.append(order)
    assert not any(arcs.values())
    return paths


def build(m, rng):
    n = size(m)
    states = []
    ports = defaultdict(list)
    full = (1 << m)-1
    for positive in range(full+1):
        count, rem = divmod(n, (m+1)*comb(m, len(list(bits(positive)))))
        assert rem == 0
        left = orders(positive, count)
        right = orders(full ^ positive, count)
        rng.shuffle(right)
        for before, after in zip(left, right):
            suffix = full
            for i in before+after:
                suffix ^= i
                desired = suffix | (positive & i)
                ports[positive, i, desired].append(len(states))
            states.append(positive)
    assert len(states) == n
    latin = [[None]*m for _ in states]
    for (a, i, b), xs in ports.items():
        zs = ports[b, i, a].copy()
        assert len(xs) == len(zs)
        rng.shuffle(zs)
        for x, z in zip(xs, zs):
            latin[x][i.bit_length()-1] = z
    return latin, states


def independent_test(t, colours, distribution=True):
    n, m = len(t), len(t[0])
    h = [0]*n
    inv = [[None]*m for _ in t]
    for x, row in enumerate(t):
        assert len(set(row)) == m
        for i, z in enumerate(row):
            assert inv[z][i] is None
            inv[z][i] = x
            h[z] |= colours[x] & (1 << i)
    for arr in (colours, h):
        assert 3*sum((2*len(list(bits(u)))-m)**2 for u in arr) == n*m*(m+2)
        if distribution:
            for mask, count in Counter(arr).items():
                assert count*(m+1)*comb(m, len(list(bits(mask)))) == n
            assert len(set(arr)) == 2**m
    for board, f, g in ((t, colours, h), (inv, h, colours)):
        for x, row in enumerate(board):
            for i, j in combinations(range(m), 2):
                a, b = g[row[i]], g[row[j]]
                assert a != b and (a & b) in (a, b)
                assert bool(a & (1 << j)) != bool(b & (1 << i))
    # Enumerate potential four-cycles even when the row-symbol graph is sparse.
    crosses = [{z: i for i, z in enumerate(row)} for row in t]
    for x, row in enumerate(t):
        for i, z in enumerate(row):
            for j, zz in enumerate(row):
                if j == i:
                    continue
                xx = inv[zz][i]
                k = crosses[xx].get(z)
                if k is None:
                    continue
                marks = [bool(colours[u] & (1 << l))
                         for u, l in ((x, i), (x, j), (xx, i), (xx, k))]
                assert len(set(marks)) > 1


def cycles_ok(t, f):
    n, m = len(t), len(t[0])
    for i, j in combinations(range(m), 2):
        rev = {row[j]: x for x, row in enumerate(t)}
        left = set(range(n))
        while left:
            x = min(left)
            signs = []
            while x in left:
                left.remove(x)
                signs.append(bool(f[x] & (1 << i)))
                x = rev[t[x][i]]
                signs.append(bool(f[x] & (1 << j)))
            if any(signs[a] == signs[a-3] for a in range(len(signs))):
                return False
            if 3*sum(s != signs[a-1] for a, s in enumerate(signs)) != len(signs):
                return False
    return True


def main():
    rng = Random(693)
    tested = found = biased = entries = 0
    for n in range(2, 5):
        seq = list(range(n))
        for perm in permutations(seq):
            if any(perm[i] == i for i in seq):
                continue
            t = list(zip(seq, perm))
            for signs in product(range(4), repeat=n):
                tested += 1
                if cycles_ok(t, signs):
                    independent_test(t, signs, False)
                    found += 1
                    biased += (2*sum(u & 1 for u in signs) != n)
    assert biased > 0
    print("Width two:", tested, found, biased, "examined, extreme, biased")
    for m in range(1, 9):
        t, f = build(m, rng)
        independent_test(t, f)
        assert cycles_ok(t, f)
        print("m, n:", m, len(t))
        entries += m*len(t)
    print(entries, "constructed entries verified")


if __name__ == "__main__":
    main()
