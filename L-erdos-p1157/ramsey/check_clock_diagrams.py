"""Exact generic polynomial and Boolean tests for clock-diagrams.md."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from random import Random

stats = Counter()
axes = range(3)
rng = Random(13930101)


def make_graph(data):
    n = len(data[0])
    adj = [[None]*3 for _ in range(2*n)]
    for c, p in enumerate(data):
        for v, w in enumerate(p):
            adj[v][c] = w+n
            adj[w+n][c] = v
    return adj


def components(G, deleted=(), colours=axes):
    rest = set(range(len(G))) - set(deleted)
    result = []
    while rest:
        q = [rest.pop()]
        for u in q:
            for c in colours:
                v = G[u][c]
                if v in rest:
                    q.append(v)
                    rest.remove(v)
        result.append(set(q))
    return result


def spherical(G):
    return sum(len(components(G, (), (i, (i+1) % 3))) for i in axes) == 2+len(G)//2


def insert(G, u, c, H):
    # Replace one edge by a split copy of H.
    n = len(G)
    B = [list(row) for row in G] + [[x+n for x in row] for row in H]
    v, a, b = G[u][c], n, n+H[0][c]
    B[u][c], B[a][c] = a, u
    B[v][c], B[b][c] = b, v
    return B


def reducible(G, comp, s, t, c):
    # Close a component. Repeatedly cancel a parallel pair and splice the rest.
    Q = {v: G[v][:] for v in comp}
    Q[s][c], Q[t][c] = t, s
    while len(Q) > 2:
        u = next((v for v in Q if len(set(Q[v])) < 3), None)
        if u is None:
            return False
        v, count = Counter(Q[u]).most_common(1)[0]
        assert count == 2
        k = next(i for i in axes if Q[u][i] != v)
        a, b = Q[u][k], Q[v][k]
        del Q[u], Q[v]
        Q[a][k], Q[b][k] = b, a
    return True


def classify(G):
    # Number of nontrivial arms to a second slot, or -1 if there is none.
    for u in range(1, len(G)):
        parts = components(G, (0, u))
        if len(parts) != sum(x != u for x in G[0]):
            continue
        bad, nontrivial = False, 0
        for C in parts:
            a = [i for i in axes if G[0][i] in C]
            b = [i for i in axes if G[u][i] in C]
            if len(a) != 1 or a != b:
                bad = True
                break
            c = a[0]
            nontrivial += not reducible(G, C, G[0][c], G[u][c], c)
        if not bad:
            return nontrivial
    return -1


def bits(x):
    while x:
        w = x & -x
        yield w.bit_length()-1
        x ^= w


@lru_cache(maxsize=16384)
def cubic_times_linear(y, z):
    # Store sorted variable multisets as monomials, in characteristic two.
    out = set()
    for a, b, c in product(bits(y), bits(y), bits(z)):
        term = tuple(sorted((a, a, b, c)))
        out.symmetric_difference_update((term,))
    return frozenset(out)


def symbolic(G):
    # Return postorder, edge identities, clock forms, quartic offsets and address classes.
    order, seen, tree = [0], {0}, {}
    E = [[None]*3 for _ in G]
    k = 0
    for v in order:
        for i, w in enumerate(G[v]):
            if E[v][i] is None:
                E[v][i] = E[w][i] = k
                k += 1
            if w not in seen:
                order.append(w)
                seen.add(w)
                tree[w] = i
    if len(seen) != len(G):
        return None
    ids = set(range(k))-{E[v][i] for v, i in tree.items()}
    clk = {e: 1 << j for j, e in enumerate(sorted(ids))}
    off = {e: frozenset() for e in ids}
    for v in reversed(order[1:]):
        u = tree[v]
        a, b, c = E[v][u], E[v][(u+1) % 3], E[v][(u+2) % 3]
        clk[a] = clk[b] ^ clk[c]
        off[a] = off[b] ^ off[c] ^ cubic_times_linear(clk[E[v][1]], clk[E[v][2]])
    a, b, c = E[0]
    assert clk[a] ^ clk[b] ^ clk[c] == 0
    poly = off[a] ^ off[b] ^ off[c] ^ cubic_times_linear(clk[b], clk[c])
    I = [[(clk[e[j]], clk[e[(j+1) % 3]], off[e[j]]) for j in axes] for e in E]
    return tree, E, ids, I, poly


def solve_binary(data):
    # Work only on addresses used by the diagram. A one in position 0 is constant.
    tree, E, free, I, _ = data
    labels = [set(col) for col in zip(*I)]
    pos = 1
    V = {}
    for e in sorted(free):
        for j in axes:
            for a in labels[j]:
                V[e, j, a] = 1 << pos
                pos += 1
    eq = []

    def read(v, i, j):
        return V[E[v][i], j, I[v][j]]

    for v in reversed(list(tree)):
        u = tree[v]
        p, w = (u+1) % 3, (u+2) % 3
        t = read(v, p, w) ^ read(v, w, p) ^ read(v, p, p)
        eq.append(t)
        A = [None]*3
        A[u] = read(v, p, p) ^ read(v, w, w)
        A[p] = t ^ read(v, p, u) ^ A[u]
        A[w] = t ^ read(v, w, u) ^ read(v, w, w)
        for j in axes:
            d = A[j] ^ read(v, p, j) ^ read(v, w, j) ^ 1
            for a in labels[j]:
                V[E[v][u], j, a] = V[E[v][p], j, a] ^ V[E[v][w], j, a] ^ d ^ (a == I[v][j])
    for i in axes:
        j = (i+1) % 3
        eq.append(read(0, i, i) ^ read(0, i, j) ^ read(0, j, i))
    # For both colours, a common row dependency with RHS one makes the system impossible.
    result = []
    for t in (0, 1):
        pivots = {}
        for f in eq:
            r = f ^ t
            while r > 1 and r.bit_length() in pivots:
                r ^= pivots[r.bit_length()]
            if r == 1:
                result.append(None)
                break
            if r:
                pivots[r.bit_length()] = r
        else:
            result.append(len(pivots))
    assert result[0] == result[1]
    return result[0]


def check(G):
    data = symbolic(G)
    if not data:
        return
    _, E, _, I, poly = data
    c = classify(G)
    hits = sum(I[0][j] == v[j] for v in I[1:] for j in axes)
    assert hits == (0 if c < 0 else 3-c)
    assert bool(poly) == (c != 0)
    rank = solve_binary(data)
    assert (rank is not None) == (c in (0, 2)), (G, c, rank)
    if c == 2:
        assert len(G) >= (18 if spherical(G) else 14)
    stats["connected"] += 1
    stats["arms "+str(c)] += 1
    stats["spherical"] += spherical(G)
    return rank


def partitions(n, start=1):
    if n == 0:
        yield ()
    for k in range(start, n+1):
        for p in partitions(n-k, k):
            yield (k,)+p


def cycle_reps(n):
    for p in partitions(n):
        for root in sorted(set(p)):
            other = list(p)
            other.remove(root)
            a = []
            for length in [root]+other:
                exp = len(a)
                a += list(range(exp+1, exp+length))+[exp]
            yield a


edge = [[1]*3, [0]*3]
grid = make_graph([[0, 1, 2], [1, 2, 0], [2, 0, 1]])
cube = [[v ^ (1 << j) for j in axes] for v in range(8)]


def examples():
    for H, cutoff in ((grid, 15), (cube, 19)):
        B = insert(insert(edge, 0, 0, H), 0, 1, H)
        assert check(B) == cutoff
        print("minimal graph", len(B)-1, "generic rank", cutoff)
        for _ in range(50):
            G = B
            for _ in range(rng.randrange(1, 5)):
                G = insert(G, rng.randrange(len(G)), rng.randrange(3), rng.choice((grid, cube, edge)))
            check(G)
    for H in (grid, cube):
        assert check(H) is None
        check(insert(H, 0, 2, cube))
    for _ in range(250):
        n = rng.randrange(7, 18)
        check(make_graph([rng.sample(range(n), n) for j in axes]))


if __name__ == "__main__":
    for n in range(1, 7):
        for p in cycle_reps(n):
            for r in permutations(range(n)):
                check(make_graph([range(n), p, r]))
    print("through l=11", sorted(stats.items()))
    examples()
    print("total", sorted(stats.items()))
