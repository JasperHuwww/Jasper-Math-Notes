"""Conditional templates on old labels. All counts use exact denominators."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial
from random import Random

rng = Random(1203)
counts = Counter()


def templates(h):
    # A proper two-transitive law at prime h: affine maps of the line.
    small = [tuple((a*i+b) % h for i in range(h))
             for a in range(1, h) for b in range(h)]
    big = range(2*h)
    pairs = list(permutations(big, 2))
    ans = {p: Counter() for p in pairs}
    subsets = list(combinations(big, h))
    for J in subsets:
        old = [i for i in J if i < h]
        fresh = [i for i in J if i >= h]
        avail = [i for i in range(h) if i not in old]
        for x, y in pairs:
            xs = [x, y]
            inside = [i for i in xs if i in fresh]
            outside = [i for i in xs if i not in J]
            seen = set()
            for u in permutations(avail, len(inside)):
                data = dict(zip(inside, u))
                pre = tuple(data.get(i, i) for i in xs if i in J)
                assert len(set(pre)) == len(pre)
                # By ordered-pair uniformity the same image counts hold
                # at every preimage pair. Check this directly before sharing.
                law = Counter(tuple(pi[i] for i in pre) for pi in small)
                if seen:
                    assert law == seen
                seen = law
            for outputs, multiplicity in seen.items():
                for v in permutations(range(h, 2*h), len(outside)):
                    image = dict(zip(outside, v))
                    image.update(zip([i for i in xs if i in J], outputs))
                    ans[x, y][image[x], image[y]] += multiplicity*factorial(h-len(outside))
                    counts["pair_terms"] += 1
    for q in ans.values():
        assert len(q) == len(pairs)
        assert set(q.values()) == {len(subsets)*len(small)*factorial(h)//len(pairs)}
        counts["pair_laws"] += 1


def word_check(h, masks):
    # Order-two quotient. Opposite corners have the same quotient label.
    cells = list(product(range(2), repeat=2))
    small = {e: rng.sample(range(h), h) for e in cells}
    entries = {}
    for e in cells:
        for i, j in product(range(h), repeat=2):
            if masks and rng.randrange(5) == 0:
                continue
            a = (i+j) % h
            entries[e, i, j] = a, small[e][a], (small[e][a]+sum(e)+j) % 3
    # Conditional on all shuffles, enumerate actual records and the
    # retention counts by lists of old preimages. The pair of crossed
    # quotient pivots coincide, with equal physical tags allowed too.
    sub = Counter(tuple(i for i in J if i < h)
                  for J in combinations(range(2*h), h))
    z = sum(sub.values())
    original = Counter()
    retained = Counter()
    records = []
    for u, w, v, t in product(range(h), repeat=4):
        keys = [((0, 0), u, v), ((1, 1), w, t),
                ((0, 1), u, t), ((1, 0), w, v)]
        if any(key not in entries for key in keys):
            continue
        data = [entries[key] for key in keys]
        if data[0][1] != data[1][1]:
            continue
        colours = tuple(d[2] for d in data)
        pre = tuple(d[0] for d in data)
        records.append((pre, colours))
        original[colours] += 1
        counts["equal" if data[2][1] == data[3][1] else "split"] += 1
    for (a, b, c, d) in product(sub, repeat=4):
        coeff = sub[a]*sub[b]*sub[c]*sub[d]
        for (x, y, w, t), colours in records:
            if x in a and y in b and w in c and t in d:
                retained[colours] += coeff
        counts["templates"] += 1
    for word, value in original.items():
        assert 128*retained[word] == 8*z**4*value
        counts["words"] += 1
    for i in range(h):
        assert 8*sum(v for q, v in sub.items() if i in q) == 4*z


def tag_check(h):
    pts = list(product(range(h), repeat=3))
    tests = [{v: rng.randrange(4) for v in pts} for _ in range(4)]
    def total(sz):
        result = Counter()
        for u, w, v, t, a, b, c in product(range(sz), repeat=7):
            args = [(u, v, a), (w, t, a), (u, t, b), (w, v, c)]
            values = tuple(g.get(s, -1) for g, s in zip(tests, args))
            if -1 not in values:
                result[values] += 1
            counts["model"] += 1
        return result
    assert total(h) == total(2*h)


if __name__ == "__main__":
    for h in (2, 3, 5):
        templates(h)
    for h in (2, 3):
        for _ in range(4):
            for sparse in (True, False):
                word_check(h, sparse)
        tag_check(h)
    print(dict(counts))
