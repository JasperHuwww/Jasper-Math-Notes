"""Check sparse duplication, coordinate loads and the bare arrays."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def bare(l, m, k, h):
    # Disjoint internal and outer coordinates in each part.
    E = {(l*h+j*k+v, j*h+a, v*h+a)
         for j, v, a in product(range(m), range(k), range(h))}
    E |= {(i*h+a, m*h+i*k+v, v*h+a)
          for i, v, a in product(range(l), range(k), range(h))}
    E |= {(i*h+a, j*h+a, k*h+i*m+j)
          for i, j, a in product(range(l), range(m), range(h))}
    assert len(E) == h*(l*m+m*k+l*k)
    for i in range(3):
        pairs = defaultdict(list)
        for e in E:
            pairs[e[i]].append((e[(i+1) % 3], e[(i+2) % 3]))
        occupied = {t for L in pairs.values() for t in L}
        assert len(occupied) == len(E)
        for L in pairs.values():
            for (p, s), (q, t) in permutations(L, 2):
                assert (p, t) not in occupied or (q, s) not in occupied
    return E


def duplicate(n, h, start, stats):
    if not start:
        return
    levels = {(1, 1, 1): {((r,), (s,), (t,)) for r, s, t in start}}
    for sizes in product((1, 2), repeat=3):
        family = levels[sizes]
        w = sum(sizes)
        assert len(family) <= n**(h+w-1)
        loads = Counter(tuple(group[0][q] for group, q in zip(entry, (0, 1, h-1)))
                        for entry in family)
        assert max(loads.values()) <= n**(h+w-4)
        stats['families'] += 1
        stats['arrays'] += len(family)
        for idx in range(3):
            if sizes[idx] == 2:
                continue
            buckets = defaultdict(list)
            for entry in family:
                key = list(entry)
                key[idx] = ()
                buckets[tuple(key)].append(entry[idx][0])
            assert len(buckets) <= n**(h+w-2)
            result = set()
            for key, choices in buckets.items():
                for x, y in product(choices, repeat=2):
                    entry = list(key)
                    entry[idx] = (x, y)
                    result.add(tuple(entry))
            assert len(result)*n**(h+w-2) >= len(family)**2
            larger = list(sizes)
            larger[idx] += 1
            assert levels.setdefault(tuple(larger), result) == result
            stats['duplications'] += 1
    for R, S, T in levels[2, 2, 2]:
        if all(len(set(A[0]+A[1])) == 2*h for A in [R, S, T]):
            stats['distinct arrays'] += 1
        assert all(cell in start for cell in product(R, S, T))


def run(n, E, h, rng, stats):
    arcs, xy, xz, yz = triangles(n, E)
    roots = defaultdict(list)
    for a, b, c, r, s, t in arcs.values():
        roots[a, b, c].append((r, s, t))
    start = set()
    for (a, b, c), entries in roots.items():
        for group in permutations(entries, h):
            R, S, T = tuple(zip(*group))
            assert len(set(R)) == len(set(S)) == len(set(T)) == h
            assert all(xy[r, s] == c and xz[r, t] == b and yz[s, t] == a
                       for r, s, t in group)
            start.add((R, S, T))
    duplicate(n, h, start, stats)
    duplicate(n, h, {cell for cell in start if rng.randrange(3)}, stats)
    stats['systems'] += 1


def main():
    stats = Counter()
    rng = Random(865412)
    for n in range(1, 4):
        for E in partial_latin(n):
            run(n, E, 2, rng, stats)
    for h in (2, 3):
        for l, m, k in product((1, 2), repeat=3):
            E = bare(l, m, k, h)
            run(1+max(max(e) for e in E), E, h, rng, stats)
        for n in (4, 8, 16):
            for _ in range(8):
                E = [(x, s, x^s) for x, s in product(range(n), repeat=2)
                     if rng.randrange(2)]
                run(n, E, h, rng, stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
