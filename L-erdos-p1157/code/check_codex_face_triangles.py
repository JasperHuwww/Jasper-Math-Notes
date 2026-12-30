"""Independent finite checks of triangle lifts and distinguished vertices."""
from collections import Counter
from itertools import product, permutations, combinations
from check_codex_mixed_four_tables import random_table, octahedra, components, matchings

stats = Counter()


def is_latin(lut):
    for k in (0, 1):
        assert len({(key[k], val) for key, val in lut.items()}) == len(lut)


def lift(n, table):
    inv_r = {(y, z): x for (x, y), z in table.items()}
    inv_c = {(x, z): y for (x, y), z in table.items()}
    cell_loads = Counter()
    for (u, v), w in table.items():
        first, second = {}, {}
        for j, k in product(range(n), repeat=2):
            # Variables j,k are respectively x10 and x01 at the first,
            # y10 and x01 at the second.
            x = inv_r.get((inv_c.get((k, w)), table.get((j, v))))
            y = inv_c.get((k, table.get((u, j))))
            if x is not None:
                first[j, k] = x
            if y is not None:
                second[j, k] = y
        is_latin(first)
        is_latin(second)
        counts = Counter()
        for a, b, k in product(range(n), repeat=3):
            x, y = first.get((a, k)), second.get((b, k))
            if (x, y) in table and table[x, y] == table.get((a, b)):
                counts[x, y] += 1
        assert max(counts.values(), default=0) <= n
        stats["fixed cells"] += 1
        cell_loads += counts
    assert sum(cell_loads.values()) == octahedra(n, table)
    stats["cubes"] += sum(cell_loads.values())
    stats["tables"] += 1


def graph(edges):
    result = {}
    for u, v in edges:
        result.setdefault(u, set()).add(v)
        result.setdefault(v, set()).add(u)
    assert all(len(val) == 3 for val in result.values())
    return result


def exists_subdivision(g, v):
    # Independent exhaustive test. Vertices of a subdivision have
    # degree 2 or 3. Delete vertices and choose incident edges by
    # tracing each retained path from one branch to another.
    def search(done, used, pending):
        if not pending:
            return True
        x, y = pending[0]
        if y in g[x] and (x, y) not in done:
            if search(done | {(x, y)}, used, pending[1:]):
                return True
        work = [(x, set())]
        while work:
            i, path = work.pop()
            if path and y in g[i] and search(done, used | path, pending[1:]):
                return True
            for j in g[i] - used - path:
                work.append((j, path | {j}))
        return False

    for rest in combinations(set(g)-{v}, 3):
        branches = (v,)+rest
        if search(set(), set(branches), list(combinations(branches, 2))):
            return True
    return False


def classify(g, v):
    before = len(list(components(g, [v])))
    if before > 1:
        return before
    for u in g.keys()-{v}:
        chunks = list(components(g, [v, u]))
        if all(sum(len(g[x] & part) for x in [v, u]) == 2
               and len(g[v] & part) == 1 for part in chunks):
            return 1
    return 0


def check_graph(edges):
    g = graph(edges)
    b = len(edges)-len(g)+1
    for v in g:
        t = classify(g, v)
        assert (t == 0) == exists_subdivision(g, v)
        parts = list(components(g, [v]))
        total = sum(sum(len(g[i] & C) for i in C)//2 - len(C)+1 for C in parts)
        assert b == total+3-len(parts)
        stats["root case "+str(t)] += 1


def check_graphs():
    for n in (4, 6, 8):
        cycle = [(a, (a+1) % n) for a in range(n)]
        for matches in matchings(list(range(n))):
            if all(y-x not in (1, n-1) for x, y in matches):
                check_graph(cycle+matches)
    almost = list(combinations(range(4), 2))[1:]
    end = almost + [(0, 4), (4, 1)]
    check_graph(end+[(a+5, b+5) for a, b in end]+[(4, 9)])
    star, theta = [], []
    for i in range(3):
        star.extend((a+5*i+1, b+5*i+1) for a, b in end)
        star.append((0, 5*i+5))
        theta.extend((a+4*i+2, b+4*i+2) for a, b in almost)
        theta.extend([(0, 4*i+2), (1, 4*i+3)])
    check_graph(star)
    check_graph(theta)


def check_bicolour_cycles():
    # Three ordered perfect matchings, the first normalized, all
    # simple three-edge-connected cases through order eight.
    for r in (2, 3, 4):
        vertices = list(range(2*r))
        first = [(2*i, 2*i+1) for i in range(r)]
        candidates = [m for m in matchings(vertices) if not set(m) & set(first)]
        for p, q in product(candidates, repeat=2):
            if set(p) & set(q):
                continue
            edges = first+p+q
            if min(sum(((mask>>x)^(mask>>y)) & 1 for x, y in edges)
                   for mask in range(1, 1 << (2*r-1))) < 3:
                continue
            pair = {a: [] for a in edges}
            f = 0
            for half in (first+p, first+q, p+q):
                A = {v: set() for v in vertices}
                for u,v in half:
                    A[u].add(v)
                    A[v].add(u)
                for chunk in components(A, []):
                    for key in half:
                        if key[0] in chunk:
                            pair[key].append(f)
                    f += 1
            assert f <= r+2
            assert all(len(t) == 2 for t in pair.values())
            if f == r+2:
                assert len(set(map(tuple, pair.values()))) == len(edges)
                stats["maximal face count"] += 1
            stats["cycle spaces"] += 1


def check_flows():
    # A two-contact component, reindexed by an arbitrary permutation.
    # Orient from smaller to larger vertices. All operations mod n.
    edges = list(combinations(range(4), 2))[1:]
    for n in range(2, 6):
        flows = Counter()
        for a in product(range(n), repeat=5):
            ext = [0]*4
            for x, (u, v) in zip(a, edges):
                ext[u] += x
                ext[v] -= x
            if not (ext[2] % n or ext[3] % n):
                flows[ext[0] % n, -ext[1] % n] += 1
        assert flows == Counter({(i, i): n**2 for i in range(n)})
        for perm in permutations(range(n)):
            assert all(flows[x, perm.index(y)] == n**2*(y == perm[x])
                       for x, y in product(range(n), repeat=2))
            stats["two contacts"] += 1


if __name__ == "__main__":
    for n in range(1, 7):
        for _ in range(40):
            lift(n, random_table(n))
    check_bicolour_cycles()
    check_graphs()
    check_flows()
    print(dict(stats))
