"""Signed order construction and finite estimates for matching-shadow.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random

from check_codex_extreme_rectangles import bits, orders, size


def unsigned(m, rng):
    n = size(m)
    full = (1 << m)-1
    for before in range(full+1):
        count, rem = divmod(n, (m+1)*comb(m, len(list(bits(before)))))
        assert rem == 0
        left = orders(before, count)
        right = orders(full ^ before, count)
        rng.shuffle(right)
        for a, b in zip(left, right):
            ranks = [0]*(m+1)
            for k, item in enumerate(a+[0]+b):
                ranks[item.bit_length()] = k+1
            yield ranks


def make(m, rng):
    ports = defaultdict(list)
    states = []
    for ranks in unsigned(m, rng):
        for signs in product([-1, 1], repeat=m+1):
            s = signs[0]*ranks[0]
            t = [d*a*b for a, b in zip(ranks[1:], signs[1:]) for d in (1, -1)]
            active = sum(1 << i for i in range(2*m) if s+t[i] > 0)
            for label in bits(active):
                i = label.bit_length()-1
                u = t[i]
                wanted = sum(1 << j for j in range(2*m)
                             if i//2 != j//2 and u > t[j])
                wanted |= label
                if u > s:
                    wanted |= 1 << (i ^ 1)
                ports[active, i, wanted].append(len(states))
            states.append(active)
    n = len(states)
    assert n == size(m) << (m+1)
    expected = Counter({k: n//(2*m+2) for k in range(2*m+1)})
    expected[m] *= 2
    assert Counter(sum(1 for _ in bits(b)) for b in states) == expected
    rows = [{} for _ in states]
    for (a, i, b), xs in ports.items():
        zs = ports[b, i, a].copy()
        assert len(xs) == len(zs)
        rng.shuffle(zs)
        for x, z in zip(xs, zs):
            assert i not in rows[x]
            rows[x][i] = z
    return rows


def inspect(rows, m):
    # Recover all colours and adjacency from the table alone.
    n = len(rows)
    inv = [{} for _ in rows]
    for x, row in enumerate(rows):
        assert len(set(row.values())) == len(row)
        for i, z in row.items():
            assert i not in inv[z]
            inv[z][i] = x
    assert sum(map(len, rows)) == m*n
    tests = paths = 0
    for table, opposite in ((rows, inv), (inv, rows)):
        for row in table:
            for i, j in combinations(row, 2):
                ni, nj = opposite[row[i]], opposite[row[j]]
                count = int(i in nj)+int(j in ni)
                assert count == int((i ^ 1) != j)
                if i in nj:
                    assert len(ni) < len(nj)
                if j in ni:
                    assert len(nj) < len(ni)
                tests += 1
        # A three-edge path using just one pair of mates is forbidden.
        for x, row in enumerate(table):
            for i, z in row.items():
                j = i ^ 1
                assert not (j in row and j in opposite[z])
                paths += 1
    # Direct column-pivot search, with no comparison of degrees.
    for x, row in enumerate(rows):
        for i, z in row.items():
            for j, zz in row.items():
                if i != j and i in inv[zz]:
                    xx = inv[zz][i]
                    assert z not in rows[xx].values()
                    tests += 1
    return tests, paths


def tiny_exhaust(rows, m):
    n = len(rows)
    blocks = [(1 << x) | (1 << (n+z)) | (1 << (2*n+i))
              for x, row in enumerate(rows) for i, z in row.items()]
    for i in range(m):
        blocks.append((3 << (2*n+2*i)) | (1 << (2*n+2*m+i)))
    def count(mask):
        return bin(mask).count("1")
    assert all(count(a & b) <= 1 for a, b in combinations(blocks, 2))
    for a, b, c in combinations(blocks, 3):
        if count(a | b | c) <= 7:
            for d in blocks:
                if d not in (a, b, c):
                    assert count(a | b | c | d) > 7


def scalars():
    eps = Q(1, 256)
    tau = Q(1, 10**6)
    assert 18**2 < 3*14**2  # 2 + 4*(2+sqrt(3)) < 10*sqrt(3)
    assert 4*6 < 25
    assert 1-Q(51, 100)**2-60000*tau**2 >= Q(73, 100)+tau
    assert 2*(Q(5, 12)-7*tau)-(Q(2, 3)+4*tau) == Q(1, 6)-18*tau
    assert (1+1/eps)*(4*eps**2+19*tau) < Q(21, 1000)
    assert Q(73, 100)-Q(42, 1000) > (2+2*tau)/3
    for j in range(-1024, 1025):
        d = Q(j, 1024)
        phi = max(0, d)+max(0, eps-abs(d))
        for bit in (0, 1):
            assert phi-bit*d >= eps*(bit != int(d > 0))


def main():
    scalars()
    rng = Random(702)
    tests = paths = cells = 0
    for m in range(1, 6):
        rows = make(m, rng)
        a, b = inspect(rows, m)
        if m <= 2:
            tiny_exhaust(rows, m)
        tests += a
        paths += b
        cells += len(rows)*m
        print(m, len(rows), "states per side")
    print(cells, "entries,", tests, "pivot tests,", paths, "mate checks passed")


if __name__ == "__main__":
    main()
