"""Finite diagnostics for matching-depth and one-source-nineteen."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_codex_negative_capacity import gram
from check_codex_word_mass import varied_table

stats = Counter()


def matrix(n, f):
    return [[f(x, y) for y in range(n)] for x in range(n)]


def total(a):
    return sum(map(sum, a))


def hs(a):
    return sum(z*z for row in a for z in row)


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def check_step(n, tab, a, gamma):
    H = {(y, z): x for x, y, z in tab}
    G = {(x, z) for x, y, z in tab}
    dx = Counter(x for x, y, z in tab)
    dy = Counter(y for x, y, z in tab)
    bound = Q(1, 2)+gamma
    a = matrix(n, lambda x, s: a[x][s] if max(dx[x], dx[s]) <= n*bound else Q())
    records = [(x, s, y, t, z) for (y, z), x in H.items() for t in range(n)
               if (s := H.get((t, z))) is not None]
    b = matrix(n, lambda *_: Q())
    for x, s, y, t, z in records:
        b[y][t] += a[x][s]/n
    assert total(b) == sum(a[x][s]*sum((x, z) in G and (s, z) in G
                                       for z in range(n))/n
                           for x, s in product(range(n), repeat=2))
    assert hs(b) <= hs(a)
    for y, t in product(range(n), repeat=2):
        if not b[y][t]:
            continue
        ratios = [a[x][s]/b[y][t] for x, s, u, v, _ in records
                  if (u, v) == (y, t)]
        assert sum(ratios) == n
        stats["conditional pivot laws"] += 1
        stats["nonconstant positive ratios"] += int(len(set(ratios)-{0}) > 1)
    c = matrix(n, lambda y, t: 4*b[y][t] if max(dy[y], dy[t]) <= n*bound else Q())
    scale = [min(1, 1/sum(row)) if sum(row) else 1 for row in c]
    out = matrix(n, lambda y, t: scale[y]*scale[t]*c[y][t])
    assert max(map(sum, out)) <= 1
    assert total(c)-total(out) <= 2*sum(max(0, sum(row)-1) for row in c)
    assert hs(out) <= (4*bound)**2*hs(a)
    assert trace(out) <= 4*bound*trace(a)
    stats["strict clippings"] += int(total(c) > total(out))
    stats["steps"] += 1
    return out, b


def check_push(n, tab, a, b):
    # Compare explicit base sums and contraction. Keep all pivot blocks.
    sq = Q()
    F = {(x, y) for x, y, z in tab}
    G = {(x, z) for x, y, z in tab}
    H = {(y, z) for x, y, z in tab}
    all_cells = Counter()
    retained = Counter()
    for x, y, z in tab:
        for s, t in product(range(n), repeat=2):
            wt = a[x][s]*b[y][t]
            all_cells[s, t, z] += wt
            if ((s, y) not in F and (x, t) not in F and (s, t) in F
                    and (s, z) in G and (t, z) in H and (s, t, z) not in tab):
                retained[s, t, z] += wt
    for z in range(n):
        partial = {x: y for x, y, v in tab if v == z}
        for s, t in product(range(n), repeat=2):
            entry = sum(a[x][s]*b[y][t] for x, y in partial.items())
            assert entry == all_cells[s, t, z]
            sq += entry**2
    assert sq <= n*min(hs(a), hs(b))
    assert sum(retained.values())**2 <= len(retained)*sq
    stats["positive induced targets"] += sum(bool(v) for v in retained.values())
    stats["two-axis pushes"] += 1


def split(stem, start, end):
    cycle = [stem+"r"+str(i) for i in [0, 1, 2, 3, 0]]
    path = [start]+[stem+"s"+str(i) for i in [1, 2, 3]]+[end]
    w = [stem+"p"+str(i) for i in range(4)]
    return [(v[i+i%2], w[i], v[i+1-i%2])
            for v in (cycle, path) for i in range(4)]


def rank(cols, letters):
    pivot = {}
    for c in cols:
        vec = [Q(int(x in c)) for x in letters]
        for j in range(len(vec)):
            if not vec[j]:
                continue
            if j in pivot:
                vec = [a-vec[j]*b for a, b in zip(vec, pivot[j])]
            else:
                pivot[j] = [x/vec[j] for x in vec]
                break
    return len(pivot)


def verify_pattern(edges, cost):
    letters = sorted(set.union(*map(set, edges)))
    assert all(len(set(e)) == 3 for e in edges)
    assert sum(len(set(col)) for col in zip(*edges)) == len(letters)
    assert all(len(set(e) & set(f)) <= 1 for i, e in enumerate(edges)
               for f in edges[:i])
    target = ("s", "t", "z")
    assert target not in edges
    r = rank(edges, letters)
    assert r == len(edges) == rank(edges+[target], letters)
    needed = sum(rank(edges[:i]+edges[i+1:]+[target], letters) == r
                 for i in range(len(edges)))
    assert needed == cost
    stats["unique required slots"] += needed
    return len(letters)


def main():
    pattern = split("A", "x", "s")+split("B", "i", "j")
    pattern += [("i", "y", "a"), ("j", "t", "a"), ("x", "y", "z"),
                ("s", "p", "z"), ("u", "t", "z"), ("s", "t", "w")]
    assert verify_pattern(pattern, 19) == 33
    for l in range(2, 6):
        pts = ["x"]+["m"+str(i) for i in range(1, l)]+["s"]
        edges = sum((split("A"+str(i), pts[i], pts[i+1]) for i in range(l)), [])
        edges += [("x", "t", "z"), ("s", "p", "z"), ("s", "t", "w")]
        assert verify_pattern(edges, 8*l+1) == 12*l+5
    rng = Random(1159)
    for n in range(2, 8):
        for run in range(15):
            density = rng.uniform(.46, .95)
            tab = [e for e in varied_table(n, rng) if rng.random() < density]
            g = gram(n, tab)
            a = matrix(n, lambda i, j: Q(g[i, j], n**4))
            r = [sum(row) for row in a]
            scale = max(r)
            if scale:
                a = matrix(n, lambda i, j: a[i][j]/scale)
            for _ in range(3):
                out, b = check_step(n, tab, a, rng.choice([Q(1, 4), Q(1, 2)]))
                check_push(n, tab, a, b)
                tab = [(y, z, x) for x, y, z in tab]
                a = out
    print(dict(stats))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
