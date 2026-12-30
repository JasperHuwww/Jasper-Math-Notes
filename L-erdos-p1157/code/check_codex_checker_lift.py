"""Exact finite checks of the chamber cost and the four-vertex lift."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random


def projections(table):
    p = {}
    for e in table:
        for i in range(3):
            key = i, e[i-2], e[i-1]
            assert key not in p
            p[key] = e
    return p


def check(table, bits, brute=False):
    base = projections(table)
    lifted = []
    for a, b, c in table:
        f, g, h = bits[(a, b, c)]
        for i, j, l in product(range(2), repeat=3):
            lifted.append(((a, i, j), (b, i^f, l), (c, j^g, l^h)))
    p = projections(lifted)
    w = Counter()
    even = Counter()
    for i in range(3):
        at = defaultdict(list)
        for e in lifted:
            at[e[i]].append(e)
        for v in at.values():
            for e, d in permutations(v, 2):
                k = p.get((i, e[i-2], d[i-1]))
                h = p.get((i, d[i-2], e[i-1]))
                if all(e[j][0] == d[j][0] for j in range(3)):
                    assert k is h is None
                if k is not None and h is not None:
                    w[frozenset((e, d, k, h))] += 1
        for e, d in permutations(table, 2):
            if e[i] != d[i]:
                continue
            k = base.get((i, e[i-2], d[i-1]))
            h = base.get((i, d[i-2], e[i-1]))
            if k is not None and h is not None:
                if sum(bits[x][2-i] for x in (e, d, k, h)) % 2 == 0:
                    even[i] += 1

    def span(q):
        return sum(len(set(xs)) for xs in zip(*q))
    if brute:
        assert set(w) == {frozenset(q) for q in combinations(lifted, 4)
                          if span(q) <= 7}
    for q in w:
        assert len(q) == 4 and span(q) in (6, 7)
        assert w[q] == (12 if span(q) == 6 else 2)
    pasch = sum(span(q) == 6 for q in w)
    assert 2*(len(w) + 5*pasch) == 8*sum(even.values())
    return Counter(boards=1, edges=len(lifted), witnesses=len(w),
                   pasch=pasch, ordered_even=sum(even.values()),
                   brute=int(brute))


def main():
    stats = Counter()
    rng = Random(556)
    for n in range(1, 8):
        full = [(x,y,(x+y) % n) for x,y in product(range(n),repeat=2)]
        if n == 2:
            for signs in product(range(8), repeat=4):
                bits = {e:tuple((s >> j) & 1 for j in range(3))
                        for e,s in zip(full, signs)}
                stats += check(full, bits, sum(signs) <= 2)
        for _ in range(35):
            t = [e for e in full if rng.randrange(7)]
            bits = {e:tuple(rng.randrange(2) for _ in range(3)) for e in t}
            stats += check(t, bits, n <= 2)
    for d in range(6):
        orders = list(permutations(range(d+1)))
        keep = [set(o[o.index(0)+1:]) for o in orders]
        t = 0
        pairs = 0
        for a,b in product(keep, repeat=2):
            r = len(a & b)
            count = sum({j,j+1} <= a & b for j in range(1,d,2))
            assert 4**count*(1+r) <= 2**r*3**count
            t += r
            pairs += count
        assert t*4 == d*len(keep)**2
        assert pairs*9 == (d//2)*len(keep)**2
        stats['orders'] += len(keep)**2
    print(dict(stats))


if __name__ == '__main__':
    main()
