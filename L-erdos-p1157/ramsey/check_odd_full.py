"""Exhaust full signed arrays at orders 4, 8, 12, 16 by tournament halves."""
from collections import Counter
from itertools import combinations, permutations
from check_odd_rows import matches, decompose


def regular(n):
    rows = []
    deg = n//2

    def go():
        i = len(rows)
        if i == n:
            yield tuple(rows)
            return
        prev = frozenset(j for j, r in enumerate(rows) if i not in r)
        need = deg-len(prev)
        if not 0 <= need <= n-i-1:
            return
        for plus in combinations(range(i+1, n), need):
            rows.append(prev.union(plus))
            yield from go()
            rows.pop()
    yield from go()


def encode(a, indices):
    return tuple(int(y in a[x]) for i, x in enumerate(indices) for y in indices[i+1:])


def representatives(n):
    seen = set()
    for a in regular(n):
        if encode(a, range(n)) in seen:
            continue
        seen.update(encode(a, order) for order in permutations(range(n)))
        yield a


def incidence(a):
    # Sort incidence columns lexicographically, largest first.
    n = len(a)
    k = (n-1)//2
    target = k+1
    rows = []
    counts = [0]*n
    choices = list(map(frozenset, combinations(range(n), target)))

    def go():
        i = len(rows)
        if i == n:
            if min(counts) == max(counts) == target:
                yield tuple(rows)
            return
        for c in choices:
            if any(j in c and j-1 not in c and all(
                    (j in r) == (j-1 in r) for r in rows) for j in range(1, n)):
                continue
            if any(not target-(n-i-1) <= v+(j in c) <= target
                   for j, v in enumerate(counts)):
                continue
            if any(len(c & rows[j])+len(a[i] & a[j]) != k for j in range(i)):
                continue
            rows.append(c)
            for j in c:
                counts[j] += 1
            yield from go()
            for j in c:
                counts[j] -= 1
            rows.pop()
    yield from go()


def second_half(a, m):
    n = len(a)
    k = n//2
    rows = []

    def go():
        j = len(rows)
        if j == n:
            yield tuple(rows)
            return
        for c in combinations([x for x in range(n) if x != j], k):
            if any((l in c) == (j in rows[l]) for l in range(j)):
                continue
            if any(len(m[i].intersection(c)) != sum(j in m[h] for h in a[i])
                   for i in range(n)):
                continue
            rows.append(frozenset(c))
            yield from go()
            rows.pop()
    yield from go()


def convert(a, b, m):
    n = len(a)
    size = 2*n+2
    out = [set(range(1, size)), set(range(2, n+2))]
    for i in range(n):
        out.append({x+2 for x in a[i]} | {x+2+n for x in m[i]})
    for j in range(n):
        out.append({1} | {i+2 for i in range(n) if j not in m[i]} |
                   {y+2+n for y in b[j]})
    f = [[1 if i == j or j in out[i] else -1 for j in range(size)] for i in range(size)]
    assert all(f[i][j] == -f[j][i] for i in range(size) for j in range(i))
    if all(sum(x*y for x, y in zip(f[i], f[j])) == 0
           for i in range(size) for j in range(i)):
        return f


def cycle_type(s, t):
    return tuple(sorted(map(len, decompose(tuple(s.index(x) for x in t)))))


def partitions(n, pool, even_only):
    selected = [tuple(range(n))]

    def go(opts):
        i = len(selected)
        if i == n:
            yield tuple(selected)
            return
        for p in opts:
            if p[0] != i:
                continue
            selected.append(p)
            yield from go([q for q in opts if q[0] > i and all(
                x != y for x, y in zip(p, q)) and
                (not even_only or all(d % 2 == 0 for d in cycle_type(p, q)))])
            selected.pop()
    if even_only:
        pool = [p for p in pool if all(len(c) % 2 == 0 for c in decompose(p))]
    yield from go(pool)


def odd_possible(matchings):
    # Bits on row-column entries. Each equally labelled pair imposes XOR 1.
    n = len(matchings)
    pivots = {}
    for p in matchings:
        for i, j in combinations(range(n), 2):
            val = sum(1 << (x*n+y+1) for x in (i, j) for y in (p[i], p[j])) + 1
            while val > 1:
                b = val.bit_length()
                if b not in pivots:
                    pivots[b] = val
                    break
                val ^= pivots[b]
            if val == 1:
                return False
    return True


def all_three(table):
    n = len(table)
    return (odd_possible(tuple(tuple(p.index(y) for p in table) for y in range(n)))
            and odd_possible(tuple(tuple(p[x] for p in table) for x in range(n))))


def run(size):
    n = size//2-1
    data = Counter()
    types = Counter()
    for a in representatives(n):
        data["regular"] += 1
        for m in incidence(a):
            data["incidence"] += 1
            for b in second_half(a, m):
                f = convert(a, b, m)
                if f is None:
                    continue
                data["matrices"] += 1
                pool = list(matches(f))
                types[tuple(sorted(Counter(tuple(sorted(map(len, decompose(p))))
                                           for p in pool).items()))] += 1
                for even in (True, False):
                    for table in partitions(size, pool, even):
                        data["even" if even else "one"] += 1
                        if even and all_three(table):
                            data["three"] += 1
    print(size, data, types, flush=True)


if __name__ == "__main__":
    for size in (4, 8, 12, 16):
        run(size)
