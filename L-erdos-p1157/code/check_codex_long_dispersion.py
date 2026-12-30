"""Variable-degree accounting and transpose doubling for long-dispersion §§5–6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product, permutations
from random import Random

from check_codex_matched_paths import grid


def counts(n, E):
    _, _, H, adj = grid(n, E)
    N = sum(sum(len(set(q)) for q in zip(*S)) <= 7 for S in combinations(E, 4))
    rect = Counter((H[a, b], H[a, d], H[c, b], H[c, d])
                   for a, b, c, d in product(range(n), repeat=4)
                   if (a, b) in H and (a, d) in H and (c, b) in H and (c, d) in H)
    ordinary = sum(v*v for v in rect.values())
    transposed = sum(v*rect[a, c, b, d] for (a, b, c, d), v in rect.items())
    mixed = sum(len(set(adj[v]) & set(adj[w]))**2 for v in adj for w in adj)
    assert transposed == mixed
    return N, ordinary, transposed


def test(n, E, stats):
    if not E:
        return
    N, ordinary, trans = counts(n, E)
    dual = [(x, d+n, t+n) for x, t, d in E]
    N2, O2, tr2 = counts(2*n, E+dual)
    assert N2 == 2*N and tr2 == 2*(ordinary + trans) and O2 == tr2
    if ordinary > trans:
        stats["strict transpose difference"] += 1
    _, _, H, adj = grid(n, E)
    V = list(adj)
    deg = {v: len(adj[v]) for v in V}
    pi = {v: Q(deg[v], n**3) for v in V}
    assert max(pi.values()) <= Q(1, n*n)
    assert set(H) <= set(V)
    def walk(f):
        return {v: sum(f[w] for w in adj[v])/deg[v] for v in V}

    def mass(f):
        return sum(f[v]*pi[v] for v in V)

    for L, k in product({1, 2, n}, {1, max(2, n//2)}):
        def heavy(v, w):
            return len(set(adj[v]) & set(adj[w])) >= L
        ell = {u: Q(sum(not heavy(v, w) for v in adj[u] for w in adj[u]), deg[u]**2)
               for u in V}
        T = {v: {} for v in V}
        light = Counter()
        for v in V:
            for w in V:
                common = set(adj[v]) & set(adj[w])
                if heavy(v, w):
                    T[v][w] = sum(Q(1, deg[v]*deg[u]) for u in common)
                elif min(deg[v], deg[w]) >= k:
                    light[v, w] = sum(Q(1, deg[v]*deg[u]) for u in common if deg[u] >= k)
                    assert light[v, w] <= Q(L, k*k)
                    assert light[v, w] <= L*pi[w]*Q(n**3, k**3)
                    stats["unpruned endpoint bounds"] += 1
        for v in V:
            for w in V:
                assert pi[v]*T[v].get(w, 0) == pi[w]*T[w].get(v, 0)
        f = {v: Q(1) for v in V}
        spent = 0
        for j in range(5):
            f2 = {v: f[v]**2 for v in V}
            g = walk(f2)
            assert mass(g) == mass(f2)
            fn = {v: sum((f[w]*a for w, a in T[v].items()), Q(0)) for v in V}
            assert all(0 <= fn[v] <= f[v] for v in V)
            loss = mass({v: g[v]*ell[v] for v in V})
            spent += loss
            assert 2*(mass(f2)-mass({v: fn[v]**2 for v in V})) >= loss
            assert (j+1)*loss <= spent <= 2
            f = fn
            stats["weighted powers"] += 1
    stats["boards"] += 1


def main():
    stats, rng = Counter(), Random(1200377)
    for n in range(2, 7):
        group = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        if n == 6:
            pi = list(permutations(range(3)))
            group = [(i, j, pi.index(tuple(p[k] for k in q))) for i, p in enumerate(pi)
                     for j, q in enumerate(pi)]
        for _ in range(6):
            test(n, [e for e in group if rng.randrange(3) == 1], stats)
        if n <= 4:
            test(n, group, stats)
    assert stats["strict transpose difference"] > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
