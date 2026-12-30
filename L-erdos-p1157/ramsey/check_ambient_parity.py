"""Independent finite tests for ambient-parity. All arithmetic is binary or integral."""
from collections import Counter
from itertools import combinations, product
from random import Random

AXES = (0, 1, 2)


def cells(M):
    return [(x, y, x ^ y) for x, y in product(range(M), repeat=2)]


def visible(t, M):
    q = 0
    for A in range(M):
        a = [min(x, x ^ A) for x in t]
        if len(set(a)) == 3:
            q |= (sum(x > y for x, y in combinations(a, 2)) % 2) << A
    return q


def test_swaps():
    good = ties = 0
    for m in range(1, 7):
        M = 1 << m
        shifts = {t: visible(t, M) for t in cells(M)}
        for t, q in shifts.items():
            assert all((q >> x) & 1 == 0 for x in t)
            for k in AXES:
                i, j = [d for d in AXES if d != k]
                for z in range(M):
                    t2 = list(t)
                    t2[i], t2[j] = z, z ^ t[k]
                    A = t[i] ^ t2[j]
                    assert A == t[j] ^ t2[i]
                    change = ((q ^ shifts[tuple(t2)]) >> A) & 1
                    if 0 in t or A in t:
                        assert not change
                        ties += 1
                    else:
                        assert change
                        good += 1
    print("base swaps", good, "ties", ties)


def table(M, S):
    # With no auxiliary coordinates, check the entire Latin table.
    q = {t: visible(t, M) for t in cells(M)}
    B = 1 << M
    n = M*B
    rows = [[[None]*n for _ in range(n)] for _ in AXES]
    signs = {}
    for x, y, z in cells(M):
        for u, v in product(range(B), repeat=2):
            s = (int(0 in S)*(u >> x) ^ int(1 in S)*(v >> y)
                 ^ int(2 in S)*((u ^ v) >> z)) & 1
            w = u ^ v ^ (q[x, y, z] if s else 0)
            a = (x*B+u, y*B+v, z*B+w)
            signs[a] = s
            for k in AXES:
                i, j = [d for d in AXES if d != k]
                assert rows[k][a[i]][a[j]] is None
                rows[k][a[i]][a[j]] = a[k]
    assert len(signs) == n*n
    assert 2*sum(signs.values()) == n*n - (B*B if len(S) == 3 else 0)
    agree = tested = 0
    for k in S:
        i, j = [d for d in AXES if d != k]
        for c in range(n):
            pos = [a for a in signs if a[k] == c and signs[a]]
            for a, b in product(pos, repeat=2):
                out = []
                for A, B1 in [(a, b), (b, a)]:
                    d = list(A)
                    d[j] = B1[j]
                    d[k] = rows[k][d[i]][d[j]]
                    out.append(signs[tuple(d)])
                tested += 1
                A = (a[i] ^ b[j]) // B
                same = out[0] == out[1]
                assert same == any(x//B in (0, A) for x in a)
                agree += same
    return (3*n*n, tested, agree)


def rank(vec):
    d = {}
    for w in vec:
        while w:
            j = w.bit_length()
            if j not in d:
                d[j] = w
                break
            w ^= d[j]
    return len(d)


def diagrams():
    K4 = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]
    prism = [[((k+1) % 3, (k+2) % 3), (3+(k+1) % 3, 3+(k+2) % 3),
              (k, 3+k)] for k in AXES]
    cube = [[(x, x ^ (1 << k)) for x in range(8) if not ((x >> k) & 1)]
            for k in AXES]
    return K4, prism, cube


def test_diagram(G, wanted):
    edges = [e for matching in G for e in matching]
    l, a = 2*len(G[0]), len(edges)
    rows = [sum(1 << i for i, e in enumerate(edges) if v in e) for v in range(l)]
    flows = [f for f in range(1 << a) if all(bin(row & f).count("1") % 2 == 0 for row in rows)]
    assert len(flows) == 2**(a-l+1)
    for i, j in combinations(range(a), 2):
        C = Counter((f >> i & 1, f >> j & 1) for f in flows)
        assert len(C) == 4 and len(set(C.values())) == 1
    for k in (1, 2, 3):
        for S in combinations(AXES, k):
            # For distinct base indices the sign bits use separate flows.
            # Enumerate their incidence equations instead of using component counts.
            mask = sum(1 << j for j in range(a) if j//len(G[0]) in S)
            valid = sum(f & mask == f for f in flows)
            assert valid*wanted[k-1] == (1 << (k*len(G[0])))
    print("diagram", l, "flows", len(flows), "denominators", wanted)


def test_keys():
    rnd = Random(210)
    tests = 0
    for m in range(1, 7):
        for r in range(1, min(5, 2*m+1)):
            mon = [sum(1 << j for j in I) for s in range(r) for I in combinations(range(2*m), s)]
            for _ in range(50):
                words = rnd.sample(range(1 << (2*m)), r)
                images = [sum((int(w & z == z) << i) for i, z in enumerate(mon)) for w in words]
                assert rank(images) == r
                tests += 1
    print("key tests", tests)


if __name__ == "__main__":
    test_swaps()
    nums = [table(M, S) for M in (2, 4) for k in (1, 2, 3) for S in combinations(AXES, k)]
    print("actual projections, marked ordered tests, ties", tuple(map(sum, zip(*nums))))
    for graph, den in zip(diagrams(), [(4, 8, 8), (8, 32, 32), (16, 64, 128)]):
        test_diagram(graph, den)
    test_keys()
