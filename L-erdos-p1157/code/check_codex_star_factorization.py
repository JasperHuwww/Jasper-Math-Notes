"""Independent finite search for a full colour at the star bound.

Python 3.9+. Only stdlib. Use adjacency lists on the nonzero vertices,
refining the ordered partition by the next row after each step.
"""
from collections import Counter


def cores(n):
    m = n - 1
    k = (m - 1) // 2
    lam = (m - 3) // 4
    rows = []

    def step(cells):
        i = len(rows)
        if i == m:
            yield tuple(rows)
            return
        assert cells[0][0] == i
        wins = {j for j in range(i) if i not in rows[j]}
        sizes = [k - len(wins)] + [lam - len(wins & row) for row in rows]
        cells = [(max(a, i + 1), b) for a, b in cells if b > i + 1]
        weights = [[1] + [int(a in row) for row in rows] for a, b in cells]
        rem = [sum(w[j] * (b-a) for w, (a, b) in zip(weights, cells))
               for j in range(i + 1)]

        def choose(t, target, capacity, new, plus):
            if any(not 0 <= f <= c for f, c in zip(target, capacity)):
                return
            if t == len(cells):
                rows.append(wins | plus)
                yield from step(new)
                rows.pop()
                return
            a, b = cells[t]
            w = weights[t]
            after = [c - v * (b-a) for c, v in zip(capacity, w)]
            for j in range(b-a+1):
                rest = [f - v*j for f, v in zip(target, w)]
                pieces = [(l, r) for l, r in ((a, a+j), (a+j, b)) if l < r]
                yield from choose(t+1, rest, after, new+pieces, plus | set(range(a, a+j)))

        yield from choose(0, sizes, rem, [], set())

    yield from step([(0, m)])


def hadamard(n, core):
    h = [(1,) * n]
    for i, out in enumerate(core):
        h.append((1,) + tuple(1 if j in out else -1 for j in range(n-1)))
        assert i not in out
        assert all((j in out) != (i in core[j]) for j in range(i))
    assert all(not sum(a*b for a, b in zip(row, prev))
               for i, row in enumerate(h) for prev in h[:i])
    return h


def local(h, y):
    n = len(h)
    p = {0: y, y: 0}

    def ok(x, a):
        if h[x][a] == h[y][a]:
            return False
        return all(z == y or h[x][b] * h[y][b] != h[z][a] * h[y][a]
                   for z, b in p.items())

    def visit():
        if len(p) == n:
            yield tuple(p[i] for i in range(n))
            return
        free = set(range(n)) - set(p.values())
        opts, x = min(
            ((tuple(a for a in free if ok(i, a)), i) for i in range(n) if i not in p),
            key=lambda t: len(t[0]))
        for a in opts:
            p[x] = a
            yield from visit()
            del p[x]
    yield from visit()


def extend(h):
    n = len(h)
    table = {0: tuple(range(n))}
    def visit(pool):
        if not pool:
            yield tuple(table[i] for i in range(n))
            return
        i = min(pool, key=lambda x: len(pool[x]))
        for p in pool[i]:
            table[i] = p
            yield from visit({j: [q for q in opts if q[i] == p[j]]
                              for j, opts in pool.items() if j != i})
            del table[i]
    yield from visit({i: list(local(h, i)) for i in range(1, n)})


def verify(table, h):
    n = len(h)
    c = [[d*h[i][d] for d in row] for i, row in enumerate(table)]
    assert len(set().union(*map(set, c))) == 2*n-1
    for board in (c, list(zip(*c))):
        assert all(len(set(row)) == n for row in board)
        for i, row in enumerate(board):
            for old in board[:i]:
                assert all((a in old) != (b in row) for a, b in zip(row, old))
    return all(table[table[a][b]][v] == table[a][table[b][v]]
               for a in range(n) for b in range(n) for v in range(n))


if __name__ == "__main__":
    for n in (2, 4, 8, 12, 16):
        stats = Counter()
        for core in cores(n):
            stats["cores"] += 1
            h = hadamard(n, core)
            for table in extend(h):
                stats["tables"] += 1
                stats["associative"] += int(verify(table, h))
        print(n, dict(stats), flush=True)

def direct():
    from itertools import combinations
    alpha = [0, 1, 7, 2, 5, 6, 3, 4]
    def dot(u, v):
        return bin(u & v).count("1") % 2
    for u, v in combinations(range(8), 2):
        assert dot(u ^ v, alpha[u] ^ alpha[v]) == 1
    edges = {k: [] for k in range(-15, 16)}
    for r in range(16):
        i, x = divmod(r, 8)
        for c in range(16):
            j, y = divmod(c, 8)
            if i == j:
                d = x ^ y
                bit = dot(alpha[x], d) ^ i
            else:
                w = alpha[x] ^ alpha[y]
                d = 8 + w
                bit = dot(x, w) ^ (i if not w else 0)
            edges[d * (-1)**bit].append((r, 16 + c))
    for k, pairs in edges.items():
        assert len(pairs) == (8 if k else 16)
        assert len(set(v for p in pairs for v in p)) == 2 * len(pairs)
    sizes = Counter()
    for a, b in combinations(edges, 2):
        graph = [set() for _ in range(32)]
        for u, v in edges[a] + edges[b]:
            graph[u].add(v)
            graph[v].add(u)
        seen = set()
        for v in range(32):
            if v in seen:
                continue
            todo = [v]
            seen.add(v)
            for x in todo:
                todo.extend(graph[x] - seen)
                seen.update(graph[x])
            length = len(todo) - 1
            assert length <= 3 and sum(len(graph[x]) for x in todo) == 2*length
            sizes[length] += 1
    assert sizes == {0: 3360, 1: 1920, 3: 1920}
    print("formula, component lengths", dict(sizes))


if __name__ == "__main__":
    direct()
