"""Finite accounting for local-diagonals.md. No removal constant is used."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from random import Random

from check_codex_crossed_partitions import words, four_cycles


def profiles(S):
    maps = [{}, {}, {}, {}, {}]
    for (a, b, c, d), (x, y, z) in S.items():
        for table, (i, j, v) in zip(maps, ((a, b, x), (c, d, x), (a, c, y),
                                         (b, d, y), (a, d, z))):
            assert table.setdefault((i, j), v) == v
    F, G, H, I, J = maps
    R = Counter(F.values()) + Counter(G.values())
    T = Counter(H.values()) + Counter(I.values())
    side = lambda P, k: Counter((ij[k], z) for ij, z in P.items())
    ra, ta, ua = [side(P, 0) for P in (F, H, J)]
    rd, td, ud = side(G, 1), side(I, 1), side(J, 1)
    sizes = {k: (ra[a, x], ta[a, y], ua[a, z], rd[d, x], td[d, y], ud[d, z])
             for k, (x, y, z) in S.items() for a, b, c, d in [k]}
    return sizes, R, T, maps


def bin_index(v, L):
    j = 0
    while v < 1:
        v *= L**6
        j -= 1
    while v >= L**6:
        v /= L**6
        j += 1
    return j


def select(n, S, L, stats):
    sizes, R, T, _ = profiles(S)
    failures = Counter()
    groups = defaultdict(list)
    for k, (x, y, z) in S.items():
        v = sizes[k]
        failed = False
        for start in [0, 3]:
            for i, j in product(range(start, start+3), repeat=2):
                if v[i] > L*v[j]:
                    failures['ratio', i, j] += 1
                    failed = True
        for i, u in ((0, R[x]), (3, R[x]), (1, T[y]), (4, T[y])):
            if n*v[i] > L*u:
                failures['upper', i] += 1
                failed = True
            if u > L*n*v[i]:
                failures['lower', i] += 1
                failed = True
        if not failed:
            assert R[x] <= L**3*T[y] and T[y] <= L**3*R[x]
            groups[bin_index(Fraction(T[y], n), L)].append(k)
    for name, val in failures.items():
        assert L*val <= n**3*(1+(name[0] == 'lower'))
    stats["discard tests"] += sum(failures.values())
    msum = nsum = 0
    for j, g in groups.items():
        low = Fraction(L)**(6*j)
        high = low*L**6
        M = sum(t for t in T.values() if low*n <= t < high*n)
        N = sum(t for t in R.values() if low*n <= t*L**3 and t < high*n*L**3)
        msum += M
        nsum += N
        assert len(g)*n <= L**2*M*N
        fine = [u for k in g for u in sizes[k]]
        assert max(fine) <= min(fine)*L**14
        stats['bins'] += 1
    assert msum <= 2*n*n and nsum <= 4*n*n
    left = sum(map(len, groups.values()))
    assert left*left <= 8*n**3*L**2*max(map(len, groups.values()), default=0)


def test_lifts(n, S, stats, exact=0):
    if not S:
        return
    sizes, R, T, maps = profiles(S)
    F, G, H, I, J = maps
    U = max(max(row) for row in sizes.values())
    table = {}
    col = defaultdict(set)
    load = Counter(S.values())
    faces = [{} for _ in range(4)]
    for key, cell in S.items():
        a, b, c, d = key
        x, y, z = cell
        assert table.setdefault((x, y), z) == z
        col[b].add(((a, x), (d, y)))
        for pos, proj in enumerate(faces):
            subkey = key[:pos]+key[pos+1:]
            assert subkey not in proj
            proj[subkey] = cell
    assert sum(map(len, col.values())) == len(S)
    for pair in combinations(range(3), 2):
        assert len({(e[pair[0]], e[pair[1]]) for e in load}) == len(load)
    assert max(load.values()) <= n*U**2
    assert len(set(J.values()))*min(load.values()) <= n**2*U
    marked = sum(four_cycles(g) for g in col.values())
    simple = four_cycles(set().union(*col.values()))
    assert len(S)**4 <= n**7 * marked
    assert marked <= U*simple
    o = words(n, {ij: [z] for ij, z in table.items()})
    j = words(n, {ij: [z] for ij, z in J.items()})
    Ne = sum(v*v for v in o.values())
    Nj = sum(v*v for v in j.values())
    assert simple <= sum(v*j[k] for k, v in o.items())
    assert simple**2 <= Ne*Nj and Nj <= n**5*U**3
    assert len(S)**8 <= Ne*n**19*U**5

    # Test all new tuples, including coincidences, against the four lookups.
    img = Counter()
    sets = set()
    for key in product(range(n), repeat=4):
        cells = tuple(proj.get(key[:pos]+key[pos+1:]) for pos, proj in enumerate(faces))
        if None in cells:
            continue
        a, b, c, d = key
        x, X, y, Y = F[a, b], G[c, d], H[a, c], I[b, d]
        assert cells[0][:2] == (X, Y) and cells[3][:2] == (x, y)
        assert cells[1] == (X, y, J[a, d]) and cells[2] == (x, Y, J[a, d])
        if x == X or y == Y:
            assert len(set(cells)) == 1
            stats["collapsed"] += 1
        else:
            assert len(set(cells)) == 4
            assert sum(len(set(z)) for z in zip(*cells)) <= 7
            sets.add(frozenset(cells))
            stats["genuine"] += 1
        img[cells] += 1
    assert sum(img.values()) >= len(S)
    assert max(img.values()) <= n*U**3
    assert len(img) <= len(load) + 24*len(sets)
    stats['quadruple lists'] += 1
    stats['four-sets'] += len(sets)
    if exact:
        r = exact
        assert len(S) == n**3 and U*r == n
        assert marked == n**5 == U*simple
        assert min(img.values()) == max(img.values()) == n*U**3
        assert Ne == r**5
        D = Counter(e for four in sets for e in four)
        for e, v in load.items():
            first = sum(m for w, m in o.items() if w[0] == e[2])
            assert first == r**3
            # At a fixed first corner count its r^2 rectangles with word weights.
            O = sum(o[e[2], table[e[0], y], table[x, e[1]], table[x, y]]
                    for x, y in product(range(r), repeat=2))
            assert O == r**3 and D[e] == r-1
            assert v*(1+D[e])**2 == n**3 and O**2*v**3 == n**9
            stats['sharp cells'] += 1


def main():
    stats = Counter()
    rng = Random(96711)
    for n in (1, 2, 4, 8):
        for r in (1, 2, 4, 8):
            if r > n:
                continue
            S = {(a, b, c, a ^ b ^ c): ((a ^ b) % r, (a ^ c) % r, (b ^ c) % r)
                 for a, b, c in product(range(n), repeat=3)}
            test_lifts(n, S, stats, exact=r)
            for _ in range(7):
                T = {k: v for k, v in S.items() if rng.randrange(3)}
                if T:
                    test_lifts(n, T, stats)
                    select(n, T, 2, stats)
    for n in range(3, 10):
        for _ in range(9):
            S = {}
            for a, b, c in product(range(n), repeat=3):
                d = (a+b-c) % n
                if rng.randrange(3):
                    S[a, b, c, d] = ((a+b) % n, (a-c) % n, (a+d) % n)
            test_lifts(n, S, stats)
            select(n, S, 2, stats)
    print(dict(stats))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
