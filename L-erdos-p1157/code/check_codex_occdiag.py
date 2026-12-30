"""Finite accounting checks for occupied-diagonal.md. No limit assumptions."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from check_codex_pivots import partial_latin


def trial(n, E, counts, rng, dense):
    V = range(n)
    xy = {(i, j): t for i, j, t in E}
    xz = {(i, t): j for i, j, t in E}
    yz = {(j, t): i for i, j, t in E}
    assert len(E) == len(xy) == len(xz) == len(yz)
    I = {i for i in V if dense or rng.random() < .83}
    F = lambda p, i: int((p, i) in xy)
    G = lambda p, t: int((p, t) in xz)
    g = lambda p, t: 2*G(p, t)-1
    cols = {k: rng.randrange(2) if not dense else 0 for k in yz}
    links = defaultdict(lambda: defaultdict(list))
    for j, t in yz:
        x = yz[j, t]
        if x not in I:
            continue
        for a in I:
            if (a, t) not in xz or F(a, j):
                continue
            i = xz[a, t]
            if not F(x, i):
                continue
            v = xy[x, i]
            if G(a, v) or (j, v) in yz:
                continue
            links[a][j, cols[j, t]].append((t, i, x, v))
    by_jv = set()
    by_jw = set()
    for a, graph in links.items():
        diag = set()
        for arms in graph.values():
            assert len({x for t, i, x, v in arms}) == len(arms)
            assert len({i for t, i, x, v in arms}) == len(arms)
            for t, i, x, v in arms:
                assert (x, i) not in diag and F(x, i) and G(x, t)
                diag.add((x, i))
        for (j, colour), arms in graph.items():
            pos = hits = bias = triangles = 0
            for (t, i, x, v), (u, l, p, vp) in product(arms, repeat=2):
                counts['matching square cells'] += 1
                pos += F(p, i) == G(p, t)
                bias += 1-F(p, i)-G(p, t)
                if (p, i) in diag:
                    triangles += 1
                    assert F(p, i) == G(p, t) == 1
                if not F(p, i)*G(p, t):
                    continue
                hits += 1
                if t == u:
                    continue
                w = xy[p, i]
                if g(p, v) == g(x, w):
                    counts['charged angles'] += 1
                    continue
                assert (t, u, j, v) not in by_jv
                assert (t, u, j, w) not in by_jw
                by_jv.add((t, u, j, v))
                by_jw.add((t, u, j, w))
                J = {k for k in V if (k, t) in yz and (k, u) in yz and yz[k, u] in I}
                D = {k for k in J if g(yz[k, u], v) != g(yz[k, t], w)}
                assert j in D and F(p, j)
                counts['diagonal records'] += 1
                for k in J:
                    if not F(p, k):
                        continue
                    q = xy[p, k]
                    first = g(yz[k, u], v)
                    second = g(yz[k, u], vp)
                    third = -g(a, q)
                    last = g(yz[k, t], w)
                    assert (first != last) == (k in D)
                    if F(yz[k, u], j):
                        counts['mask flips charged'] += 1
                    elif first != second:
                        counts['prediction changes'] += 1
                    elif second != third or third != last:
                        counts['occupied tests charged'] += 1
                    else:
                        counts['clean endpoint tests'] += 1
                        assert k not in D
            assert pos == 2*hits+bias and pos >= triangles >= len(arms)
            counts['removal triangles'] += triangles
            counts['edge-disjoint triangles'] += len(arms)
    counts['systems'] += 1


if __name__ == '__main__':
    rng = Random(1157179)
    stats = Counter()
    for E in partial_latin(3):
        trial(3, E, stats, rng, True)
    for n in (7, 11, 16, 23, 31):
        for k in range(20):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            density = rng.uniform(.38, .68)
            E = [(p[i], q[j], r[(i+j) % n]) for i, j in product(range(n), repeat=2)
                 if rng.random() < density]
            trial(n, E, stats, rng, k % 2 == 0)
    print(dict(stats))

