"""Exact finite certificate for the 64-cell diagram in triangle-splitting.md."""
from itertools import combinations, product
from collections import Counter


# The vertex (k,m) is vertex m in part k. Only Latin table reductions are used.
class Table:

    def __init__(self):
        self.by = {}
        self.edges = []
        self.free = []
        self.pos = set()
        self.neg = set()
        self.core = set()
        self.leaves = []

    def key(self, a, b):
        assert a[0] != b[0]
        return tuple(sorted((a, b)))

    def make(self, k):
        v = (k, len(self.free))
        self.free.append(v)
        return v

    def fill(self, a, b):
        key = self.key(a, b)
        k = 3 - a[0] - b[0]
        if key in self.by:
            return self.by[key][k]
        x = self.make(k)
        cell = tuple(sorted((a, b, x)))
        self.edges.append(cell)
        for (u, w) in combinations(cell, 2):
            self.by[u, w] = cell
        return x

    def close(self, cells):
        self.core.update(cells)
        miss = {(0, 1, 0, 1), (0, 2, 0, 2), (1, 2, 1, 2)}
        for (i, j) in product(range(3), repeat=2):
            if i == j:
                continue
            for (x, y) in combinations(range(3), 2):
                k = self.key(cells[i][x], cells[j][y])
                if (i, j, x, y) in miss:
                    self.neg.add(k)
                else:
                    self.pos.add(k)

    def visit(self, k, items):
        if k == 3:
            (a, s, p, b, r, d) = items
            t = self.fill(a, s)
            z = self.fill(p, b)
            c = self.fill(r, d)
            free = (a, s, p, b)
            new = (self.fill(s, z), self.fill(a, z), self.fill(b, t), self.fill(p, t))
        if k == 2:
            (a, s, p, b, r, d) = items
            t = self.fill(a, s)
            z = self.fill(p, b)
            c = self.fill(r, d)
            assert t == z
            free = (b, t, d, c)
            new = (self.fill(r, t), self.fill(r, b), self.fill(p, c), self.fill(p, d))
        if k == 1:
            (a, s, p, b, r, d) = items
            t = self.fill(a, s)
            z = self.fill(p, b)
            c = self.fill(r, d)
            assert t == z and p == r
            free = (a, t, r, c)
            new = (self.fill(d, t), self.fill(a, d), self.fill(s, c), self.fill(r, s))
        if k == 0:
            (a, s, p, b, r, d) = items
            t = self.fill(a, s)
            z = self.fill(p, b)
            c = self.fill(r, d)
            assert t == z and p == r and (s == d)
        self.close(((a, s, t), (p, b, z), (r, d, c)))
        if k == 0:
            self.leaves.append(((a, s, t), (p, b, z), (r, d, c)))
            return
        for i in range(4):
            q = list(free)
            q[i] = new[i]
            if k == 3:
                args = q + [r, d]
            if k == 2:
                (B, T, D, C) = q
                args = [self.fill(s, T), s, self.fill(B, T), B, self.fill(D, C), D]
            if k == 1:
                (A, T, R, C) = q
                args = [A, self.fill(A, T), R, self.fill(R, T), R, self.fill(R, C)]
            self.visit(k - 1, args)
T = Table()
T.visit(3, [T.make(k) for k in [0, 1] * 3])
assert len(T.free) == 70 and len(T.edges) == 64 and (len(T.core) == 64)
assert T.core == set(T.edges) and len(T.by) == 192
assert len(T.leaves) == 64 and len(set(T.leaves)) == 41
assert len({(e[0][0], e[1][1], e[2][2]) for e in T.leaves}) == 41
for e in T.leaves:
    assert e[0][1] == e[2][1] and e[0][2] == e[1][2] and (e[1][0] == e[2][0])
    assert len(set(e)) == 3
assert {e for leaf in T.leaves for e in leaf} == T.core
assert T.pos <= set(T.by) and T.neg.isdisjoint(T.by)
assert Counter((v[0] for v in T.free)) == {0: 20, 1: 30, 2: 20}
assert [set((x[1] for x in e)) - set(range(i + 6)) for (i, e) in enumerate(T.edges)] == [{i + 6} for i in range(64)]
edges = [tuple((v[1] for v in cell)) for cell in T.edges]


def term_counts():
    count = [[int(k == i) for k in range(6)] for i in range(6)]
    for (i, edge) in enumerate(edges):
        (a, b) = [v for v in edge if v != i + 6]
        count.append([x + y for (x, y) in zip(count[a], count[b])])
    return count


def spans(E, B, want):
    known = set(B)
    while True:
        m = len(known)
        for e in E:
            if len(set(e) & known) >= 2:
                known.update(e)
        if len(known) == m:
            return set(want) <= known


def core(x, y):
    """Keep the dependencies of x and y, then identify these two vertices."""
    todo = {x, y}
    L = set()
    while todo:
        v = todo.pop()
        if v < 6:
            continue
        row = tuple((t[1] for t in T.edges[v - 6]))
        if row not in L:
            L.add(row)
            todo.update(set(row) - {v})
    return sorted((tuple((x if a == y else a for a in row)) for row in L))


def propagate(E, active, frozen):
    """Masks are injective in each live input. The final triangle uses masks 3, 5, 6."""
    val = {i: 0 for i in frozen}
    for (i, j) in enumerate(active):
        assert j not in val
        val[j] = 1 << i
    while True:
        nh = len(val)
        for e in E:
            sub = [val[v] for v in e if v in val]
            if len(sub) == 3 and sorted(sub) == [3, 5, 6]:
                return (2, e)
            if len(sub) < 2:
                continue
            if len(sub) == 3:
                for i in range(3):
                    (a, b, c) = (sub[i], sub[i - 1], sub[i - 2])
                    if a & ~(b | c):
                        return (1, e)
            if len(sub) == 2 and (not sub[0] & sub[1]):
                v = next((x for x in e if x not in val))
                val[v] = sub[0] | sub[1]
        if len(val) == nh:
            return 0


def certify(E, basis):
    for A in combinations(basis, 3):
        q = propagate(E, A, set(basis) - set(A))
        if q:
            return (q, A)
    return None


def nextbases(E, basis):
    """Only a search heuristic. Each proposed basis is checked by spans."""
    for drop in basis:
        known = {x: x == drop for x in basis}
        while True:
            m = len(known)
            for e in E:
                sub = [known[i] for i in e if i in known]
                if len(sub) == 2 and sum(sub) < 2:
                    v = next((x for x in e if x not in known))
                    known[v] = any(sub)
                    if known[v]:
                        yield tuple(sorted(set(basis) - {drop} | {v}))
            if m == len(known):
                break


def cuts(E):
    from collections import Counter
    V = Counter((x for e in E for x in e))
    for c in range(3):
        (a, b) = [i for i in range(3) if i != c]
        S = {(e[a], e[b]): e for e in E}
        for (e, g) in combinations(E, 2):
            (u, v) = (e[a], e[b])
            (x, y) = (g[a], g[b])
            if u == x or v == y:
                continue
            if (u, y) not in S or (x, v) not in S:
                continue
            if any((V[t] != 2 for t in (u, v, x, y))):
                continue
            edges = {e, g, S[u, y], S[x, v]}
            yield (sorted({s[c] for s in edges}), sorted(set(E) - edges))


def gen(E, B, k):
    V = sorted(set((t for e in E for t in e)) - set(B))
    for add in combinations(V, k):
        known = set(B) | set(add)
        while True:
            m = len(known)
            for e in E:
                if len(set(e) & known) >= 2:
                    known.update(e)
            if len(known) == m:
                break
        if set(V) <= known:
            return add


def rectcheck(E):
    L = set(range(6)) - set((t for e in E for t in e))
    for (out, rest) in cuts(E):
        if len(out) != 4 or len(L) > 2:
            continue
        if not set(out) <= set((t for e in rest for t in e)):
            continue
        whole = gen(rest, (), 5 - len(L))
        if whole is None:
            continue
        more = gen(rest, out, 2 - len(L))
        if more is None:
            continue
        return (out, rest, whole, more)


def verify(verbose=False):
    """Every candidate pair must pass one of the four collision tests."""
    from collections import deque
    C = Counter()
    counts = term_counts()
    for ((p, x), (q, y)) in combinations(T.free, 2):
        if p != q:
            continue
        if any((a + b == 1 for (a, b) in zip(counts[x], counts[y]))):
            C['one occurrence'] += 1
            continue
        assert 6 <= x < y
        E = core(x, y)
        assert all((len(set(e)) == 3 for e in E))
        rect = rectcheck(E)
        if rect:
            (out, rest, whole, more) = rect
            rectangle = set(E) - set(rest)
            assert len(rectangle) == 4
            outside = {v for e in rest for v in e}
            inside = {v for e in rectangle for v in e}
            assert inside & outside == set(out)
            assert any((all((len(set((e[j] for e in rectangle))) == 2 for j in range(3) if j != i)) and set((e[i] for e in rectangle)) == set(out) and (len({e[:i] + e[i + 1:] for e in rectangle}) == 4) for i in range(3)))
            unused = set(range(6)) - (inside | outside)
            assert len(whole) + len(unused) <= 5 and len(more) + len(unused) <= 2
            assert spans(rest, whole, outside) and spans(rest, tuple(out) + more, outside)
            C['rectangle'] += 1
            if verbose:
                print(x, y, 'rectangle', out, whole, more)
            continue
        ix = tuple(range(6))
        queue = deque([ix])
        old = {ix}
        for step in range(300):
            B = queue.popleft()
            if len(B) == 6 and spans(E, B, range(6)):
                trial = certify(E, B)
                if trial:
                    ((kind, cell), active) = trial
                    assert len(set(active)) == 3 and set(active) <= set(B)
                    assert spans(E, B, [v for e in E for v in e])
                    assert propagate(E, active, set(B) - set(active)) == (kind, cell)
                    C['one active' if kind == 1 else 'Latin triangle'] += 1
                    if verbose:
                        print(x, y, kind, B, active, cell)
                    break
            for z in nextbases(E, B):
                if z not in old:
                    old.add(z)
                    queue.append(z)
        else:
            raise AssertionError((x, y))
    assert sum(C.values()) == 815
    return C
if __name__ == '__main__':
    import sys
    if '--edges' in sys.argv:
        for (i, e) in enumerate(edges):
            print(i + 6, *e)
    print(dict(verify('--certificates' in sys.argv)))
