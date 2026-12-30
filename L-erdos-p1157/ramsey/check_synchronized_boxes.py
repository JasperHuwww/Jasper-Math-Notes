"""Exact finite tests for synchronized-boxes.md. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(115722)
stats = Counter()


def lists(E):
    rows = defaultdict(set)
    for x, u in E:
        rows[x].add(u)
    out = defaultdict(list)
    for x, y in product(rows, repeat=2):
        for u, w in product(rows[x] & rows[y], repeat=2):
            cells = ((x, u), (x, w), (y, u), (y, w))
            out[tuple(E[v] for v in cells)].append(cells)
    return out


def norm(E):
    return sum(len(L)**2 for L in lists(E).values())


def paired(E):
    colors = defaultdict(list)
    for c, s in E.items():
        colors[s].append(c)
    B = {}
    R, C = defaultdict(set), defaultdict(set)
    for s, edges in colors.items():
        for (x, u), (p, z) in product(edges, repeat=2):
            r, c = (x, p), (u, z)
            B[r, c] = s
            R[r].add(c)
            C[c].add(r)
    return B, R, C


def box(data, a):
    B, R, C = data
    r, c = a
    for side in C[c], R[r]:
        assert all(len({v[i] for v in side}) == len(side) for i in (0, 1))
        assert all((v[0] == v[1]) == (r[0] == r[1]) for v in side)
    return {(i, j): B[i, j] for i in C[c] for j in R[r] & R[i]}


def check(E, n):
    stats["hosts"] += 1
    L = lists(E)
    N = sum(len(A)**2 for A in L.values())
    assert N <= n**5
    stats["octahedra"] += N
    loads = Counter()
    marks = 0
    for A in L.values():
        assert all(len({r[0][i] for r in A}) == len(A) for i in (0, 1))
        for r in A:
            loads[r[0]] += len(A)
            marks += sum((r[0][0], t[0][1]) in E for t in A)
    assert sum(loads.values()) == N
    core = {c: E[c] for c in E if 16*n*n*loads[c] >= N}
    assert norm(core)*2 >= N
    for _ in range(5):
        S = {c: E[c] for c in E if rng.randrange(3)}
        # Reflect in i, j, a in that order. The first face of each
        # rectangle consists of its top row, at a=0 and a=1.
        counts = [0]*4
        for A in L.values():
            top = sum(r[0] in S for r in A)
            full = sum(all(c in S for c in r) for r in A)
            left = sum(r[0] in S and r[2] in S for r in A)
            counts[0] += top*len(A)
            counts[1] += left*len(A)
            counts[2] += full*len(A)
            counts[3] += full**2
        assert counts[0] == sum(loads[c] for c in S)
        assert counts[3] == norm(S)
        assert all(a*a <= b*N for a, b in zip(counts, counts[1:]))
        stats["reflection_tests"] += 1
    data = paired(E)
    B = data[0]
    P = {(s, x): u for (x, u), s in E.items()}
    T = {(s, u): x for (x, u), s in E.items()}
    assert len(E) == len(P) == len(T)
    hit = Counter()
    total = marked = 0
    for a in B:
        D = box(data, a)
        total += len(D)
        M = {(r, c): s for (r, c), s in D.items() if (r[0], c[1]) in E}
        marked += len(M)
        by_color = defaultdict(list)
        for f, s in M.items():
            by_color[s].append(f)
        for s, pairs in by_color.items():
            for (r, c), (h, j) in product(pairs, repeat=2):
                if (r, j) not in M:
                    continue
                b = M[r, j]
                p, t = r[1], j[0]
                x, y, z, v = T[b, t], T[s, t], P[s, p], P[b, p]
                assert (r, c, h, j) == ((x, p), (P[s, x], z), (y, T[s, v]), (t, v))
                key = p, t, b, s
                hit[key] += 1
                if b != s and p not in (x, y):
                    assert len({x, p, y}) == len({t, z, v}) == 3
                    assert E[p, z] == E[y, t] == s and E[x, t] == E[p, v] == b
                    assert all(q in E for q in ((x, z), (y, v), (x, v)))
                    assert (E[x, v] == s) == (T.get((b, P[s, x])) == p)
    assert total == N and marked == marks
    assert max(hit.values(), default=0) <= n*n
    stats["anchors"] += len(B)
    stats["marks"] += marks
    stats["anchored_triangles"] += sum(hit.values())
    stats["records"] += len(hit)


def eight(S, n):
    # Direct enumeration with the repeated label versus rooted construction.
    A = range(n)
    direct = set()
    for x, y, z in permutations(A, 3):
        for u, w, v in permutations(A, 3):
            cells = ((x, u), (y, w), (x, w), (x, v), (y, v), (z, u), (z, w), (z, v))
            if all(c in S for c in cells) and S[x, u] == S[y, w]:
                direct.add((x, y, z, u, w, v))
    rooted = set()
    for z, v in S:
        labels = defaultdict(list)
        for x, u in S:
            if x != z and u != v and (z, u) in S and (x, v) in S:
                labels[S[x, u]].append((x, u))
        for pairs in labels.values():
            for (x, u), (y, w) in permutations(pairs, 2):
                if (x, w) in S:
                    rooted.add((x, y, z, u, w, v))
    assert rooted == direct
    assert len({(x, y, w, z, v) for x, y, z, u, w, v in direct}) == len(direct)
    stats["eight_arrays"] += len(direct)
    return direct


def extensions(E, F, extras):
    G = F | {(i+6, j+6) for i, j in F}
    assert len(G) == 2*len(F)
    for count in range(extras+1):
        H = G | {(i, j+6) for i, j in sorted(F)[:count]}
        k = len(H)
        assert k == 2*len(F)+count
        order = sum(len({c[i] for c in H}) for i in (0, 1)) + len({E[c] for c in H})
        assert order <= k+3
        stats["extra_tests"] += 1
        sizes.add(k)


sizes = set()


def lift_test():
    # The Cayley table with labels x^{-1}u on S3 x C2.
    H = list(permutations(range(3)))
    label = {(i, j): H.index(tuple(x.index(a) for a in y))
             for i, x in enumerate(H) for j, y in enumerate(H)}
    E = {(x, z): label[x % 6, z % 6]+6*((x//6) ^ (z//6)) for x, z in product(range(12), repeat=2)}
    data = paired(E)
    D = box(data, ((0, 6), (0, 6)))
    S = {(r[0], c[0]): s for (r, c), s in D.items() if r[0] < 6 and c[0] < 6}
    assert S == label
    P = {(s, x): u for (x, u), s in S.items()}
    T = {(s, u): x for (x, u), s in S.items()}
    for p, t, b, s in product(range(6), repeat=4):
        x, y, z, v = T[b, t], T[s, t], P[s, p], P[b, p]
        if len({x, y, p}) != 3:
            continue
        F = {(p, z), (p, v), (x, t), (x, z), (x, v), (y, t), (y, v)}
        assert len(F) == 7
        extensions(E, F, 1)
        G = F | {(i+6, j+6) for i, j in F}
        assert len(G) == 14
        assert all(D[(i, i+6), (j, j+6)] == S[i, j] for i, j in F)
        order = sum(len({c[i] for c in G}) for i in (0, 1)) + len({E[c] for c in G})
        assert order <= 17
        stats["lift_span_"+str(order)] += 1
    assert stats["lift_span_17"] > 0
    for x, y, z, u, w, v in sorted(eight(S, 6))[:100]:
        F = {(x, u), (y, w), (x, w), (x, v), (y, v), (z, u), (z, w), (z, v)}
        extensions(E, F, 3)
        for j in sorted(set(range(6)) - {u, w, v}):
            F.update([(x, j), (y, j)])
            extensions(E, F, 3)
    assert sizes == set(range(14, 32))


def copy_twice(F):
    # Rows and columns are reindexed in the two copies. Color IDs are shared.
    core, marks = [], []
    start = max(s for x, u, s in F)+1
    for i, (x, u, s) in enumerate(F):
        core += [(2*x, 2*u, s), (2*x+1, 2*u+1, s)]
        marks.append((2*x, 2*u+1, start+i))
    return core, marks


def barrier():
    A, B = copy_twice([(0, 0, 0), (1, 1, 0), (0, 1, 1)])
    D, M = copy_twice(A+B)
    assert len(D) == 18 and len(M) == 9
    # Bit masks on the three disjoint vertex parts.
    def mask(t):
        x, u, s = t
        return (1 << x) | (1 << (u+10)) | (1 << (s+20))

    masks, extras = list(map(mask, D)), list(map(mask, M))
    assert all(bin(a & b).count("1") <= 1 for a, b in permutations(masks+extras, 2))
    best = [100]*15
    def add_cross(i, used, k):
        if bin(used).count("1") > k+3 or k > 14:
            return
        best[k] = min(best[k], bin(used).count("1"))
        for j in range(i, len(extras)):
            add_cross(j+1, used | extras[j], k+1)

    def visit(i, used, k):
        if i == len(masks):
            stats["cores"] += 1
            add_cross(0, used, k)
            return
        visit(i+1, used, k)
        visit(i+1, used | masks[i], k+1)

    visit(0, 0, 0)
    assert best[4:14] == [100]*10 and best[14] == 17


def grids():
    for k in range(4, 1001):
        d = 2
        while d**3 < k:
            d += 1
        H = {(i, j, (i+j) % d) for i, j in product(range(d), repeat=2)}
        assert len(H) <= k <= d**3
        assert all(len({(v[i], v[j]) for v in H}) == d*d
                   for i, j in ((0, 1), (0, 2), (1, 2)))
        stats['grid_covers'] += 1


def affine():
    # Translate the first row to 0 in the midpoint relation on F5^2.
    V = list(product(range(5), repeat=2))
    n = len(V)
    def add(x, y, a=1, b=1):
        return 5*((a*V[x][0] + b*V[y][0]) % 5) + (a*V[x][1] + b*V[y][1]) % 5
    plus = [[add(x, h) for h in range(n)] for x in range(n)]
    minus = [[add(x, h, 1, -1) for h in range(n)] for x in range(n)]
    mid = [[add(x, u, 3, 3) for u in range(n)] for x in range(n)]
    line = {(x, u): frozenset(add(x, u, 1-i, i) for i in range(5))
            for x, u in product(range(n), repeat=2) if x != u}
    valid = injective = clean = 0
    for y, u, w, h in product(range(n), repeat=4):
        rows = (0, y, h, plus[y][h])
        cols = (u, w, minus[u][h], minus[w][h])
        if (u == 0 or w == 0 or y in (u, w) or h in cols[2:] or rows[3] in cols[2:]):
            continue
        valid += 1
        labels = (mid[0][u], mid[0][w], mid[y][u], mid[y][w])
        if len(set(rows + cols + labels)) != 12:
            continue
        injective += 1
        blocks = {line[rows[2*a+i], cols[2*a+j]] for a, i, j in product(range(2), repeat=3)}
        clean += len(blocks) == 8
    E = {(x, u): mid[x][u] for x, u in line}
    assert norm(E) == valid*n >= n**5 - 8*n**4
    stats["affine_counts"] = (n*valid, n*injective, n*clean)


if __name__ == "__main__":
    for n in range(2, 8):
        for step in (10, 9, 7, 5, 3):
            for _ in range(1 if step == 10 else 4):
                square = {(i, j): (i+j) % n for i, j in product(range(n), repeat=2)
                          if rng.randrange(10) < step}
                check(square, n)
                if n <= 6:
                    eight(square, n)
    lift_test()
    barrier()
    grids()
    affine()
    print(dict(stats))
