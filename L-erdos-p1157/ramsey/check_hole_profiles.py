"""Exact finite parts of hole-profiles.md, including the terms dropped by cuts.

The random partial Latin tables need not be near an asymptotic endpoint.
"""
from collections import Counter
from itertools import product
from random import Random


def test(p, n, counts):
    labels = range(n)
    t = {(b, z): i for (i, b), z in p.items()}
    m = {(i, z): b for (i, b), z in p.items()}
    assert len(p) == len(t) == len(m)

    def f(i, b):
        return 2 * int((i, b) in p) - 1

    def h(b, z):
        return 2 * int((b, z) in t) - 1

    a = [[i for i in labels if (i, d) in p] for d in labels]
    j = {(i, d, b): f(i, b)*h(b, z) for (i, d), z in p.items() for b in labels}
    D = {(d, b): 2*sum(j[i, d, b] for i in a[d]) for b in labels for d in labels}
    for d in labels:
        holes = [u for u in labels if (d, u) not in t]
        R = {(u, b): 2*f(t[b, u], d) if (b, u) in t else 0
             for u in holes for b in labels}
        for b in labels:
            assert 2*sum(R[u, b] for u in holes) == (
                2*sum(f(k, d) for k in a[b]) - D[b, d])
            counts["hole mean expansions"] += 1
        for u in holes:
            assert sum(R[u, b] for b in labels) == 2*sum(
                f(k, d) for k in labels if (k, u) in m)
            marks = [b for b in labels if (b, u) in t and (t[b, u], d) in p]
            assert 4*sum(D[d, b] for b in marks) == sum(
                D[d, b]*(1+h(b, u)+R[u, b]) for b in labels)
            counts["hole selectors"] += 1
        for i in a[d]:
            c = p[i, d]
            marks = [b for b in labels if (i, b) in p and (b, c) in t]
            assert 4*sum(D[d, b] for b in marks) == sum(
                D[d, b]*(1+f(i, b)+h(b, c)+j[i, d, b]) for b in labels)
            counts["middle selectors"] += 1
            for u in holes:
                assert sum(j[i, d, b]*R[u, b] for b in labels) == (
                    sum(R[u, b]*(1+f(i, b)-h(b, c)) for b in labels)
                    - 8*sum(f(t[b, u], d) for b in labels if (i, b) in p
                            and (b, u) in t and (b, c) not in t))
                counts["previous tests"] += 1
        if n <= 8:
            for l in (0, 1, 2):
                left = sum(sum(j[i, d, b]*R[u, b] for b in labels)**l
                           for i in a[d] for u in holes)
                right = 0
                for bs in product(labels, repeat=l):
                    x = y = 0
                    for i in a[d]:
                        v = 1
                        for b in bs:
                            v *= j[i, d, b]
                        x += v
                    for u in holes:
                        v = 1
                        for b in bs:
                            v *= R[u, b]
                        y += v
                    right += x*y
                assert left == right
                counts["separated powers"] += 1

        # Independently reconstruct from each side. Every lost cell must
        # exhibit the indicated failed angle in the chosen orientation.
        first, second = set(), set()
        for i in a[d]:
            c = p[i, d]
            for u in holes:
                if (i, u) not in m:
                    continue
                s = m[i, u]
                if (s, c) not in t:
                    assert (d, u) not in t
                    counts["failed row"] += 1
                    continue
                r = t[s, c]
                if (r, d) in p:
                    assert (i, s) in p
                    counts["failed symbol"] += 1
                    continue
                if (r, u) in m:
                    assert (i, c) in m
                    counts["failed label"] += 1
                    continue
                first.add((r, i, c, u, s))
            for r in labels:
                if (r, d) in p or (r, c) not in m:
                    continue
                s = m[r, c]
                if (i, s) not in p:
                    continue
                u = p[i, s]
                if (d, u) not in t and (r, u) not in m:
                    second.add((r, i, c, u, s))
        assert first == second
        for key in ((1, 3), (1, 0), (1, 4), (0, 4), (3, 4)):
            assert len({tuple(row[k] for k in key) for row in first}) == len(first)
        for r, i, c, u, s in first:
            assert sum(j[i, s, b] * j[r, s, b] for b in labels) == sum(
                h(b, u)*f(i, b)*h(b, c)*f(r, b) for b in labels)
        counts["two projections"] += len(first)
    counts["boards"] += 1


def main():
    rng = Random(534)
    counts = Counter()
    for n in range(3, 13):
        for _ in range(32):
            perm = list(range(n))
            rng.shuffle(perm)
            threshold = rng.randrange(2, 9)
            p = {(i, b): perm[(i+b) % n] for i, b in product(range(n), repeat=2)
                 if rng.randrange(10) < threshold}
            test(p, n, counts)
            test({(z, b): i for (i, b), z in p.items()}, n, counts)
    assert all(counts[k] > 0 for k in
               ("two projections", "failed row", "failed symbol", "failed label"))
    print(dict(counts))


if __name__ == "__main__":
    main()
