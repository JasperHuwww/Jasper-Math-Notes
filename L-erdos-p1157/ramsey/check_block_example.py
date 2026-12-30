"""Independent finite checks of the combinatorial model in averaged-powers §6."""
from collections import Counter
from itertools import product
from random import Random

counts = Counter()
rng = Random(1157386)


def field(d, poly):
    V = 2**d
    allv = range(V)

    def mul(x, y):
        t = 0
        while y:
            if y % 2:
                t ^= x
            x *= 2
            if x >= V:
                x ^= poly
            y //= 2
        return t
    U = [[mul(x, y) for y in allv] for x in allv]
    assert all(len(set(row)) == V for row in U[1:])
    inv = [0]+[row.index(1) for row in U[1:]]
    sq = [U[x][x] for x in allv]
    root = [sq.index(x) for x in allv]
    trace = []
    for x in allv:
        a, t = x, 0
        for _ in range(d):
            t ^= a
            a = sq[a]
        assert a == x and t in (0, 1)
        trace.append(t)
    assert sum(trace) == V//2
    return U, inv, sq, root, trace


def sign_tests(d, poly):
    U, inv, sq, root, tr = field(d, poly)
    V = len(U)
    S = range(1, V)
    # Construct the three projections independently by enumerating the square.
    P = {(U[b][z], b):z for b, z in product(S, repeat=2) if not tr[U[U[b][z]][z]]}
    Z = {(b, z):x for (x, b), z in P.items()}
    G = {(x, z) for (x, b), z in P.items()}
    assert len(P) == len(Z) == len(G)
    for r, s in product(S, repeat=2):
        assert ((r, s) in P) == (not tr[U[r][inv[root[s]]]])
        assert ((r, s) in Z) == (not tr[U[root[r]][s]])
        assert ((r, s) in G) == (not tr[U[r][s]])
        counts["projection triples"] += 1
    for b in rng.sample(list(S), min(7, V-1)):
        line = [z for z in S if (b, z) in Z]
        for z, w in product(line, repeat=2):
            assert ((Z[b, z], w) in G) == ((Z[b, w], z) in G)
            counts["equal angle pairs"] += 1
    for D in S:
        if tr[D]:
            continue
        div = inv[D]
        mult = [1, D, div, sq[div], U[sq[div]][div]]
        span = {0}
        for z in mult:
            span |= {w ^ z for w in span}
        rows = [a for a in S if tr[a] and all(not tr[U[a][z]] for z in mult[1:])]
        if len(span) == 32:
            assert len(rows)*32 == V
            counts["independent trace systems"] += 1
        for A in rows:
            for b in rng.sample(list(S), min(4, V-1)):
                s = U[sq[D]][b]
                a = U[A][root[b]]
                c = U[a ^ root[s]][inv[b]]
                assert (a, b) not in P and (a, c) not in G and (b, c) not in Z
                t = P[a, s]
                x = Z[b, t]
                assert (s, c) in Z and (x, s) in P
                assert (P[x, s] == c) == ((A ^ D) == U[A][sq[sq[div]]])
                counts["hole and domain tests"] += 1
                counts["nonclosing records"] += P[x, s] != c
                for z in S:
                    if (b, z) in Z:
                        W = ((a, z) in G) == ((Z[b, z], c) in G)
                        assert W == ((s, z) in Z)
                        counts["exact W tests"] += 1


def block_test():
    # Keep only nonzero residues here. The other incidences are tested separately.
    k, V, m = 2, 4, 8
    R = k*m
    n = R*V
    U, inv, sq, root, tr = field(2, 0b111)
    joint = set()
    left = set()
    right = set()
    common = Counter()
    for b in range(n):
        base, idx = divmod(b, R)
        clusters = {}
        for j in range(k):
            group = list(range(j*m, (j+1)*m))
            rng.shuffle(group)
            for i in range(0, m, k):
                block = group[i:i+k]
                for pos, x in enumerate(block):
                    clusters[x] = (block, pos)
                    for y in block:
                        common[x, y] += 1
        maps = [rng.sample(range(R), R) for _ in range(V)]
        for a in range(n):
            residue, x = divmod(a, R)
            block, pos = clusters[x]
            images = Counter()
            for s in range(n):
                s0, r = divmod(s, R)
                value = residue ^ root[s0]
                out = U[value][inv[base]] if base else value
                c = out*R + maps[out][block[(pos+r) % k]]
                images[c] += 1
                if not (base and residue and s0 and value):
                    continue
                assert value == U[base][c//R]
                if (a, c, s) in joint:
                    continue
                joint.add((a, c, s))
                assert (a, b, s) not in left and (c, b, s) not in right
                left.add((a, b, s))
                right.add((c, b, s))
            assert len(images) == k*V and set(images.values()) == {m}
            counts["block row profiles"] += 1
    assert len(left) == len(joint) == len(right)
    counts["three-key survivors"] += len(joint)
    # Density times n equals m times the number of common blocks.
    assert all(sum(m*common[i, j] for j in range(R)) == n*R for i in range(R))
    excess = sum(max(0, m*common[i, j]-k*n) for i in range(R) for j in range(R) if i != j)
    assert V*excess**2 <= (n*R**2)**2
    counts["block projection cells"] += R**2


for d, poly in ((6, 0b1000011), (7, 0b10000011), (8, 0b100011101)):
    sign_tests(d, poly)
block_test()
for k, n in sorted(counts.items()):
    print(k, n)

