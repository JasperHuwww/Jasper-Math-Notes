"""Exact finite accounting in centre-descent.md. No asymptotic inference."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def sign(flag):
    return 2 * int(flag) - 1


def fourth(rows):
    return sum(sum(x*y for x, y in zip(l, r))**2 for l, r in product(rows, repeat=2))


def trial(n, edges, cnt, boxes):
    V = range(n)
    data, xy, xz, yz = triangles(n, edges)
    ts = list(data.values())
    for inds in [(0, 1, 4), (1, 2, 4), (2, 5, 4)]:
        assert len({tuple(tr[j] for j in inds) for tr in ts}) == len(ts)

    def g(p, z):
        return sign((p, z) in xz)

    def f(p, s):
        return sign((p, s) in xy)

    def h(s, z):
        return sign((s, z) in yz)

    for a, b, c, r, s, t in ts:
        assert xy[a, s] == xy[r, b] == t
        assert yz[s, c] == r
        for p in V:
            active = (p, b) in xy
            x = g(p, t)
            ur = f(p, b)*g(p, xy[r, b])
            assert 2*active*f(p, s)*x == f(p, s)*x + f(p, s)*ur
            cnt['full row expansions'] += 1
            if not active:
                continue
            z = xy[p, b]
            y = g(r, z)
            j = -f(p, s) if x == 1 else -h(s, z)
            dual = -h(s, z) if y == 1 else -f(p, s)
            W = g(p, c)*g(a, z)
            ua = f(p, s)*g(p, xy[a, s])
            uc = h(s, z)*g(yz[s, c], z)
            v = g(p, xy[a, s])*h(s, xy[p, b])
            assert -2*j == f(p, s) + h(s, z) + ua - v
            assert -2*j - (f(p, s)+h(s, z)+f(p, s)*x+uc) == -h(s, z)*(x+y)
            assert x == y or j == dual
            bad = W == -1 and j == -1
            assert (-j*W != 1-W-j) == bad
            assert (W < -j) == bad
            cnt['active test cells'] += 1
            cnt['failed comparisons'] += bad
            cnt['angle exceptions'] += x == y
    cnt['triangles'] += len(ts)
    cnt['systems'] += 1
    if not boxes:
        return

    G = [[[g(p, xy[a, s]) if (a, s) in xy else 0
           for s in V] for p in V] for a in V]
    H = [[[h(s, xy[p, b]) if (p, b) in xy else 0
           for s in V] for p in V] for b in V]
    u4 = sum(fourth([[arr[p][s]*f(p, s) for s in V] for p in V]) for arr in G)
    v4 = sum(fourth([[A[p][s]*B[p][s] for s in V] for p in V])
             for A, B in product(G, H))

    def rect(A):
        return [sum(arr[p][s]*arr[q][s]*arr[p][t]*arr[q][t] for arr in A)
                for p, q, s, t in product(V, repeat=4)]

    rg, rh = rect(G), rect(H)
    assert v4 == sum(x*y for x, y in zip(rg, rh))
    assert v4*v4 <= sum(x*x for x in rg)*sum(x*x for x in rh)
    assert u4*u4 <= n**4*sum(x*x for x in rg)
    cnt['octahedron pairs'] += 1


def main():
    cnt = Counter()
    rng = Random(539021)
    for n in range(1, 4):
        for edges in partial_latin(n):
            trial(n, edges, cnt, True)
    for n in range(4, 13):
        for rep in range(20):
            rows, cols = (rng.sample(range(n), n) for _ in range(2))
            edges = [(p, s, (rows[p] + cols[s]) % n) for p, s in product(range(n), repeat=2)
                     if rng.randrange(3) != 0]
            trial(n, edges, cnt, rep < 2)
    print(dict(cnt))


if __name__ == '__main__':
    main()
