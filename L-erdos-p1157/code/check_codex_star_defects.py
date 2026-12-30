"""Verify the star defect bookkeeping with explicit two-colour components.

Exercise nonzero defects by allowing extra colours. The only change in
identity (4) is replacing the leading k^3 by (2n-q) k^3.
"""
from collections import Counter
from itertools import combinations
from random import Random


def audit(board):
    n = len(board)
    k = n // 2
    assert n == 2*k
    edges = {}
    for i, row in enumerate(board):
        for j, c in enumerate(row):
            edges.setdefault(c, []).append((i, j))
    cols = list(zip(*board))
    r, s = [list(map(set, lines)) for lines in (board, cols)]
    assert all(len(line) == n for line in r+s)
    q = len(edges)
    d = {c: len(pairs) for c, pairs in edges.items()}
    z = {c: count-k for c, count in d.items()}
    L = (2-2*n+q)*k*k-sum(x*x for x in z.values())
    assert sum(d[c]*z[c] for c in edges) == 2*k*k-L

    dx, dy = [[k-len(row & prev) for row, prev in combinations(side, 2)]
              for side in (r, s)]
    for data in (dx, dy):
        assert min(data) >= 0 and 2*sum(data) == L
    deg = [Counter(), Counter()]
    charge_twice = Counter()
    paths = Counter()
    norm_half = 0
    for c, e in combinations(edges, 2):
        adj = {}
        for i, j in edges[c]+edges[e]:
            adj.setdefault(i, []).append(j+n)
            adj.setdefault(j+n, []).append(i)
        seen = set()
        shared = [sum({c, e} <= row for row in side) for side in (r, s)]
        delta = shared[0]-shared[1]
        assert abs(delta) <= k-max(abs(z[c]), abs(z[e]))
        norm_half += delta**2
        p = [0, 0]
        for x in adj:
            if x in seen:
                continue
            comp = [x]
            seen.add(x)
            for u in comp:
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v)
                        comp.append(v)
            assert len(comp) <= 4 and sum(len(adj[u]) for u in comp) == 2*len(comp)-2
            paths[len(comp)-1] += 1
            if len(comp) != 3:
                continue
            mid, = (u for u in comp if len(adj[u]) == 2)
            side = int(mid >= n)
            p[side] += 1
            for u in adj[mid]:
                pos = (min(mid, u), max(mid, u)-n)
                deg[side][pos] += 1
                charge_twice[pos] += max(0, (-1 if side else 1)*delta)
        assert delta == p[0]-p[1]
    assert deg[0] == deg[1] and sum(deg[0].values()) == 2*L
    assert paths[2] == 2*L
    assert 2*norm_half <= sum(charge_twice.values())

    lhs = (2*n-q)*k**3 - sum(t**3 for t in z.values()) + (k+2)*L
    lhs += sum(a*a for a in dx+dy)
    rhs = norm_half
    for i, row in enumerate(board):
        for j, c in enumerate(row):
            ell = deg[0][i, j]
            assert ell == n+1-d[c]-len(r[i] & s[j])
            assert charge_twice[i, j] <= 2*ell*(k-abs(z[c]))
            rhs += ell*(ell+2*z[c])
    assert lhs == rhs
    return q, L, paths[2]


def base():
    a = [0, 1, 7, 2, 5, 6, 3, 4]
    def entry(r, c):
        i, x = divmod(r, 8)
        j, y = divmod(c, 8)
        if i == j:
            d = x ^ y
            b = bin(a[x] & d).count("1") + i
        else:
            d = a[x] ^ a[y]
            b = bin(x & d).count("1") + (i if d == 0 else 0)
            d += 8
        return (-1)**b*d
    return [[entry(r, c) for c in range(16)] for r in range(16)]


def tiny(n):
    # Restricted growth labelling of the palette in row-major order.
    board = [[-1]*n for _ in range(n)]
    r = [set() for _ in range(n)]
    s = [set() for _ in range(n)]
    def visit(t, used):
        if t == n*n:
            yield audit(board)
            return
        i, j = divmod(t, n)
        for c in range(min(used+1, 2*n-1)):
            if c in r[i] or c in s[j]:
                continue
            board[i][j] = c
            r[i].add(c)
            s[j].add(c)
            # At any common row or column the two outer presences cannot coexist.
            if not any(board[x][v] in r[y] and board[y][v] in r[x]
                       for x, y in combinations(range(n), 2) for v in range(n)) and not any(
                       board[u][x] in s[y] and board[u][y] in s[x]
                       for x, y in combinations(range(n), 2) for u in range(n)):
                yield from visit(t+1, max(c+1, used))
            r[i].remove(c)
            s[j].remove(c)
            board[i][j] = -1
    yield from visit(0, 0)


if __name__ == "__main__":
    rng = Random(710)
    master = base()
    assert audit(master) == (31, 0, 0)
    print("order 4 up to colour names", Counter(tiny(4)), flush=True)
    stats = Counter()
    paths = 0
    for n in range(2, 17, 2):
        for trial in range(60):
            rows = rng.sample(range(16), n)
            cols = rng.sample(range(16), n)
            b = [[(master[i][j], rng.randrange(1+trial % 3)) for j in cols] for i in rows]
            q, L, p = audit(b)
            stats[L > 0] += 1
            paths += p
    print("nonzero defect", stats, "two-edge paths", paths)
