"""Finite checks for maximum.tex and the multi-direction argument in metric.tex."""
from collections import Counter
from itertools import combinations, product
from math import isqrt
from random import Random


def subsets(a):
    for i in range(len(a) + 1):
        for s in combinations(a, i):
            yield frozenset(s)


def closure(edges, seed):
    used = set(seed)
    while True:
        old = len(used)
        for e in edges:
            if len(e - used) <= 1:
                used.update(e)
        if old == len(used):
            return frozenset(used)


def generation(vertices, edges):
    return next(len(seed) for seed in subsets(vertices) if closure(edges, seed) == vertices)


def test_patterns(edges, stats):
    for pattern in subsets(edges):
        if not pattern:
            continue
        deg = Counter(x for e in pattern for x in e)
        inner = frozenset(x for x in deg if deg[x] >= 2)
        b = sum(0 < len(e & inner) < 3 for e in pattern)
        full = generation(frozenset(deg), pattern)
        stats['patterns'] += 1
        for core in subsets(inner):
            sub = [e for e in pattern if e <= core]
            base = generation(core, sub)
            p = len(inner - core)
            assert 15 * (full - base) <= 10 * (len(deg) - len(core)) - p - b
            stats['fringe'] += 1


def arithmetic(stats):
    for a in (6, 9):
        for k in range(100, 50100):
            target = 2*a*k//3
            root = isqrt(target)
            u = root + (root*root != target) + 6
            u += (3-u) % 6
            assert (u-12)**2 <= target <= (u-6)**2 and u % 6 == 3
            ell = (k+3-u)//3
            h = k-ell
            assert ell >= 0 and h <= (u*(u-1)//6 if a == 6 else u*u//9)
            assert u+3*ell <= k+3
            stats['templates'] += 1
        for d in range(3, 80):
            u = (1 << d)-1 if a == 6 else 3 << d
            h = u*(u-1)//6 if a == 6 else u*u//9
            ell = (h+3-u)//2
            k = h+ell
            assert ell >= 0 and k+2 <= u+3*ell <= k+3
            assert (u-6)**2 <= 2*a*k//3 <= (u+6)**2
            stats['powers'] += 1


def binary(stats):
    for d in range(1, 7):
        q = 2**d
        for b in range(q+1):
            t = q+b
            actual = sum((x ^ y) < t for x in range(t) for y in range(t))
            assert actual == q*q+3*b*b and (3*t)**2 <= 12*actual
            stats['binary'] += 1
    for m in range(3, 7):
        for j in range(1, m):
            for i in range(j):
                # Full leading-bit classes, which include all reduced echelon cosets.
                X = [x for x in range(1 << j, 2 << j) if not (x & (1 << i))]
                Y = list(range(1 << i, 2 << i))
                for x, y in product(X, Y):
                    assert y < x < (x ^ y)
                    stats['echelon'] += 1


def words(stats):
    # Direct collision count on cyclic groups with two generators per position,
    # including a nonzero translation of the generating set.
    rng = Random(122138)
    for n in (4, 5, 6, 7, 9):
        cells = {(x, y) for x, y in product(range(n), repeat=2) if rng.randrange(3)}
        T = (1, 2, n-1)
        g_set = list(product(T, repeat=4))
        for _ in range(12):
            u, v = [rng.choices(range(3), k=4) for _ in range(2)]
            bins, sh = Counter(), Counter()
            for g in g_set:
                dx, dy = [sum(w[i]*(g[i]-T[0]) for i in range(4)) % n for w in (u,v)]
                sh[dx, dy] += 1
                bins.update(((x+dx) % n, (y+dy) % n) for x,y in cells)
            total = sum(vv*vv for vv in bins.values())
            assert total*n*n >= (len(g_set)*len(cells))**2
            marks = sum(sh[p]*sh[q]*sum(((x+p[0]-q[0]) % n, (y+p[1]-q[1]) % n) in cells
                                         for x,y in cells) for p,q in product(sh,repeat=2))
            assert marks == total
            stats['collisions'] += 1
        for _ in range(15):
            # Two-letter line, with either one or both positions wildcard.
            J = rng.choice([(0,), (1,), (0,1)])
            pivot = J[0]
            V = [rng.choices(range(3), k=2) for _ in range(2)]
            g0, gp = rng.choice(g_set), rng.choice(g_set)
            seen = set()
            for a,b in cells:
                for pair in product(T,repeat=2):
                    g = list(g0)
                    g[2*pivot:2*pivot+2] = pair
                    H = [x-y for x,y in zip(g,gp)]
                    shift = [sum(H[2*i+j] for i in J) for j in range(2)]
                    A, B = [(seed+sum(H[2*i+j]*w[j] for i in range(2) if i not in J
                                     for j in range(2))) % n for seed,w in zip((a,b),V)]
                    key = (A, B, (B+shift[0]) % n, (B+shift[1]) % n)
                    assert key not in seen
                    seen.add(key)
                    stats['atom'] += 1


def main():
    stats = Counter()
    fano = {frozenset((i,j,i ^ j)) for i,j in combinations(range(1,8),2)}
    latin = {frozenset((i,j+3,(i+j)%3+6)) for i,j in product(range(3),repeat=2)}
    for template in (fano,latin):
        test_patterns(template,stats)
    arithmetic(stats)
    binary(stats)
    words(stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
