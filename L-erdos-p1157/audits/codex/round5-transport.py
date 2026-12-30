"""Check the real-part argument with exact integer sums, in both orientations."""
from itertools import product, permutations
from random import Random


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def check(name, table, count, exact):
    n = len(table)
    idx = range(n)
    cells = list(product(idx, repeat=2))
    assert all(sorted(row) == list(idx) for row in table)
    assert all(sorted(col) == list(idx) for col in zip(*table))
    match = [tuple(row.index(s) for row in table) for s in idx]
    inv = list(map(inverse, match))
    dist = minimum = 0
    for s, b in cells:
        hits = [0]*n
        for x in idx:
            z = match[s][inv[b][match[s][x]]]
            hits[table[x][z]] += 1
        dist += n*n - sum(h*h for h in hits)
        minimum += n*(n-max(hits))
    assert (dist == 0) == exact
    assert minimum <= dist <= 2*minimum

    for rev in (False, True):
        rng = Random(n + 50*rev)
        grid = table if rev else list(zip(*table))
        p = match if rev else inv
        pull = inv if rev else match
        push = match if rev else inv
        # Rows contain pullbacks. U_a U_b^* thus evaluates at P_b^{-1} P_a.
        blocks = []
        for s, i, j in product(idx, repeat=3):
            left = tuple(push[s][pull[grid[i][p[s][j]]][t]] for t in idx)
            right = tuple(push[grid[j][p[s][i]]][pull[s][t]] for t in idx)
            blocks.append((s, i, j, left, right, sum(x != y for x, y in zip(left, right))))
        assert sum(t[-1] for t in blocks) == dist
        for trial in range(count):
            word = trial if n == 3 else rng.getrandbits(n*n)
            f = [[2*((word >> (n*i+y)) & 1)-1 for y in idx] for i in idx]
            a = [[rng.choice((-1, 1)) for t in idx] for i in idx]
            dd = dt = dr = 0
            for y, t in cells:
                v = [a[i][push[grid[i][y]][t]] for i in idx]
                d = sum(f[i][y]*v[i] for i in idx)
                dd += d*d
                dt += d*sum(v)
                dr += d*sum(v[i] for i in idx if f[i][y] == 1)
            active = flips = error = carried = full = 0
            for s, i, j, left, right, hamming in blocks:
                sign = f[i][p[s][i]]
                l = sum(a[i][t]*a[j][left[t]] for t in idx)
                r = sum(a[i][t]*a[j][right[t]] for t in idx)
                full += sign*r
                carried += sign*l
                if sign == f[j][p[s][j]] == 1:
                    active += f[i][p[s][j]]*l
                    flips += n*abs(f[i][p[s][j]] + f[j][p[s][i]])
                    error += hamming
            assert dd == 2*dr-dt
            assert dt == full
            assert abs(dt-carried) <= 2*dist
            assert 2*abs(active) <= flips + 2*error
            assert dd <= 2*abs(dr-2*active) + abs(carried) + 2*flips + 4*error + 2*dist
    print(name, "two orientations, tests", 2*count, "Hamming disagreements", dist, "/", n**4)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check("C3", [[(i+j) % 3 for j in range(3)] for i in range(3)], 512, True)
    group = list(permutations(range(3)))
    check("S3", [[group.index(tuple(x[j] for j in y)) for y in group] for x in group], 96, True)
    check("projective 7", [[(x if x == y else x ^ y)-1 for y in range(1, 8)]
                           for x in range(1, 8)], 96, False)
    trade = [[(i+j) % 6 for j in range(6)] for i in range(6)]
    for i, j in product((0, 3), repeat=2):
        trade[i][j] = (trade[i][j]+3) % 6
    check("traded C6", trade, 96, False)
