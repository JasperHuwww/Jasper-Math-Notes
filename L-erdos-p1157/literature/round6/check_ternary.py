"""Finite checks for 05-tools §3. Only the standard library is needed.

An array is indexed by (x,y,z) in lexicographic order, scaled to line sum 2.
The proof that the list is exhaustive is in the note, not assumed by the
linear algebra checks below. No numerical tolerances or random choices.
"""
from fractions import Fraction
from itertools import product

cells = tuple(product(range(3), repeat=3))
lines = tuple(
    tuple(i for i, t in enumerate(cells) if t[:j] + t[j + 1:] == uv)
    for j in range(3) for uv in product(range(3), repeat=2)
)


def rank(indices):
    rows = [[Fraction(i in line) for i in indices] for line in lines]
    r = 0
    for j in range(len(indices)):
        pivot = next((h for h in range(r, len(rows)) if rows[h][j]), None)
        if pivot is None:
            continue
        rows[pivot], rows[r] = rows[r], rows[pivot]
        v = [x / rows[r][j] for x in rows[r]]
        for h in range(r + 1, len(rows)):
            if rows[h][j]:
                rows[h] = [x - rows[h][j] * y for x, y in zip(rows[h], v)]
        r += 1
    return r


def exceptional(centre, parity):
    result = []
    for t in cells:
        a = tuple((x - y) % 3 for x, y in zip(t, centre))
        n = a.count(0)
        if n == 3:
            result.append(2)
        elif n == 2:
            result.append(0)
        elif n == 1:
            result.append(1)
        else:
            result.append(int(sum(a) % 2 == parity))
    return tuple(result)


def check():
    latin = {
        tuple(2 * int((x + b*y + c*z) % 3 == d) for x, y, z in cells)
        for b, c in product((1, -1), repeat=2) for d in range(3)
    }
    extra = {exceptional(t, p) for t in cells for p in (0, 1)}
    all_vertices = latin | extra
    assert (len(latin), len(extra), len(all_vertices)) == (12, 54, 66)
    assert rank(range(27)) == 19
    for v in all_vertices:
        assert all(sum(v[i] for i in line) == 2 for line in lines)
        support = [i for i, x in enumerate(v) if x]
        assert rank(support) == len(support)
    least = min(sum(x*y for x, y in zip(u, v)) for u in extra for v in all_vertices)
    assert least == 6
    print("12 Latin + 54 fractional, rank 19, 3564 pair tests, minimum", Fraction(least, 18**2))


if __name__ == "__main__":
    check()
