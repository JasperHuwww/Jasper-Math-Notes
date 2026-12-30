"""Exact integer checks for matching-scales. Normalized powers for Walsh SVDs."""
from itertools import product, permutations
from random import Random


def sign(a, b):
    return 1-2*(bin(a & b).count("1") % 2)


def make_bands(n, rng):
    # The unnormalized matrix is a sum of orthogonal sign outer products.
    left, right = list(range(n)), list(range(n))
    rng.shuffle(left)
    rng.shuffle(right)
    coefs = sorted([rng.randrange(10) for _ in left], reverse=True)
    orientation = [rng.choice((-1, 1)) for _ in left]
    mat = [[0]*n for _ in left]
    bands = []
    for r in range(n):
        if not (r & (r+1)):
            bands.append([[0]*n for _ in left])
        for x, s in product(left, repeat=2):
            v = coefs[r]*orientation[r]*sign(x, left[r])*sign(s, right[r])
            bands[-1][x][s] += v
            mat[x][s] += v
    for s in left:
        assert sum(row[s]**2 for row in mat) == n*sum(c*c for c in coefs)
    out = []
    for i, block in enumerate(bands):
        k = 1 << i
        q = coefs[k-1:2*k-1]
        norms = [sum(row[s]**2 for row in block) for s in left]
        assert all(w == n*sum(c*c for c in q) for w in norms)
        out.append((block, len(q), q[0], norms))
    assert sum((1 << i)*a[2]**2 for i, a in enumerate(out)) <= 3*sum(c*c for c in coefs)
    return out


def tests():
    rng = Random(741260)
    nb = sums = strict = slice_count = 0
    for n in (2, 4, 8, 16):
        for trial in range(10):
            nb += 1
            X, Z, Y = (make_bands(n, rng) for _ in range(3))
            edges = [(p, (p+b) % n, b, rng.choice((-1, 1)))
                     for p, b in product(range(n), repeat=2) if rng.randrange(3)]
            for bands in product(X, Z, Y):
                m = [a[0] for a in bands]
                T = [sum(u*m[0][p][s]*m[1][z][s]*m[2][b][s]
                         for p, z, b, u in edges) for s in range(n)]
                for a, b, c in permutations(range(3)):
                    subset = [s for s in range(n) if rng.randrange(3)]
                    num = sum(T[s] for s in subset)
                    rank = bands[a][1]
                    op = bands[b][2]
                    h = sum(bands[a][3][s]*bands[c][3][s] for s in subset)
                    # T has denominator n^3. h is the right column-pair
                    # mean with denominator n^3 as well.
                    assert num**2 <= rank*op**2*h*n**3
                    sums += 1
                    strict += int(num != 0)
                    slice_count += len(subset)
    print("Boards, norm tests, nonzero tests, column terms:",
          nb, sums, strict, slice_count)


def quantiles():
    # Masses in integer units. Test interval selection and full dyadic gaps.
    rng = Random(741261)
    runs = intervals = cuts = 0
    for trial in range(2000):
        runs += 1
        size = rng.randrange(40, 200)
        # Sorted dyadic block heights, times the common denominator 2^size.
        energy = [rng.randrange(10) if rng.randrange(5) else rng.randrange(50)
                  for _ in range(size)]
        for i in range(1, size):
            energy[i] = min(energy[i], 2*energy[i-1])
        quant = 1 + sum(energy)//rng.randrange(2, 16)
        m = [-1]
        seen = 0
        for i, v in enumerate(energy):
            if (seen+v)//quant > seen//quant:
                m.append(i)
            seen += v
        m.append(size)
        assert len(m)-2 <= seen//quant
        for lo, hi in zip(m, m[1:]):
            intervals += 1
            assert sum(energy[lo+1:hi]) <= quant
            if hi-lo < 11:
                continue
            start = min(range(lo+1, lo+5), key=energy.__getitem__)
            stop = min(range(hi-4, hi), key=energy.__getitem__)
            for i in start, stop:
                assert energy[i]*4 <= quant
                if i+1 < size:
                    assert energy[i+1] <= 2*energy[i]
                cuts += 1
            for j in range(lo+5, hi-4):
                assert start < j <= stop
    print("Partitions, unmarked intervals, boundary checks:", runs, intervals, cuts)


if __name__ == "__main__":
    tests()
    quantiles()
