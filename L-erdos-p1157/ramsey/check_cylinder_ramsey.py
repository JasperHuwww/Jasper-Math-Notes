"""Finite accounting for cylinder-ramsey.md. No asymptotic removal test."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from random import Random

rng = Random(1157297)
counts = Counter()


def inspect(blocks, t, n):
    blocks = list(blocks)
    r = len(blocks[0])
    assert len(set(blocks)) == len(blocks)
    u = r-t+2
    roots = defaultdict(set)
    for S in combinations(range(n), t-2):
        inc = defaultdict(list)
        for i, block in enumerate(blocks):
            if set(S) <= block:
                for a in permutations(sorted(block-set(S)), 2):
                    inc[a].append(i)
        if not inc:
            continue
        load = max(map(len, inc.values()))
        entries = {}
        used = defaultdict(set)
        groups = defaultdict(list)
        for (x, s), cand in sorted(inc.items()):
            i = rng.choice(cand)
            z = rng.choice(sorted(blocks[i]-set(S)-{x, s}))
            edges = (('xs', x, s), ('xz', x, z), ('sz', s, z))
            bad = set().union(*(used[e] for e in edges))
            col = next(h for h in range(len(bad)+1) if h not in bad)
            assert col <= 3*(load*(u-2)-1)
            for e in edges:
                used[e].add(col)
            groups[col, z].append((x, s))
            entries[x, s] = i
        assert sum(map(len, groups.values())) == len(inc)
        counts.update(links=1, entries=len(inc))
        multi = Counter()
        for (col, z), tab in groups.items():
            assert len({x for x, s in tab}) == len(tab) == len({s for x, s in tab})
            for (x, s), (y, a) in permutations(tab, 2):
                if (x, a) not in entries or (y, s) not in entries:
                    continue
                i, j, k, l = [entries[key] for key in ((x, s), (y, a), (x, a), (y, s))]
                counts['double_cross'] += 1
                if len(blocks[i] & blocks[j]) > t-1:
                    multi['original', x, s] += 1
                    counts['original_overlap'] += 1
                    continue
                assert len({x, s, y, a, z}) == 5
                assert not {i, j} & {k, l}
                if k == l:
                    multi['common', x, s] += 1
                    counts['cross_overlap'] += 1
                    continue
                key = tuple(sorted((i, j, k, l)))
                assert len(set(key)) == 4
                U = set().union(*(blocks[v] for v in key))
                assert len(U-set(S)) <= 4*u-5 and len(U) <= 4*(r-t)+t+1
                roots[key].add(S)
                multi['witness', key] += 1
                counts['valid'] += 1
        for key, m in multi.items():
            if key[0] == 'original':
                assert m <= (u-1)*load*u*(u-1)
            elif key[0] == 'common':
                assert m <= load*u
            else:
                assert m <= 24*u**5
    assert max(map(len, roots.values()), default=0) <= comb(r, t-2)
    counts['sets'] += len(roots)


for n, t, r in [(9, 2, 3), (12, 2, 4), (13, 2, 5), (10, 3, 4), (12, 3, 5), (10, 4, 5)]:
    pool = list(map(frozenset, combinations(range(n), r)))
    for rep in range(12):
        inspect(rng.sample(pool, min(len(pool), (rep+1)*n)), t, n)

# A lifted Steiner quadruple system over F_2^4 supplies honest linear links.
inspect([frozenset((a, b, c, a^b^c)) for a, b, c in combinations(range(16), 3)
         if a^b^c > c], 3, 16)

for q in (2, 3, 4, 5, 6, 8, 11):
    for d in range(4):
        k = d+1
        coeff = [rng.randrange(q) for _ in range(k)]
        def val(s):
            return sum(c*pow(s, i, q) for i, c in enumerate(coeff)) % q
        V = [val(i) for i in range(q)]
        Js = [J for j in range(k) for J in combinations(range(k), j)]
        fibers = Counter()
        for p in product(range(q), repeat=k):
            s = sum(p) % q
            actual = sum((-1)**(k-len(J)+1)*V[sum(p[i] for i in J) % q] for J in Js) % q
            assert V[s] == actual
            for i in range(k):
                fibers[i, p[:i]+p[i+1:], s] += 1
            counts['differences'] += 1
        assert len(fibers) == k*q**k and set(fibers.values()) == {1}
        counts['fibers'] += len(fibers)

# Uniform cyclic character detection and the finite bin certificate.
for q in range(2, 31):
    for v in range(1, q):
        assert sum(4*min(a*v%q, (-a*v)%q) >= q for a in range(q))*3 >= q
        counts['cyclic'] += 1
    for d in range(4):
        M = 2**(d+1)-1
        bins = 16*M
        for _ in range(100):
            pieces = [rng.randrange(q) for _ in range(M)]
            v = sum(pieces) % q
            w = sum(a*bins//q for a in pieces) % bins
            if 4*min(v, q-v) >= q:
                assert 8*min(w, bins-w) >= bins
            if 8*min(w, bins-w) >= bins:
                assert v != 0
            counts['bins'] += 1
assert min(counts[k] for k in ('valid', 'original_overlap', 'cross_overlap')) > 0
print(dict(counts))
