"""Integer tests of latin-catalan.md and the cuts in latin-biregular.md."""
from collections import Counter
from itertools import product, combinations
from math import comb
from random import Random

from check_codex_latin_tensors import octs
from check_codex_crossing_rank import rank

rng = Random(197412)
stats = Counter()


def pairings(items):
    if not items:
        yield ()
    else:
        for i in range(1, len(items)):
            for rest in pairings(items[1:i]+items[i+1:]):
                yield ((items[0], items[i]),)+rest


def cross(M):
    return any(i < j < k < l for (i, k), (j, l) in combinations(M, 2))


def cat(h):
    return comb(2*h, h)//(h+1)


def poly_test():
    P, last, summed = [1], [], []
    for m in range(18):
        summed += [0]
        summed = [v+(-1)**m*u for v, u in zip(summed, P)]
        assert summed[0] == m+1
        assert sum(v*w*cat(i+j) for i, v in enumerate(summed)
                   for j, w in enumerate(summed)) == m+1
        Q = [0]+P
        for i, v in enumerate(P):
            Q[i] -= v*(2 if m else 1)
        for i, v in enumerate(last):
            Q[i] -= v
        P, last = Q, P
        stats["kernel polynomials"] += 1


def test_paths(n, H, top):
    labels = sorted(set(H.values()))
    up = {(x, s): y for (x, y), s in H.items()}
    down = {(y, s): x for (x, y), s in H.items()}
    edges = [sum(x == i for x, y in H) for i in range(n)]
    edges += [sum(y == i for x, y in H) for i in range(n)]
    regular = max(edges) == min(edges)
    raw = octs(n, H)
    for h in range(1, top+1):
        good = 0
        for M in pairings(tuple(range(2*h))):
            ids = {pos: i for i, pair in enumerate(M) for pos in pair}
            order = [ids[j] for j in range(2*h)]
            count = 0
            for values in product(labels, repeat=h):
                for start in range(n):
                    pos = start
                    for j, a in enumerate(order):
                        pos = (down if j % 2 else up).get((pos, values[a]))
                        if pos is None:
                            break
                    count += pos == start
            if cross(M):
                assert count**4 <= raw*n**(4*h-1)
                stats["crossing path sums"] += 1
            else:
                good += 1
                if regular:
                    assert count == n*edges[0]**h
                    stats["planar regular sums"] += 1
        assert good == cat(h)


def wedges(a):
    q = 2*a+1
    inputs = list(combinations(range(q), a))
    outputs = list(combinations(range(q), a+1))
    D = []
    for i in range(q):
        D.append([[(-1)**B.index(i) if i in B and tuple(j for j in B if j != i) == A else 0
                   for A in inputs] for B in outputs])
    return D


def test_wedge(a):
    D = wedges(a)
    q, b = 2*a+1, len(D[0])
    for x, y in product(range(b), repeat=2):
        for left in (True, False):
            z = sum((T[x][i]*T[y][i] if left else T[i][x]*T[i][y])
                    for T in D for i in range(b))
            assert z == (a+1)*(x == y)
            stats["isotropy entries"] += 1
    for _ in range(12):
        c = [rng.randrange(-2, 3) for _ in range(q)]
        M = [[sum(s*T[i][j] for s, T in zip(c, D)) for j in range(b)] for i in range(b)]
        assert rank(M) == (comb(2*a, a) if any(c) else 0)
        stats["wedge ranks"] += 1


def cuts(m, n, graph, delta_num):
    # delta = delta_num/4. Exhaust every rectangle in this small block.
    e, extra = divmod(n, m)
    left = [e+(i < extra) for i in range(m)]
    right = list(reversed(left))
    assert min(min(sum(x == i for x, y in graph), sum(y == i for x, y in graph))
               for i in range(m))*16 >= delta_num*m
    sides = [set(i for i in range(m) if bit >> i & 1) for bit in range(2**m)]
    for U, V in product(sides, repeat=2):
        t = sum(x in U and y in V for x, y in graph)
        if min(len(U), len(V))*64 >= delta_num*m:
            assert 8*t >= delta_num*len(U)*len(V)
        defect = sum(left[i] for i in U)+sum(right[i] for i in V)-n
        # Test the stronger rational demand xi*m/(ell+1) before taking floors.
        assert 8*64*64*(e+1)*t >= delta_num**3*m*defect
        stats["bipartite cuts"] += 1


if __name__ == "__main__":
    poly_test()
    for a in range(4):
        test_wedge(a)
    for m in range(2, 8):
        cuts(m, m+1+m//2, list(product(range(m), repeat=2)), 4)
    for n in range(2, 7):
        H = {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)}
        for deg in {n, n-1, n//2}:
            test_paths(n, {xy: z for xy, z in H.items() if z < deg}, 4 if n <= 4 else 3)
        test_paths(n, {xy: z for xy, z in H.items() if rng.randrange(3)}, 3)
    H = {(2*i+x, 2*j+y): 2*((i+j) % 3)+(x+y+(i == 0 and j == 1)) % 2
         for i, j in product(range(3), repeat=2) for x, y in product(range(2), repeat=2)}
    test_paths(6, H, 3)
    print(dict(stats))
