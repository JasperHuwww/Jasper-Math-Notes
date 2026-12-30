"""Record keys, fault charges, grouping and normalized orthogonal tests."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_local_completion import boards

stats = Counter()


def check(n, P, D):
    R = range(n)
    T = {(b, t): x for (x, b), t in P.items()}
    M = {(x, t): b for (x, b), t in P.items()}
    g = {(x, t): 2*((x, t) in M)-1 for x, t in product(R, repeat=2)}
    for t, u in product(R, repeat=2):
        J = [j for j in R if (j, t) in T and (j, u) in T]
        X, S = {j: T[j, t] for j in J}, {j: T[j, u] for j in J}
        table = []
        groups = defaultdict(list)
        row = Counter()
        mask = defaultdict(set)
        all_rects = Counter()
        for i in R:
            for j in J:
                x, p = X[j], S[j]
                if (x, i) in P and (p, i) in P:
                    all_rects[P[x, i], P[p, i]] += 1
            if (i, t) not in T or (T[i, t], u) not in M:
                continue
            a = T[i, t]
            l = M[a, u]
            for k in J:
                if (X[k], i) in P and P[X[k], i] == P.get((S[k], l)):
                    mask[i].add(k)
            for j in mask[i]:
                x, p = X[j], S[j]
                if (p, i) not in P:
                    continue
                v, w = P[x, i], P[p, i]
                table.append((i, j, v, w))
                groups[v, w].append(i)
                row[i] += 1
                assert M[p, v] == l and T[i, w] == p and T[i, v] == x
                for k in mask[i]:
                    r, s = X[k], S[k]
                    vk = P[r, i]
                    first = g[s, v] == g[p, vk]
                    second = g[p, vk] == g[r, w]
                    assert (g[s, v] != g[r, w]) == (first ^ second)
                    # Invert both keys for all tests, including faulty ones.
                    assert (M[p, u], M[s, u], T[i, P[p, l]], T[i, P[s, l]]) == (j, k, x, r)
                    assert (M[p, u], M[r, t], T[M[p, u], t], T[M[r, t], u]) == (j, k, x, s)
                    assert M[p, P[T[M[p, u], t], i]] == l
                    stats["leg pairs"] += 1
                    stats["disagreements"] += first ^ second
        for a, b in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)):
            assert len({(e[a], e[b]) for e in table}) == len(table)
        assert sum(len(mask[i]) for i, j, v, w in table) >= sum(d*d for d in row.values())
        for z, indices in groups.items():
            m = len(indices)
            assert m == len(set(indices)) <= all_rects[z]
            stats["multiple records"] += m if m > 1 else 0
            stats["strict subcount"] += m if m < all_rects[z] else 0
            # Jensen in the occurrence weights, before any projection.
            hits = Counter(k for i in indices for k in mask[i])
            assert sum(x*x for x in hits.values()) <= m*sum(len(mask[i]) for i in indices)
        stats["records"] += len(table)
        stats["fibres"] += 1
    stats["boards"] += 1


def ortho():
    rng = Random(1157306)
    for n in (2, 4, 8, 16, 32, 64):
        H = [[(-1)**bin(i & k).count("1") for k in range(n)] for i in range(n)]
        for _ in range(120):
            I = rng.sample(range(n), rng.randrange(1, n+1))
            s = [sum(H[i][k] for i in I) for k in range(n)]
            assert sum(v*v for v in s) == n*len(I)  # Normalized mean square 1/m.
            X = rng.sample(range(n), n)
            J = rng.sample(range(n), rng.randrange(n+1))
            u, v = rng.randrange(n), rng.randrange(n)
            e = [H[u][k]*H[k][v] for k in range(n)]
            dots = [sum(e[k]*H[X[k]][w] for k in J) for w in range(n)]
            assert sum(d*d for d in dots) == n*len(J) <= n*n
            stats["orthogonal tests"] += 1


def intersections():
    # Test all derivatives through bit length three. No spectral library needed.
    for s in (1, 2, 3):
        q = 1 << (3*s)
        m = (1 << s)-1
        def pi(i):
            return i ^ ((i >> (2*s)) & (i >> s) & m)
        def char(i, k):
            return (-1)**bin(i & k).count("1")
        assert len({pi(i) for i in range(q)}) == q
        for delta in range(q):
            active = ((delta >> (2*s)) | (delta >> s)) & m
            rank = 1 << bin(active).count("1")
            freq = Counter(pi(i) ^ pi(i ^ delta) for i in range(q))
            assert len(freq) == rank and set(freq.values()) == {q//rank}
            for i in range(q):
                k = (37*i+delta) % q
                v, w = pi(i), pi(i ^ delta)
                a, b = char(v, k), char(w, k)
                assert (1+a)*(1+b) == 1+a+b+char(v ^ w, k)
                stats["derivative tests"] += 1
        # Exact two pairs of differences for each intercalate, unordered rows/columns.
        if s == 1:
            n = 2*q
            boxes = {tuple(sorted((x, x ^ d)))+tuple(sorted((b, b ^ d)))
                     for d in range(1, n) for x in range(n) for b in range(n)}
            assert 4*len(boxes) == n*n*(n-1)
            assert all(x ^ b == y ^ c and x ^ c == y ^ b for x, y, b, c in boxes)
            stats["intercalates"] += len(boxes)


if __name__ == "__main__":
    for data in boards():
        check(*data)
    ortho()
    intersections()
    assert stats["multiple records"] and stats["strict subcount"]
    print(dict(stats))
