"""Test chord transfer, holes, and the 3-by-3 parity contradiction."""
from collections import Counter
from itertools import product, permutations
from random import Random
from check_odd_short import M, latin


def check_rectangles():
    # A rectangle is specified by two rows and two columns.
    tests = [(i, j, i, j) for i in range(3) for j in range(i+1, 3)]
    tests += [(1, 2, 0, 1), (0, 1, 1, 2)]
    scores = Counter()
    for f in product((-1, 1), repeat=9):
        vals = [f[3*i+a]*f[3*i+b]*f[3*j+a]*f[3*j+b] for i, j, a, b in tests]
        assert not all(v == -1 for v in vals)
        scores[vals.count(-1)] += 1
    print("five tests, number satisfied", scores)


def check_table(M, holes, counts):
    assert latin(M)
    n = len(M)
    base = range(n)
    label = {(x, row[x]): a for a, row in enumerate(M) for x in base
             if (x, row[x]) not in holes}

    def step(v, a):
        if v is None:
            return None
        side, j = v
        x, y = (M[a].index(j), j) if side else (j, M[a][j])
        return (1-side, x if side else y) if (x, y) in label else None

    def along(x, word):
        for a in word:
            x = step(x, a)
        return x

    def interchange(v, a, r):
        y = along(v, (a, r))
        return a != r and y is not None and y == along(v, (r, a))

    def helpers(x, b, a, c):
        L = {}
        for r in base:
            if not interchange(x, c, r):
                continue
            v = x
            for s in (b, a, b):
                if not interchange(v, s, r):
                    break
                v = step(v, s)
            else:
                L[step(x, r)] = r
        return L

    extra = Counter()
    preimages = set()
    for x, a, b in product(base, repeat=3):
        if a == b:
            continue
        v = (0, x)
        u = along(v, (b, a))
        y2 = step(u, b)
        if y2 is None:
            continue
        c = label.get((x, y2[1]))
        if c is None:
            extra[0, x, y2[1], b] += 1
            continue
        assert (x, b, c) not in preimages
        preimages.add((x, b, c))
        assert (c == a) == interchange(v, a, b)
        if c == a:
            continue
        assert c != b and not interchange(v, b, c)
        counts["nonreturn"] += 1
        L, R = helpers(v, b, a, c), helpers(u, b, a, c)
        common = set(L).intersection(R)
        if not common:
            continue
        counts["helper pairs"] += len(common)
        w = along(u, (b, a))
        y3 = step(w, b)
        y1 = step(v, b)
        assert y3 is not None and step(u, c) == y3
        assert len({v, u, w}) == len({y1, y2, y3}) == 3
        if (w[1], y1[1]) not in label:
            extra[1, w[1], y1[1], a] += 1
            counts["bottom hole"] += 1
        if (x, y3[1]) not in label:
            extra[2, x, y3[1], c] += 1
            counts["top hole"] += 1
        counts["transport"] += 1
    assert max(extra.values(), default=0) <= 1
    counts["boards"] += 1


def main():
    check_rectangles()
    S = list(permutations(range(3)))
    group = [tuple(S.index(tuple(x[a[j]] for j in range(3))) for x in S) for a in S]
    rng = Random(1157951)
    counts = Counter()
    for M0 in (group, M, *[[(tuple((x+s) % n for x in range(n))) for s in range(n)]
                         for n in (3, 5, 6, 8, 10)]):
        cells = list(product(range(len(M0)), repeat=2))
        for d in (0, 1, 2, 4):
            for _ in range(12 if d else 1):
                check_table(M0, set(rng.sample(cells, d)), counts)
    print(counts)


if __name__ == "__main__":
    main()
