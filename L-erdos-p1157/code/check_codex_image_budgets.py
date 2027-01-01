"""Integer checks for binary-completion and image-budgets."""
from collections import Counter
from itertools import permutations, product
from math import factorial
from random import Random

rng = Random(11571200)


def triple_completion():
    triples = list(permutations(range(8), 3))
    # Enumerate ordered independent images of the basis of F_2^3.
    matrices = [(u, v, w) for u, v, w in permutations(range(1,8), 3)
                if u^v != w]
    assert len(matrices) == 168
    prefixes = Counter((u,v) for u,v,w in matrices)
    assert len(prefixes) == 42 and set(prefixes.values()) == {4}
    # Each successful prefix gives one of four completions, otherwise
    # restart. Compare probabilities in units of 1/(64*168).
    assert 168//4 + 64-len(prefixes) == 64
    maps = []
    for u,v,w in matrices:
        for b in range(8):
            f = [b ^ (u if x&1 else 0) ^ (v if x&2 else 0) ^
                 (w if x&4 else 0) for x in range(8)]
            assert len(set(f)) == 8 and f[0]^f[1]^f[2]^f[3] == 0
            maps.append(f)
    for i,j,k in triples:
        freq = Counter((f[i],f[j],f[k]) for f in maps)
        assert len(freq) == len(triples) and set(freq.values()) == {4}
    return len(maps), len(maps)*len(triples)


def conjugate_pairs():
    seen = 0
    for h in (4,5,6):
        group = list(permutations(range(h)))
        der = [p for p in group if all(p[i] != i for i in range(h))]
        # One representative per cycle type.
        reps = {}
        for p in der:
            lengths = []
            unused = set(range(h))
            while unused:
                i = min(unused)
                n = 0
                while i in unused:
                    unused.remove(i)
                    i = p[i]
                    n += 1
                lengths.append(n)
            reps[tuple(sorted(lengths))] = p
        for p in reps.values():
            law = [Counter() for _ in range(h*h)]
            for a in group:
                for i,j in product(range(h), repeat=2):
                    law[h*a[i]+a[j]][a[p[i]],a[p[j]]] += 1
            for i,j in product(range(h), repeat=2):
                counts = law[h*i+j]
                outside = [counts[u,v] for u,v in product(range(h), repeat=2)
                           if (u == v) == (i == j) and {i,j}.isdisjoint({u,v})]
                assert len(set(outside)) == 1
                size = h if i == j else h*(h-1)
                err = sum(abs(size*counts[u,v]-len(group))
                          for u,v in product(range(h), repeat=2)
                          if (u == v) == (i == j))
                assert err*(h-1) <= 8*size*len(group)
                seen += 1
    return seen


def make_moves(h):
    axis = list(range(h))
    a,b,c = [rng.sample(axis,h) for _ in range(3)]
    H = [tuple(c[(a[x]+b[y])%h] for x in axis) for y in axis]
    return H


def cube(h, d):
    moves = [make_moves(h) for i in range(d)]
    inv = [[tuple(p.index(y) for y in range(h)) for p in field] for field in moves]
    # Direct Gram from its sparse columns.
    gram_square = 0
    for x in product(range(h),repeat=d):
        column = Counter(tuple(inv[i][a][moves[i][b][x[i]]] for i in range(d))
                         for a,b in product(range(h),repeat=2))
        gram_square += sum(v*v for v in column.values())
    sums = [0]*d
    total = 0
    for a,b,c,e in product(range(h),repeat=4):
        value = 1
        for z, H in enumerate(moves):
            V = inv[z]
            f = sum(V[a][H[b][V[c][H[e][i]]]] == i for i in range(h))
            sums[z] += f*f
            value *= f
        total += value
    assert total == gram_square
    for z, H in enumerate(moves):
        # The table with coordinates (input,output) has letter equal
        # to the matching index. Count the paired rectangles directly.
        T = [[next(a for a in range(h) if H[a][x] == y) for y in range(h)]
             for x in range(h)]
        words = Counter((T[x][y],T[x][v],T[u][y],T[u][v])
                        for x,y,u,v in product(range(h),repeat=4))
        assert sums[z] == sum(w*w for w in words.values())
    assert total*total <= h**(2*d-4)*sums[0]*sums[1]
    return h**4


def multiply(X,Y):
    columns = list(zip(*Y))
    return [[sum(a*b for a,b in zip(row,col)) for col in columns] for row in X]


def pivot_moments(h):
    # Marked coordinate centered, other coordinate unrestricted.
    first, second = make_moves(h), make_moves(h)
    n = h*h
    moments = {k:[[0]*n for _ in range(n)] for k in (2,3)}
    for perm in permutations(range(h)):
        P = [[0]*n for _ in range(n)]
        for a,x,y in product(range(h), repeat=3):
            old = perm[a]
            col = h*x+y
            for u in range(h):
                P[h*u+second[a][y]][col] += h*(u == first[old][x])-1
        # P is h^2 times the move on the centered type.
        G = multiply(list(zip(*P)),P)
        power = G
        for k in (2,3):
            power = multiply(power,G)
            for i,row in enumerate(power):
                for j,v in enumerate(row):
                    moments[k][i][j] += v
    for k,H in moments.items():
        # Independent Schur-norm test with small constants on these
        # instances, not the much larger inclusion-exclusion majorant.
        assert max(sum(abs(x) for x in row) for row in H) <= 40*h**(3*k)*factorial(h)
        assert all(sum(row) == 0 for row in H)
    return 2*factorial(h)


if __name__ == "__main__":
    print("affine maps and triple images", triple_completion())
    print("conjugation rows", conjugate_pairs())
    print("cube words", sum(cube(h,d) for d in (2,3,4) for h in range(3,8)))
    print("Gram powers", sum(pivot_moments(h) for h in (3,4,5)))
