"""Exact path and walk accounting for ordered-conflicts.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import lcm
from random import Random


def graph(n, edges, rng, stats):
    adj = [set() for _ in range(2*n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    V = [i for i in range(2*n) if adj[i]]
    if not V:
        return
    deg = {i: len(adj[i]) for i in V}
    scale = lcm(*(deg.values()))
    steps = {(i, j): scale//deg[i] for i in V for j in adj[i]}
    L = Q(2*n, min(deg.values()))
    bad = {}
    kap = Q(0)
    for i, j in edges:
        B = set()
        counts = Counter()
        for a, b in edges:
            if counts[a] >= (deg[a]+1)//2 or counts[b] >= (deg[b]+1)//2:
                continue
            if rng.randrange(3):
                B.update([(a, b), (b, a)])
                counts[a] += 1
                counts[b] += 1
        bad[i, j] = bad[j, i] = B
        kap = max(kap, max(Q(counts[v], deg[v]) for v in V))
    stats['asymmetric'] += int(any((f in bad[e]) != (e in bad[f])
                                    for e, f in product(edges, repeat=2)))
    powers = [{(a, b): int(a == b) for a, b in product(V, repeat=2)}]
    for _ in range(10):
        prev = powers[-1]
        powers.append({(a, b): sum(steps[a, v]*prev[v, b] for v in adj[a])
                       for a, b in product(V, repeat=2)})
    for k in (3, 5):
        total = sum(powers[2*k][a, a] for a in V)
        T = Q(total, scale**(2*k))
        S = Q(sum(powers[2*k-2][a, a] for a in V), scale**(2*k-2))
        assert S**(k-1) <= L*T**(k-1)
        marked = first = second = Q(0)
        # Work with R=D^-1 A. Along an x->z path of length k
        # the P-weight is sqrt(d_x/d_z) times the R-weight.
        for x in V:
            paths = [(x, 1, set())]
            for _ in range(k):
                paths = [(v, w*steps[u, v], A | bad[u, v])
                         for u, w, A in paths for v in adj[u]]
            for z, w, A in paths:
                H = powers[k][x, z]
                assert H
                for y in adj[x]:
                    if (y, x) in A:
                        back = powers[k-1][z, y]
                        marked += Q(w*steps[y, x]*back, scale**(2*k))
                        first += Q(w*steps[x, y]*H*deg[x], scale**(2*k+1)*deg[z])
                        second += Q(w*steps[y, x]*back*back*deg[z],
                                    H*scale**(2*k-1)*deg[y])
                        stats['marked paths'] += 1
        assert first <= k*kap*T
        assert second <= S
        assert marked**2 <= first*second
        assert (4*k*marked)**2 <= 16*k**3*kap*T*S
        stats['Cauchy checks'] += 1
        if n <= 3 or (len(edges) <= 8 and k <= 3):
            success = any_bad = direct = 0

            def visit(path, weight):
                nonlocal success, any_bad, direct
                if len(path) == 2*k+1:
                    if path[-1] != path[0]:
                        return
                    chain = list(zip(path, path[1:]))
                    success += weight
                    if any(chain[0] in bad[e] for e in chain[1:k+1]):
                        direct += weight
                    if any(f in bad[e] for i, e in enumerate(chain)
                           for j, f in enumerate(chain) if i != j):
                        any_bad += weight
                    return
                i = path[-1]
                for j in adj[i]:
                    visit(path+[j], weight*steps[i, j])
            for i in V:
                visit([i], 1)
            assert success == total
            assert Q(direct, scale**(2*k)) == marked
            assert any_bad <= 4*k*direct
            stats['direct closed walks'] += 1
    stats['graphs'] += 1


def thresholds(stats):
    for J in range(5, 151):
        k = 10*J+61
        assert k % 2 and k <= 2**(J+2)
        assert k*(2*k-1) % 2
        for delta in [Q(1, 2**J), Q(3, 2**(J+1))]:
            r = delta/(2**15*k**3)
            b = r**4/2**20
            assert r <= Q(1, 2**20)
            assert 26*b <= (r/80)**3
            assert 32*192/(delta*r**2) < 2**(k-1)
            ratio = 2048*k**3*4*r/delta
            assert ratio == Q(1, 4)
            assert (32/delta)*ratio**(k-1) < r*r/192
            assert 16*k**3*Q(16, 1024*k**3) == Q(1, 4)
            stats['scalar checks'] += 1


if __name__ == '__main__':
    rng = Random(647)
    stats = Counter()
    for n in range(2, 8):
        for p in (2, 4, 6, 8, 10):
            E = [(a, b) for a in range(n) for b in range(n, 2*n)
                 if rng.randrange(10) < p]
            graph(n, E, rng, stats)
    thresholds(stats)
    print(dict(stats))

