"""Exact finite checks of the row-local, two-pivot proof. No asymptotic tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(727671)
stats = Counter()


def cut(A, a, b):
    return max(sum(max(0, sign*sum(A[x, y] for x in range(a) if (s >> x) & 1))
                   for y in range(b)) for sign, s in product((-1, 1), range(1 << a)))


def model(F, a, b, groups):
    col = [rng.randrange(2) for _ in range(b)]
    blocks = {}
    for x, y in F:
        blocks.setdefault((groups[x], col[y]), []).append((x, y))
    A = {}
    for block in blocks.values():
        u = Q(sum(F[k] for k in block), len(block))
        A.update(dict.fromkeys(block, u))
    return A, cut({k: F[k]-A[k] for k in F}, a, b)


def check(a, b, c, E):
    X, Y, Z = range(a), range(b), range(c)
    rows = [rng.randrange(3) for _ in X]
    F = {(x, y) for x, y, z in E}
    G = {(x, z) for x, y, z in E}
    f = {(x, y): 2*int((x, y) in F)-1 for x, y in product(X, Y)}
    g = {(x, z): 2*int((x, z) in G)-1 for x, z in product(X, Z)}
    f0, err1 = model(f, a, b, rows)
    g0, err2 = model(g, a, c, rows)
    for label in set(rows):
        R = [x for x in X if rows[x] == label]
        r = len(R)
        P = [{x: y for x, y, t in E if x in R and t == z} for z in Z]
        H = {(y, z) for x, y, z in E if x in R}
        assert max(Counter(y for y, z in H).values(), default=0) <= r
        assert max(Counter(z for y, z in H).values(), default=0) <= r
        u = [Q(sum(f[x, y] for x in R), r) for y in Y]
        weights = [[Q(1) for _ in Y], [max(0, -s) for s in u],
                   [Q(rng.randrange(5), 4) for _ in Y]]
        for w in weights:
            both = miss = L = rev = rev0 = 0
            pairs, first = Counter(), Counter()
            for z, p in enumerate(P):
                for i, j in product(p, repeat=2):
                    y, d = p[j], p[i]
                    L += w[y]*f[i, y]
                    rev += w[y]*f[j, d]
                    rev0 += w[y]*f0[j, d]
                    both += w[y]*((i, y) in F and (j, d) in F)
                    miss += w[y]*((i, y) not in F and (j, d) not in F)
                    first[y] += 1
                    pairs[j, d] += 1
            assert max(first.values(), default=0) <= r*r
            assert max(pairs.values(), default=0) <= r
            assert L+rev == 2*(both-miss)
            if min(w) == 1:
                assert L == rev == both-miss
            tri = sum(w[y]*f[x, y]*g[x, z] for x in R for y, z in H)
            tri0 = sum(w[y]*f0[x, y]*g0[x, z] for x in R for y, z in H)
            assert 4*L == r*r*sum(w[y]*u[y]*(1+u[y]) for y in Y)+2*tri
            assert abs(tri-tri0) <= 2*c*err1+2*b*err2
            assert abs(rev-rev0) <= c*err1
            # The two marginal bounds are used before taking Holder powers.
            assert sum(pairs[x, d]*max(0, f0[x, d])**2 for x, d in pairs) <= (
                r*sum(max(0, f0[x, d])**2 for x in R for d in Y))
            assert sum(first[y]*w[y]**2 for y in Y) <= r*r*sum(s*s for s in w)
            stats["weighted identities"] += 1
            stats["weak replacements"] += 2
        for sign in (-1, 1):
            t = sum(max(0, sign*f0[x, y])*max(0, -sign*g0[x, z])
                    for x in R for y, z in H)
            assert t*t <= (r*r*sum(max(0, sign*f0[x, y])**2 for x in R for y in Y)
                           *sum(max(0, -sign*g0[x, z])**2 for x in R for z in Z))
            stats["signed products"] += 1
        stats["classes"] += 1
    stats["orientations"] += 1


def star(a, b, c, E):
    def bad():
        for i in range(a):
            for j in range(i):
                y1 = {y: z for x, y, z in E if x == i}
                y2 = {y: z for x, y, z in E if x == j}
                z1, z2 = set(y1.values()), set(y2.values())
                if any(y2[y] in z1 and y1[y] in z2 for y in y1.keys() & y2.keys()):
                    return True
                u = {z: y for y, z in y1.items()}
                v = {z: y for y, z in y2.items()}
                if any(v[z] in y1 and u[z] in y2 for z in u.keys() & v.keys()):
                    return True
        return False

    # Check independently by finding four consecutive distinct edges on two colours.
    def path():
        for i in range(a):
            for j in range(i):
                graph = {}
                for x, y, z in E:
                    if x in (i, j):
                        graph.setdefault(y, set()).add(b+z)
                        graph.setdefault(b+z, set()).add(y)
                for t in graph:
                    seen = {t}
                    todo = [t]
                    while todo:
                        for k in graph[todo.pop()]:
                            if k not in seen:
                                seen.add(k)
                                todo.append(k)
                    if sum(len(graph[k]) for k in seen) >= 8:
                        return True
        return False
    assert path() == bad()
    stats["star obstructions" if bad() else "star proper"] += 1


for a, b, c in ((1, 5, 6), (2, 6, 6), (3, 5, 4), (4, 5, 5),
                (5, 3, 4), (5, 5, 6), (6, 4, 5)):
    for run in range(13):
        triples = list(product(range(a), range(b), range(c)))
        rng.shuffle(triples)
        E = set()
        for e in triples:
            if all(sum(u == v for u, v in zip(e, other)) <= 1 for other in E):
                E.add(e)
        if run % 2:
            E = {e for e in E if rng.randrange(3) == 0}
        check(a, b, c, E)
        check(a, c, b, {(x, z, y) for x, y, z in E})
        star(a, b, c, E)
print(dict(stats))
