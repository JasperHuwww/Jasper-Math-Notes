"""Finite checks for flexible-layers, missing-triples and five-seven."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

stats = Counter()
rng = Random(534372)
steps = ({0, 1, 3}, {0, 4}, {1, 3, 4})
D = {0, 1, 3, 4}
assert all((a + b - 2*c) % 9 or a == b == c for a, b, c in product(D, repeat=3))
assert not set.intersection(*steps)
for path in product(range(3), repeat=4):
    if any(x == y for x, y in zip(path, path[1:])):
        continue
    coeff = tuple(y-x for x, y in zip(path, path[1:]))
    if path[0] == path[3]:
        for rule in permutations(steps):
            assert all(sum(x*y for x, y in zip(coeff, d)) % 9 for d in product(*rule))
            stats["excluded same-axis paths"] += 1
        continue
    for rule in permutations(steps):
        if len({sum(x*y for x, y in zip(coeff, d)) % 9 for d in product(*rule)}) == 9:
            break
    else:
        raise AssertionError(path)
    for a, b in product(range(9), repeat=2):
        assert any((a + sum(x*y for x, y in zip(coeff, d))) % 9 == b for d in product(*rule))
        stats["three-slot digit routes"] += 1


def shape(cube, split):
    edges = ([(i, i ^ j) for i in range(8) for j in (1, 2, 4) if i < (i ^ j)]
             if cube else [(i, j) for i in range(3) for j in range(3, 6)])
    puncture = [] if split else [0]
    slots = [i for i in range(8 if cube else 6) if i not in puncture]
    shared = [e for e in edges if not set(e).intersection(puncture)]
    if split:
        shared.pop(0)
    uses = [{e for e in shared if i in e} for i in slots]
    powers = {}
    for mask in range(1, 2**len(shared)):
        chosen = {e for i, e in enumerate(shared) if mask & (1 << i)}
        a = len(chosen)-sum(u <= chosen for u in uses)
        assert a > 0
        for i, u in enumerate(uses):
            if u <= chosen:
                powers[i] = min(powers.get(i, 1000), a)
        stats["nonempty variable sets"] += 1
    d = len(shared)-len(slots)
    assert d == 1+int(cube)+int(split)
    assert all(powers[i] == min(d, len(u)-1) for i, u in enumerate(uses))


for cube, split in product((False, True), repeat=2):
    shape(cube, split)


def punctured_grids(T):
    X = {(y, z): x for x, y, z in T}
    Y = {(x, z): y for x, y, z in T}
    Z = {(x, y): z for x, y, z in T}
    assert len(X) == len(Y) == len(Z) == len(T)
    W = Counter()
    central = defaultdict(set)
    refined = [Counter() for _ in range(3)]
    for E, F in product(T, repeat=2):
        a, b, c = E
        d, e, f = F
        if not ((b, f) in X and (d, c) in Y and (a, e) in Z):
            continue
        q = X[b, f], Y[d, c], Z[a, e]
        W[q] += 1
        for i in range(3):
            refined[i][q, E[i]] += 1
        if q not in T:
            assert all(len(set(vals)) == 3 for vals in zip(E, F, q))
            assert E not in central[q]
            central[q].add(E)
        stats["grid certificates with repetitions"] += 1
    return W, central, refined


def pages(T):
    X = {(p, w): s for s, p, w in T}
    words = defaultdict(list)
    for b, l, t in T:
        for p in (u for u, tt in X if tt == t):
            for w in (v for ll, v in X if ll == l):
                words[X[p, t], b, X[l, w]].append((p, w, t, l))
    return words


def square_norm(C):
    return sum(k*k for k in C.values())


def inspect(T, n):
    G = Counter()
    L = {j: Counter() for j in (3, 5, 6, 7)}
    X = {(p, w): s for s, p, w in T}
    Y = {(s, w): p for s, p, w in T}
    Z = {(s, p): w for s, p, w in T}
    W, Dq, R = punctured_grids(T)
    cube_count = 0
    face_count, diag = 0, 0
    conflicts = 0
    endings = Counter()
    Lroot = {j: Counter() for j in (1, 2, 4)}
    total, with_pair = 0, 0
    for (a, b, c), page in pages(T).items():
        originals = [(X[p, w], p, w, t, l) for p, w, t, l in page if (p, w) in X]
        by_word = Counter(v[0] for v in originals)
        cube_count += square_norm(by_word)
        total += len(page)*len(originals)
        with_pair += len(originals)**2
        for (x, p, w, t, l), (y, z, u, v) in product(originals, page):
            q = x, y, z
            G[q] += 1
            diag += int(q in T)
            full_shadow = ((y, z) in X and (x, z) in Y and (x, y) in Z)
            slots = [q, (x, p, w), (a, y, u), (a, p, t), (c, v, z),
                     (c, l, w), (b, v, u), (b, l, t)]
            # Bit 1 is X, bit 2 is Y, bit 4 is Z.
            for j in L:
                L[j][q, slots[j]] += 1
            for j in Lroot:
                Lroot[j][q, slots[j]] += 1
            if (y,z) in X:
                endings[q] += 1
            if q not in T:
                clashes = {j for j in range(1, 8) if slots[j] in Dq[q]}
                assert clashes <= set(L)
                conflicts += len(clashes)
                if len({x, a, b, c}) == len({p, l, y, v}) == len({z, w, t, u}) == 4:
                    if full_shadow:
                        owners = [(X[y, z], y, z), (x, Y[x, z], z), (x, y, Z[x, y])]
                        assert all(len(set(slots[1:]+[E])) == 8 for E in owners)
                        assert not Dq[q].intersection(owners)
                        stats["three shadow pairs, injective"] += 1
                    if Dq[q] and not clashes:
                        stats["self deletion survivors"] += 1
        for x in by_word:
            for y, z, u, v in page:
                if ((y, z) in X and (x, z) in Y and (x, y) in Z):
                    face_count += 1
    assert cube_count == diag
    assert total == sum(G.values()) and with_pair == sum(endings.values())
    for j in Lroot:
        assert square_norm(Lroot[j]) <= n*n*cube_count
    for q in product(range(n), repeat=3):
        if q in T:
            continue
        x,y,z = q
        tip = X.get((y,z)), Y.get((x,z)), Z.get((x,y))
        for E in Dq[q]:
            assert all(a != b for a,b in zip(E,tip))
            stats["tip avoidance"] += 1
        if None not in tip[1:]:
            p,w = tip[1:]
            back = (x,p,w)
            assert back not in T and Y[x,w] == y and Z[x,p] == z
            assert not any(b == y or c == z for a,b,c in Dq[back])
            if (p,w) in X:
                owner = (X[p,w],p,w)
                assert owner not in Dq[back] and owner not in Dq[q]
            stats["angle turns"] += 1
    assert face_count >= sum(len({X[p,w] for p,w,t,l in page if (p,w) in X})
                             for page in pages(T).values())
    assert square_norm(G) <= n**3*cube_count
    assert square_norm(W) <= n*cube_count
    assert max(map(square_norm, R)) <= cube_count
    for j in (3, 5, 6):
        assert square_norm(L[j]) <= n*cube_count
    assert square_norm(L[7])**2 <= n**7*cube_count
    assert conflicts == sum(k for C in L.values() for (q, E), k in C.items()
                            if E in Dq.get(q, ()))
    stats["seven certificates with repetitions"] += sum(G.values())
    stats["same-target slot conflicts"] += conflicts
    stats["tables"] += 1


def example():
    # A missing triangle with three actual owners, a grid and a cube.
    T = {(0, 0, 1), (0, 1, 0), (1, 0, 0),
         (2, 2, 2), (3, 3, 3), (0, 2, 3), (3, 0, 2), (2, 3, 0),
         (0, 4, 4), (4, 0, 5), (4, 4, 6), (5, 5, 0),
         (5, 6, 4), (6, 5, 5), (6, 6, 6)}
    for quad in combinations(T, 4):
        assert sum(len(set(v)) for v in zip(*quad)) >= 8
    q = (0, 0, 0)
    W, Dq, _ = punctured_grids(T)
    assert W[q] == 1
    B = T-Dq[q]
    assert not punctured_grids(B)[0][q]
    inspect(T, 7)
    inspect(B, 7)


example()


def turn_example():
    q, back = (0,0,0), (0,1,1)
    H = {(0,4,4),(4,0,5),(4,4,6),(5,5,0),(5,6,4),(6,5,5),(6,6,6),
         (0,0,1),(0,1,0),(1,1,1)}
    for quad in combinations(H, 4):
        assert sum(len(set(v)) for v in zip(*quad)) >= 8
    for extra in [set(), {(1,1,1)}]:
        T = H-extra
        W = punctured_grids(T)[0]
        counts = Counter()
        for d, group in pages(T).items():
            X = {(p,w):s for s,p,w in T}
            for (p,w,t,l), (y,z,u,v) in product(group, repeat=2):
                if (p,w) in X:
                    counts[X[p,w],y,z] += 1
        assert counts[q] and not counts[back] and not W[q] and not W[back]
        stats["angle boundaries"] += 1


turn_example()
for n in range(2, 9):
    F = {(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)}
    inspect(F, n)
    if n in [2, 4, 8]:
        inspect({(x,y,x ^ y) for x,y,z in F}, n)
    for i in range(7):
        inspect({e for e in F if rng.randrange(10) < 3+i}, n)
        if n in (3, 5, 7):
            A = list(product(range(n), repeat=2))
            rng.shuffle(A)
            H = {}
            rows, cols = set(), set()
            for a, b in A:
                c = (a*b + a*a + b) % n
                if (a, c) not in rows and (b, c) not in cols:
                    H[a,b] = c
                    rows.add((a, c))
                    cols.add((b, c))
            inspect({(x, y, h) for (x, y), h in H.items()}, n)
S3 = list(permutations(range(3)))
inspect({(i, j, S3.index(tuple(p[t] for t in q)))
          for i,p in enumerate(S3) for j,q in enumerate(S3)}, 6)
print(stats)
