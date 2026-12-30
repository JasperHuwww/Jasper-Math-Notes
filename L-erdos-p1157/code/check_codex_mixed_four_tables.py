"""Finite checks for mixed four-table counts and cycle comparisons."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random

rng = Random(1157339)
stats = Counter()


def random_table(n):
    rows, cols, out = (rng.sample(range(n), n) for _ in range(3))
    keep = rng.choice([.25, .6, .9, 1])
    return {(r, c): out[(rows[r] + cols[c]) % n]
            for r, c in product(range(n), repeat=2) if rng.random() < keep}


def rotate(table, perm):
    return {(x[perm[0]], x[perm[1]]): x[perm[2]]
            for (r, c), v in table.items() for x in [(r, c, v)]}


def octahedra(n, table):
    counts = Counter()
    for r, s, u, v in product(range(n), repeat=4):
        word = tuple(table.get(p) for p in ((r, u), (r, v), (s, u), (s, v)))
        if None not in word:
            counts[word] += 1
    return sum(x*x for x in counts.values())


def matrix(n, table):
    bins = [[] for _ in range(n)]
    for (r, c), x in table.items():
        bins[x].append((r, c))
    L = [[0 for _ in range(n*n)] for _ in range(n*n)]
    for cells in bins:
        for (r, c), (s, d) in product(cells, repeat=2):
            L[r*n+s][c*n+d] = 1
    assert max(map(sum, L)) <= n and max(map(sum, zip(*L))) <= n
    return L


def mult(A, B):
    C = [[0]*len(B[0]) for _ in A]
    for i, row in enumerate(A):
        for k, x in enumerate(row):
            if x:
                for j, y in enumerate(B[k]):
                    C[i][j] += x*y
    return C


def trace_prod(A, B):
    return sum(x*y for a, b in zip(A, zip(*B)) for x, y in zip(a, b))


def frob_sq(A):
    return sum(x*x for row in A for x in row)


def check(n, tables, exact=False):
    a, b, c, d = tables
    octs = [octahedra(n, t) for t in tables]
    for perm in permutations(range(3)):
        assert octahedra(n, rotate(a, perm)) == octs[0]
        stats["orientations"] += 1
    L = [matrix(n, t) for t in tables]
    for t, mat in zip(octs, L):
        assert frob_sq(mult(mat, list(zip(*mat)))) == t
    W = Counter()
    loads = Counter()
    for i, j, k in product(range(n), repeat=3):
        triple = (a.get((i, j)), b.get((j, k)), c.get((k, i)))
        if None not in triple:
            W[triple] += 1
            if d.get(triple[:2]) == triple[2]:
                loads[i, j] += 1
    q = sum(loads.values())
    assert max(loads.values(), default=0) <= n
    p = sum(x*x for x in W.values())
    first = mult(L[0], L[1])
    assert trace_prod(first, L[2]) == p
    assert q*q <= len(d)*p
    assert p*p <= frob_sq(first)*frob_sq(L[2])
    assert frob_sq(first)**2 <= octs[0]*octs[1]
    for u, v in combinations(octs, 2):
        assert q**8 <= n**14*u*v
    if exact:
        assert q == n**3 and p == n**4 and min(octs) == n**5
        stats["sharp"] += 1
    # Matched word on a longer walk, computed independently from the tuples.
    if n <= 4:
        for h in (4, 5, 6):
            positions = [0, 1, 2, 3, 0, 2][:h]
            words = Counter()
            for word in product(range(n), repeat=h):
                keys = tuple(tables[pos].get((word[j-1], word[j]))
                             for j, pos in enumerate(positions))
                if None not in keys:
                    words[keys] += 1
            mass = sum(x*x for x in words.values())
            block = L[positions[0]]
            for pos in positions[1:-1]:
                block = mult(block, L[pos])
            assert mass == trace_prod(block, L[positions[-1]])
            assert mass**4 <= n**(4*h-6)*octs[0]*octs[1]
            for selected in combinations(positions, 4):
                value = 1
                for pos in selected:
                    value *= octs[pos]
                assert mass**4 * n**20 <= n**(4*h+4) * value
                stats["four selected"] += 1
            stats["walks"] += 1
    stats["boards"] += 1
    stats["positive"] += int(bool(q))


def matchings(pool):
    if not pool:
        yield []
        return
    for i in range(1, len(pool)):
        for more in matchings(pool[1:i]+pool[i+1:]):
            yield [(pool[0], pool[i])] + more


def components(G, excluded):
    left = set(G)-set(excluded)
    while left:
        visited = set()
        queue = [left.pop()]
        while queue:
            i = queue.pop()
            visited.add(i)
            queue.extend(G[i] & left)
            left.difference_update(G[i])
        yield visited


def cycles(G):
    for start in G:
        stack = [(start,)]
        while stack:
            seq = stack.pop()
            for z in G[seq[-1]]:
                if z == start and len(seq) > 2 and seq[1] < seq[-1]:
                    yield seq
                elif z > start and z not in seq:
                    stack.append(seq+(z,))


def graph_check(edges):
    G = {}
    for a, b in edges:
        G.setdefault(a, set()).add(b)
        G.setdefault(b, set()).add(a)
    assert all(len(s) == 3 for s in G.values())
    assert len(list(components(G, []))) == 1
    data = [(max(map(len, components(G, cyc)), default=0), cyc) for cyc in cycles(G)]
    best = max(t[0] for t in data)
    assert best > 0
    for size, cyc in data:
        if size != best:
            continue
        inside = set(cyc)
        assert all(len(G[x] & inside) == 2 for x in inside)
        assert len(list(components(G, cyc))) == 1
        leaves = set(cyc[:3])
        root = next(iter(G[cyc[0]]-inside))
        nodes = {root}
        tree = set()
        for x in cyc[:3]:
            tree.add((x, next(iter(G[x]-inside))))
        queue = [root]
        while queue:
            a = queue.pop()
            for b in G[a]-nodes-inside:
                nodes.add(b)
                tree.add((a, b))
                queue.append(b)
        while True:
            deg = Counter(i for e in tree for i in e)
            dead = {v for v in deg if deg[v] == 1} - leaves
            if not dead:
                break
            tree = {e for e in tree if not dead.intersection(e)}
        tree.update(zip(cyc, cyc[1:]+cyc[:1]))
        deg = Counter(i for e in tree for i in e)
        assert sorted(deg.values()) == [2]*(len(deg)-4)+[3]*4
        # The independent fixed variables plus the six path keys give
        # precisely the exponent from an ordinary spanning tree.
        outside = len(G) - len(deg)
        free = len(edges) - len(tree) - outside
        assert free >= 0 and free+3 == len(edges)-len(G)+1
        stats["maximizers"] += 1
    stats["graphs"] += 1


def main():
    for n in range(2, 7):
        for _ in range(65):
            check(n, [random_table(n) for _ in range(4)])
    for n in (1, 2, 4, 8):
        add = {(i, j): i ^ j for i, j in product(range(n), repeat=2)}
        check(n, [add]*4, exact=True)
    for n in (4, 6, 8, 10):
        cycle = [(a, (a+1) % n) for a in range(n)]
        for matches in matchings(list(range(n))):
            if all((y-x) not in (1, n-1) for x, y in matches):
                graph_check(cycle+matches)
    # A bridge joining two subdivided tetrahedra and the Petersen graph.
    half = list(combinations(range(4), 2))[1:] + [(0, 4), (4, 1)]
    graph_check(half+[(a+5, b+5) for a, b in half]+[(4, 9)])
    graph_check([(i, (i+1) % 5) for i in range(5)] +
                [(i+5, 5+(i+2) % 5) for i in range(5)] +
                [(i, i+5) for i in range(5)])
    print(dict(stats))


if __name__ == "__main__":
    main()
