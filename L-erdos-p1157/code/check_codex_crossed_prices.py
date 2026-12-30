"""Check the subtable charges at all choices of two or three pivots."""
from itertools import product, permutations, combinations
from collections import Counter

triples = [(r, c, (r+c) % 3) for r in range(3) for c in range(3)]
slots = []
for ax in range(3):
    left, right = (ax+1) % 3, (ax+2) % 3
    d = {(u[left], u[right]): i for i, u in enumerate(triples)}
    matches = [(i, j, d[a[left], b[right]], d[b[left], a[right]])
               for (i, a), (j, b) in permutations(enumerate(triples), 2)
               if a[ax] == b[ax]]
    assert len(matches) == 18
    slots.append(matches)


def prices(bits, matches):
    xy = Counter()
    for i, j, l, r in matches:
        if bits[i] and bits[j] and bits[l]+bits[r] != 1:
            return None
        xy[bits[i]+bits[j], bits[l]] += 1
    return (2*xy[0, 0]+5*xy[1, 0]+xy[1, 1], 3*xy[0, 0]+5*xy[0, 1])


if __name__ == '__main__':
    hist = Counter()
    for bits in product(range(2), repeat=9):
        scores = [prices(bits, matches) for matches in slots]
        for j in (2, 3):
            for axes in combinations(range(3), j):
                if any(scores[i] is None for i in axes):
                    continue
                hist[j, sum(bits)] += 1
                for i in axes:
                    assert scores[i][j-2] >= (36 if j == 2 else 30)
    assert sum(hist[j, i] for j in [3] for i in range(10)) == 40
    print(hist)
