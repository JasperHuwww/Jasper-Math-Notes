"""Verify the pruned path counting and the conjugation channels in four-step-bases."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

rng = Random(1202)
counts = Counter()


def check_paths(m, partial):
    names = range(m)
    nxt, back, cell = {}, {}, {}
    rows, cols, syms = (rng.sample(range(m), m) for _ in range(3))
    for i, j in product(names, repeat=2):
        if partial and rng.random() < 0.15:
            continue
        z = syms[(rows[i]+cols[j]) % m]
        nxt[i, j] = z
        back[i, z] = j
        cell[j, z] = i
    adjacency = defaultdict(list)
    for (j, z), i in cell.items():
        for l, k in permutations(names, 2):
            if (i, l) not in nxt or (i, k) not in nxt:
                continue
            v, w = (j, nxt[i, l], nxt[i, k]), (l, k, z)
            adjacency[0, v].append((w, (j, z)))
            adjacency[1, w].append((v, (j, z)))
    simple = defaultdict(set)
    multiplicities = Counter()
    lost_row, lost_col = Counter(), Counter()
    for start in list(v for d, v in adjacency if not d):
        for step1, e in adjacency[0, start]:
            for step2, f in adjacency[1, step1]:
                for step3, g in adjacency[0, step2]:
                    for end, p in adjacency[1, step3]:
                        t = start[0], step1[2], step2[0], step3[2], end[0]
                        if len(set(t[::2])) < 3 or t[1] == t[3]:
                            lost_row[start] += 1
                            lost_col[end] += 1
                            continue
                        footprint = frozenset((e, f, g, p))
                        assert len(footprint) == 4
                        assert footprint not in simple[start, end]
                        simple[start, end].add(footprint)
                        multiplicities[t] += 1
    assert max(lost_row.values(), default=0) <= 4*m**3
    assert max(lost_col.values(), default=0) <= 4*m**3
    assert max(multiplicities.values(), default=0) <= m*(m-1)
    if not partial:
        assert len(multiplicities) == m*m*(m-1)**2*(m-2)
        assert set(multiplicities.values()) == {m*(m-1)}
    counts["removed"] += sum(lost_row.values())
    counts["simple"] += sum(multiplicities.values())
    for footprints in simple.values():
        sizes = Counter()
        for a, b in product(footprints, repeat=2):
            sizes[len(a ^ b)] += 1
        assert sizes[0] == len(footprints)
        counts["cross"] += len(footprints)**2-sizes[0]


def transpose(A):
    return list(zip(*A))


def multiply(A, B):
    Bt = transpose(B)
    return [[sum(x*y for x, y in zip(row, col)) for col in Bt] for row in A]


def channel(h, binary):
    # Compute h(h-1) times Phi-J.
    tags = range(h)
    pts = list(product(tags, repeat=2))
    symbols = rng.sample(tags, h)
    if binary:
        # Random bit permutation followed by XOR. Use only a few examples of
        # invertible linear parts for the norm calculation.
        k = h.bit_length()-1
        perm = rng.sample(range(k), k)
        c = rng.choice(tags)
        symbols = [c ^ sum(((u >> b) & 1) << a for a, b in enumerate(perm))
                   for u in tags]
    L = [[-((h-1) if i == j else 1) if (i == j) == (s == t) else 0
          for i, j in pts] for s, t in pts]
    for i, j in pts:
        for a in tags:
            u, v = ((i ^ a, j ^ a) if binary else ((i+a) % h, (j+a) % h))
            L[symbols[u]*h+symbols[v]][i*h+j] += h-1
    assert all(sum(row) == 0 for row in L)
    assert sum(x*x for row in L for x in row) == (h-2)*(h*(h-1))**2
    counts["channels"] += 1
    return L


if __name__ == "__main__":
    for m in (3, 4, 5, 6):
        for partial in (False, True):
            check_paths(m, partial)
    for h in (2, 3, 4, 5, 8):
        for binary in ((False, True) if h in (2, 4, 8) else (False,)):
            for _ in range(5):
                a, b, c, d = (channel(h, binary) for _ in range(4))
                path = multiply(multiply(transpose(d), c), multiply(transpose(b), a))
                energy = sum(x*x for row in path for x in row)
                cap = (h-2)*(h*(h-1))**8
                assert energy <= cap
                if binary:
                    assert energy == cap
                    counts["binary"] += 1
    print(dict(counts))
