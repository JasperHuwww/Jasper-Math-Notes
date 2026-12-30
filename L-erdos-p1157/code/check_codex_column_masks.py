"""Finite accounting checks for column-masks.md."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def partial(n, edges, cnt):
    data, xy, xz, yz = triangles(n, edges)
    positions = set()
    triples = set()
    for a, b, c, r, s, t in data.values():
        assert (a, b, s) not in positions
        assert (c, b, s) not in triples
        positions.add((a, b, s))
        triples.add((c, b, s))
        assert xy[a, s] == xy[r, b] == t and xy[r, s] == c
        d = 0
        mask = 0
        degree = 0
        for p in range(n):
            if (p, b) not in xy:
                continue
            z = xy[p, b]
            degree += 1
            I, L = (p, s) in xy, (s, z) in yz
            d += 1 if I == L else -1
            if I != L:
                continue
            mask += 1
            W = ((p, c) in xz) == ((a, z) in xz)
            valid = W == (L if (p, t) in xz else I)
            factored = ((p, c) in xz) == (((a, z) in xz) == I)
            assert valid == factored
            cnt['masked cells'] += 1
        assert 2*mask == degree + d
        cnt['triangle keys'] += 1
    cnt['systems'] += 1


def trial(n, rng, cnt):
    V = range(n)
    # A partial table of test labels X_as with column injections.
    T = {}
    for s in V:
        for a, z in enumerate(rng.sample(list(V), n)):
            if rng.randrange(5):
                T[a, s] = z
    masks = [{z for z in V if rng.randrange(3)} for s in V]
    K = max([1]+list(Counter((a, z) for (a, s), z in T.items()).values()))
    records = defaultdict(list)
    for (a, s), x in T.items():
        for j in V:
            if (a, j) in T and x in masks[s] & masks[j]:
                records[x].append((a, s, j, T[a, j]))
    tops = Counter()
    bottom = {}

    def sign(z, s):
        return 2*int(z in masks[s])-1

    def diag(e, z):
        return sign(z, e[1])*sign(z, e[2])

    for x, E in records.items():
        assert len(set((s, j) for a, s, j, z in E)) == len(E)
        for k in (1, 2):
            assert max(Counter((e[k], e[3]) for e in E).values()) <= K
        terms = [0]*16
        pairs = 0
        for e, h in product(E, repeat=2):
            a, s, j, z = e
            A, S, J, Z = h
            bits = sign(Z, s), sign(Z, j), sign(z, S), sign(z, J)
            vals = [1]
            for bit in bits:
                vals += [v*bit for v in vals]
            assert vals[-1] == diag(e, Z)*diag(h, z)
            for i, v in enumerate(vals):
                terms[i] += v
            if min(bits) < 0:
                continue
            pairs += 1
            key = s, j, S, J
            tops[key] += 1
            if key not in bottom:
                bottom[key] = [w for w in V
                               if T.get((w, s)) in masks[S] & masks[J]
                               and T.get((w, j)) in masks[S] & masks[J]]
            assert a in bottom[key]
        assert sum(terms) == 16*pairs
        cnt['compatible pairs'] += pairs

        table = {(s, j): z for a, s, j, z in E}
        col = list({j for s, j in table})
        row = list({s for s, j in table})
        if min(len(row), len(col)) < 3:
            continue
        for _ in range(90):
            r = rng.sample(row, 3)
            c = rng.sample(col, 3)
            cyc = [(r[(i+d) % 3], c[i]) for i in range(3) for d in (0, 1)]
            if not all(key in table for key in cyc):
                continue
            cycle = [(None, s, j, table[s, j]) for s, j in cyc]
            val = 1
            for i, e in enumerate(cycle):
                val *= diag(e, e[3])
                for h in cycle[:i]:
                    val *= diag(e, h[3])*diag(h, e[3])
            assert val == 1
            cnt['six cycles'] += 1

    for (s, j, S, J), v in tops.items():
        l, r = bottom[s, j, S, J], bottom[S, J, s, j]
        assert v <= min(len(l), len(r))
        cnt['double extensions'] += v*len(l)*len(r)
        cnt['column quadruples'] += 1
    cnt['tables'] += 1


def main():
    cnt = Counter()
    rng = Random(5462087)
    for n in range(1, 4):
        for edges in partial_latin(n):
            partial(n, edges, cnt)
    for n in range(4, 11):
        for _ in range(12):
            rows, cols = (rng.sample(range(n), n) for _ in range(2))
            edges = [(p, s, (rows[p] + cols[s]) % n) for p, s in product(range(n), repeat=2)
                     if rng.randrange(2)]
            partial(n, edges, cnt)
            trial(n, rng, cnt)
    print(dict(cnt))


if __name__ == '__main__':
    main()
