"""Integer checks for one-test-powers.md. No asymptotic statements are tested."""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import prod
from random import Random

rng = Random(1157377)
stats = Counter()


def tables(n, full=False):
    """Two-key partial matchings, including deliberate repeated outputs."""
    prev = list(range(n))
    out = {}
    for s in range(n):
        if s % 3 != 1:
            rng.shuffle(prev)
        for a, c in enumerate(prev):
            if full or rng.randrange(5):
                out[a, s] = c
    return out


def cycles(n, C, L, second):
    S = range(n)
    M = defaultdict(list)
    q = Counter((a, c) for (a, s), c in L.items() if a in C)
    Q = max(q.values(), default=1)
    for (a, s), c in L.items():
        if a in C:
            if second:
                M[a, s].append(c)
            else:
                M[a, c].append(s)
    # Generate a random partial Latin activation and a positive diagonal.
    active = {(x, s): (x+s) % n for x in S for s in S if rng.randrange(7)}
    pos = {(s, z) for (x, s), z in active.items()}
    for v in product(S, repeat=2):
        if rng.randrange(6) == 0:
            pos.add(v)
    def f(s, z):
        return 2*((s, z) in pos)-1
    u = {(a, z): rng.choice((-1, 1)) for a in C for z in S}
    v = {(c, z): rng.choice((-1, 1)) for c in S for z in S}
    w = [sum((x, s) in active for x in S) for s in S]
    d = min((w[s] for ls in M.values() for s in ls), default=0)
    pairs = list(combinations(range(6), 2))
    hits = Counter()
    total = live = 0
    for A in product(C, repeat=3):
        for B in product(S, repeat=3):
            edges = [(A[(i+j) % 3], B[i]) for i in range(3) for j in (0, 1)]
            for slots in product(*(M[e] for e in edges)):
                total += 1
                for i, j in pairs:
                    hits[i, j, slots[i], slots[j]] += 1
                for x in S:
                    if not all((x, s) in active for s in slots):
                        continue
                    live += 1
                    Z = [active[x, s] for s in slots]
                    signs = [[f(s, z) for z in Z] for s in slots]
                    bad = sum(signs[i][j] == signs[j][i] for i, j in pairs)
                    assert prod(prod(row) for row in signs) == (-1)**(15-bad)
                    if live % 19 == 1:
                        for z in Z:
                            assert prod(u[a, z]*v[c, z] for a, c in edges) == 1
                        stats["cancellation samples"] += 1
    k = len(C)
    bound = Q*k*k*n*n if second else Q*k*n**3
    assert max(hits.values(), default=0) <= bound
    assert live*n**5 >= d**6*total
    assert total*(k*n)**3 >= sum(q.values())**6
    stats["cycle tables"] += 1
    stats["cycles"] += total
    stats["prescribed slot tests"] += len(hits)
    stats["active cycles"] += live
    stats["repeated cases"] += Q > 1


def mm(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def walk(n, trial):
    S = range(n)
    LS = [tables(n, trial % 5 == 0) for _ in range(4)]
    if not trial % 3:
        LS = [LS[0]]*4
    ops = []
    inv = []
    for i, L in enumerate(LS):
        D = {(c, s): a for (a, s), c in L.items()} if i % 2 else L
        assert len(D) == len(L)
        inv.append(D)
        ops.append([[sum(D.get((a, s)) == w for s in S) for w in S] for a in S])
    B = mm(mm(ops[0], ops[1]), mm(ops[2], ops[3]))
    H = {(s, z):rng.choice((-1, 1)) for s in S for z in S}
    G = {(a, z):rng.choice((-1, 1)) for a in S for z in S}
    Y = {(j, c, z):rng.choice((-1, 1)) for j in range(2) for c in S for z in S}
    D = [z for z in S if rng.randrange(3)] or [0]
    count = [[0]*n for _ in S]
    for word in product(S, repeat=4):
        dest = set()
        for a in S:
            path = [a]
            for i, s in enumerate(word):
                val = inv[i].get((path[-1], s))
                if val is None:
                    break
                path.append(val)
            if len(path) != 5:
                continue
            b = path[-1]
            assert b not in dest
            dest.add(b)
            count[a][b] += 1
            for z in D:
                errors = 0
                for i, s in enumerate(word):
                    x, c = path[i:i+2] if not i % 2 else (path[i+1], path[i])
                    W = G[x, z]*Y[i//2, c, z]
                    h = H[s, z]
                    errors += W != h
                    assert W == h + 2*(W != h) - 4*(h == 1 and W == -1)
                assert G[a, z]*G[b, z]*prod(H[s, z] for s in word) == (-1)**errors
                stats["telescope tests"] += 1
    assert B == count
    stats["four-step tables"] += 1
    # Positive matrix clipping of each prefix in the original integer units.
    pre = ops[0]
    for i in range(4):
        if i:
            pre = mm(pre, ops[i])
        cap = rng.randrange(1, n**i+1)
        low = [[min(x, cap) for x in row] for row in pre]
        loss = sum(map(sum, pre))-sum(map(sum, low))
        for right in ops[i+1:]:
            low = mm(low, right)
        assert max(map(max, low)) <= cap*n**(3-i)
        assert 0 <= sum(map(sum, B))-sum(map(sum, low)) <= loss*n**(3-i)
        stats["prefix clipping tests"] += 1


def pack(n, trial):
    """Test the greedy count at a larger, nonzero finite radius as well."""
    S = range(n)
    A = [rng.getrandbits(n) for _ in S]
    B = [rng.choice(A) ^ (1 << rng.randrange(n)) for _ in S]
    if trial % 2:
        B = A
    def dist(x, y):
        return bin(x ^ y).count("1")
    r = trial % 4
    edges = {(a, b) for a in S for b in S if dist(A[a], B[b]) <= r}
    total = len(edges)
    classes = [set(), set()]
    budget = 0
    while edges:
        degrees = Counter((i, edge[i]) for edge in edges for i in range(2))
        (i, x), d = degrees.most_common(1)[0]
        j = 1-i
        U = {edge[j] for edge in edges if edge[i] == x}
        assert len(U) == d and not U.intersection(classes[j])
        classes[j].update(U)
        V = (A, B)[j]
        assert all(dist(V[a], V[b]) <= 2*r for a, b in combinations(U, 2))
        old = len(edges)
        edges = {edge for edge in edges if edge[j] not in U}
        assert old-len(edges) <= d*d
        budget += d*d
        stats["disjoint classes"] += 1
    assert total <= budget
    stats["packed pairs"] += total


def charges(n):
    S = range(n)
    L = {(a, b):(a+b) % n for a in S for b in S if rng.randrange(3)}
    G = {(a, z) for (a, b), z in L.items()}
    strip = {z for z in S if rng.randrange(4)}
    parts = defaultdict(list)
    for a in S:
        sig = frozenset(z for z in strip if (a, z) in G)
        if len(sig)*12 >= n:
            parts[sig].append(a)
    for sig, rows in parts.items():
        W = [(x, y, b) for x in rows for y in rows for b in S
             if L.get((x, b)) in sig and L.get((y, b)) in sig]
        assert n*len(W) >= len(rows)**2*len(sig)**2
        for x, y, b in W:
            assert (x, L[y, b]) in G and (y, L[x, b]) in G
            stats["positive charges"] += 1


for n in (2, 3):
    for trial in range(7):
        C = list(range(1+trial % n))
        L = tables(n, trial in (1, 2))
        for second in (False, True):
            cycles(n, C, L, second)
for n in (2, 3, 4, 5):
    for trial in range(10):
        walk(n, trial)
for n in (5, 9, 14, 23):
    for trial in range(45):
        pack(n, trial)
        charges(n)
for k, v in sorted(stats.items()):
    print(k, v)

