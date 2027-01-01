"""Exact local and index-pattern tests for raw-logarithm.md."""
from collections import Counter
from itertools import product, permutations
from random import Random

stats = Counter()
random = Random(13820101)


def local(b):
    h = b*b
    triples = {}
    for p, d in product(range(h), repeat=2):
        a, r = divmod(p, b)
        j, s = divmod(d, b)
        if b == 4:
            # One-base-cell three-star table.
            bit = (a & 1) ^ (j >> 1)
            u = ((a >> 1) ^ bit) + 2*((j & 1) ^ bit)
        else:
            assert b == 2
            u, bit = a ^ j, a
        w = ((r+s+u) % b)*b+u
        triples[p, d, w] = bit
    H = range(h)
    for i, j, k in permutations(range(3)):
        pairs = {(e[i], e[j]): e[k] for e in triples}
        assert len(pairs) == h*h
        stats["inverses"] += len(pairs)
    for letter in H:
        sums = {(((p//b)+(w//b)) % b, (p+w) % b)
                for p, d, w in triples if d == letter}
        assert len(sums) == h
    if b == 4:
        for i, j, k in permutations(range(3)):
            by_pivot = {(e[j], e[k]): e[i] for e in triples}
            colours = {(e[i], e[j]): t for e, t in triples.items()}
            hits = 0
            for y, t, z in product(H, repeat=3):
                x, s = by_pivot[y, z], by_pivot[t, z]
                hits += colours[x, y] == colours[s, t] == colours[x, t] == colours[s, y]
            assert hits*4 == h**3
            stats["local pivot tests"] += h**3
    return triples


def relation(b, axis, perm):
    h = b*b
    if axis is None:
        edges = [(x, y, (-(x//b+y//b) % b)*b+(-(x+y) % b))
                 for x, y in product(range(h), repeat=2)]
    else:
        def arrange(p, d, w):
            return ((perm[d], p, w), (p, perm[d], w), (p, w, perm[d]))[axis]
        edges = [arrange(*e) for e in base[b]]
    return ({(x, y): z for x, y, z in edges},
            {(y, z): x for x, y, z in edges},
            {(x, z): y for x, y, z in edges})


def response(slots, key, h):
    a, b, c = key
    out = []
    for p in range(h):
        u = slots[0][0][p, a]
        j = slots[1][1][b, u]
        z = slots[2][0][j, c]
        out.append(slots[3][2][p, z])
    return out


def factors(b):
    h = b*b
    letters = range(h)
    additive = relation(b, None, ())
    active = relation(b, 1, tuple(reversed(letters)))
    for i, key in product(range(4), product(letters, repeat=3)):
        S = [additive]*4
        S[i] = active
        assert sorted(response(S, key, h)) == list(letters)
        stats["uniform single slots"] += 1

    # At h=4 integrate the last permutation exactly for every key.
    if h != 4:
        return
    for axis, first, last in ((0, 0, 3), (0, 1, 2), (2, 0, 1), (2, 2, 3)):
        perms = [relation(b, axis, perm) for perm in permutations(letters)]
        for fixed, key in product(perms, product(letters, repeat=3)):
            additive_out = response([additive]*4, key, h)[0]
            collisions = matches = 0
            for perm in perms:
                S = [additive]*4
                S[first], S[last] = fixed, perm
                row = response(S, key, h)
                collisions += sum(t*t for t in Counter(row).values())
                matches += row.count(additive_out)
                stats["two-slot trials"] += 1
            assert collisions == len(perms)*2*h
            assert matches == len(perms)
            stats["permutation averages"] += 1


def pattern(m, a, b, c, i, s):
    j = (a-b+c) % m
    A = {a, b, c, j}
    rows, labels = set(), set()
    for x in (i, s):
        z = (-x-a) % m
        u = (-z-b) % m
        w = (-u-c) % m
        assert (w+x+j) % m == 0
        rows.update((x, u))
        labels.update((z, w))
    return frozenset(rows), frozenset(A), frozenset(labels)


def patterns(m):
    mult = Counter()
    for a, b, c, i, s in product(range(m), repeat=5):
        sets = pattern(m, a, b, c, i, s)
        if sum(map(len, sets)) == 12:
            mult[sets] += 1
            stats["full patterns"] += 1
            for key, size in zip((i, a, (-i-a) % m), sets):
                assert key in size
        stats["patterns"] += 1
    assert max(mult.values(), default=0) <= 4**5
    assert m**5-sum(mult.values()) <= 14*m**4


def global_trials(m, draws):
    b = 4
    h = b*b
    H = range(h)
    additive = relation(b, None, ())
    active = {}
    for i, j in product(range(m), repeat=2):
        k = (-i-j) % m
        for axis in range(3):
            active[i, j, axis] = relation(b, axis, random.sample(H, h))
    for _ in range(draws):
        a, v, c, i, s = [random.randrange(m) for _ in range(5)]
        d = (a-v+c) % m
        sets = pattern(m, a, v, c, i, s)
        for family, site in product(range(3), range(m)):
            key = tuple(random.choices(H, k=3))
            out = []
            for p in (i, s):
                u = (p+a-v) % m
                slots = []
                for x, y in ((p, a), (u, v), (u, c), (p, d)):
                    k = (-x-y) % m
                    slots.append(active[x, y, family] if (x, y, k)[family] == site else additive)
                out.append(response(slots, key, h)[random.randrange(h)])
            assert out[0] == out[1] or site in sets[family]
            stats["global coordinate pairs"] += 1


if __name__ == "__main__":
    base = {b: local(b) for b in (2, 4)}
    for b in base:
        factors(b)
    for m in (5, 7, 11):
        patterns(m)
    global_trials(7, 500)
    print(sorted(stats.items()))
