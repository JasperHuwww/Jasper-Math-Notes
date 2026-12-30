"""Independent finite checks for ambient-peeling and ambient-networks.
Graphs are triples of ordered perfect matchings. No external packages.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from random import Random

from check_ambient_parity import rank


def matchings(V):
    if not V:
        yield ()
        return
    for i, v in enumerate(V[1:], 1):
        for rest in matchings(V[1:i]+V[i+1:]):
            yield ((V[0], v),)+rest


def representatives(n):
    """Quotient by permutations preserving the first matching."""
    L = list(matchings(tuple(range(n))))
    unseen = set(product(L, repeat=2))
    t = n//2
    roots = tuple((2*i, 2*i+1) for i in range(t))
    relabels = []
    for p in permutations(range(t)):
        for mask in range(1 << t):
            relabels.append(tuple((2*p[i//2]+(i % 2)) ^ ((mask >> (i//2)) & 1)
                                  for i in range(n)))
    while unseen:
        b, c = min(unseen)
        before = len(unseen)
        for f in relabels:
            def move(M):
                return tuple(sorted(tuple(sorted((f[u], f[v]))) for u, v in M))
            unseen.discard((move(b), move(c)))
        yield (roots, b, c), before-len(unseen)


def component(n, edges, start, removed=()):
    seen = {start}
    while True:
        old = len(seen)
        for j, (u, v) in enumerate(edges):
            if j not in removed and (u in seen or v in seen):
                seen.update((u, v))
        if old == len(seen):
            return frozenset(seen)


def signature(G):
    """Enumerate actual binary flows and their distinct edge columns."""
    n = 2*len(G[0])
    E = sum(G, ())
    rows = [sum(1 << i for i, e in enumerate(E) if v in e) for v in range(n)]
    flows = [f for f in range(1 << len(E))
             if all(bin(row & f).count("1") % 2 == 0 for row in rows)]
    assert len(flows) == 1 << (1+n//2)
    cols = [sum(((f >> j) & 1) << i for i, f in enumerate(flows)) for j in range(len(E))]
    labels = [tuple(cols[j] for j, e in enumerate(E) if v in e) for v in range(n)]
    assert max(Counter(labels).values()) <= 2
    assert all(len(set(s)) == 3 for s in labels)
    results = []
    for mask in range(1, 8):
        keys = sorted({s[k] for s in labels for k in range(3) if mask >> k & 1})
        rows = [sum(1 << keys.index(s[k]) for k in range(3) if mask >> k & 1)
                for s in labels if labels.count(s) == 1]
        A = rank(rows)
        forced = [c in keys and rank(rows+[1 << keys.index(c)]) == A for c in cols]
        if mask not in (1, 2, 4):
            assert not any(forced)
        results.append((A, tuple(forced)))
    return cols, results, labels


def close_side(n, E, side, i, j):
    """Return a smaller closed diagram, the new edge and the old index map."""
    k = i//(n//2)
    assert k == j//(n//2)
    idx = {v: t for t, v in enumerate(sorted(side))}
    link = tuple(sorted(idx[v] for a in (i, j) for v in E[a] if v in idx))
    assert len(link) == 2 and link[0] != link[1]
    result = []
    origin = []
    for a in range(3):
        ll = [(tuple(idx[v] for v in e), t) for t, e in enumerate(E)
              if t//(n//2) == a and all(v in idx for v in e)]
        if a == k:
            ll.append((link, -1))
        assert len(ll)*2 == len(side)
        ll.sort()
        result.append(tuple(e for e, _ in ll))
        origin.extend(t for _, t in ll)
    return tuple(result), origin.index(-1), origin


def paths(n, E, R, s):
    """All simple paths from s stopping when they leave R, by vertex masks."""
    def search(x, seen):
        if x not in R:
            yield seen
            return
        if seen >> x & 1:
            return
        for e in E:
            if x in e:
                yield from search(sum(e)-x, seen | (1 << x))
    return list(search(s, 0))


counts = Counter()


def check_core(n, E):
    """Check all one-boundary path pairs, including proper disconnected sets."""
    V = set(range(n))
    if n == 2:
        return
    for mask in range(1, (1 << n)-1):
        R = {x for x in V if mask >> x & 1}
        for v in R:
            adj = [sum(e)-v for e in E if v in e and sum(e)-v in R]
            if len(adj) != 2:
                continue
            A, B = [paths(n, [e for e in E if v not in e], R-{v}, u) for u in adj]
            assert any(a & b == 0 for a in A for b in B)
            counts['path tests'] += 1
    for u in V:
        for S in range(1, 8):
            edges = [e for j, e in enumerate(E) if S >> (j//(n//2)) & 1]
            for i in V-{u}:
                C = component(n, edges, i)
                assert component(n, [e for e in edges if u not in e], i) == C-{u}
            counts['last vertex tests'] += 1


@lru_cache(None)
def verify(G):
    E = sum(G, ())
    n = len(G[0])*2
    V = frozenset(range(n))
    cols, out, labels = signature(G)
    cuts = 0
    for i, j in combinations(range(len(E)), 2):
        side = component(n, E, 0, (i, j))
        assert (side != V) == (cols[i] == cols[j])
        if side == V:
            continue
        cuts += 1
        H, k, hk = close_side(n, E, side, i, j)
        J, r, jr = close_side(n, E, V-side, i, j)
        left = verify(H)
        right = verify(J)
        for (a, flags), (b, fb), (c, fc) in zip(out, left, right):
            assert a == b+c-int(fb[k] and fc[r])
            assert flags[i] == flags[j] == (fb[k] or fc[r])
            for ids, ff in [(hk, fb), (jr, fc)]:
                for p, t in enumerate(ids):
                    if t >= 0:
                        assert flags[t] == (ff[p] or (cols[t] == cols[i] and flags[i]))
            counts['cut rules'] += 1
    if not cuts:
        counts['cores'] += 1
        check_core(n, E)
        for mask, (a, flags) in enumerate(out, 1):
            edges = [e for j, e in enumerate(E) if mask >> (j//(n//2)) & 1]
            c = len({component(n, edges, x) for x in V})
            assert a == (n-c if n > 2 else 0)
    counts['all tested graphs'] += 1
    counts['all ranks'] += 7
    return out


def joined_example():
    G = (((0, 4), (1, 5), (2, 3), (6, 7)),
         ((0, 2), (1, 3), (4, 6), (5, 7)),
         ((0, 3), (1, 2), (4, 7), (5, 6)))
    assert [a for a, _ in verify(G)] == [3, 4, 6, 4, 6, 6, 6]


def affine_checks(G, rng):
    """Direct equations with one visible bit per class and one tag per triple.
    Use arbitrary shifts vanishing at all incident coordinates of the cell.
    """
    E = sum(G, ())
    n = 2*len(G[0])
    cols, results, labels = signature(G)
    names = sorted(set(cols))
    triples = sorted(set(labels))
    q = len(names)
    a = len(E)
    for _ in range(2):
        # The same shift at each appearance of an ordered class triple.
        Q = {s: (1 << (q+i)) | sum(rng.randrange(2) << j for j, c in enumerate(names)
                                    if c not in s) for i, s in enumerate(triples)}
        rows = [sum(1 << j for j, e in enumerate(E) if v in e) for v in range(n)]
        dim = q+len(triples)
        g = 1+n//2
        for mask, (A, _) in enumerate(results, 1):
            equations = []
            for v, s in enumerate(labels):
                sign = sum(1 << (j+a*names.index(cols[j])) for j, e in enumerate(E)
                           if v in e and mask >> (j//(n//2)) & 1)
                for u in range(dim):
                    equations.append((rows[v] << (a*u)) ^ (sign if Q[s] >> u & 1 else 0))
            assert a*dim-rank(equations) == g*dim-A
            counts['tagged systems'] += 1


if __name__ == "__main__":
    rng = Random(865932)
    joined_example()
    for n in (2, 4, 6, 8):
        totals = Counter()
        for G, multiplicity in representatives(n):
            if len(component(n, sum(G, ()), 0)) != n:
                continue
            verify(G)
            affine_checks(G, rng)
            totals['connected orbits'] += 1
            totals['connected fixed first matching'] += multiplicity
            if len(set(sum(G, ()))) == 3*n//2:
                totals['simple orbits'] += 1
        print(n, dict(totals))
    print(dict(counts))

