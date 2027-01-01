"""Integer comparisons for prism-pages and independent exact pattern checks."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

from check_shared_pin import raw, tables

stats = Counter()


def norm2(A):
    return sum(v*v for v in A.values())


def gram(rows):
    out = Counter()
    for cnt in rows.values():
        for u, v in product(cnt, repeat=2):
            out[u, v] += cnt[u]*cnt[v]
    return out


def audit(n, T):
    entry = {(j, u): x for x, j, u in T}
    other = {(x, j): u for x, j, u in T}
    owner = {(x, u): j for x, j, u in T}
    R = range(n)
    H, _ = raw([(j, u, x) for x, j, u in T])
    cubes = sum(norm2(count) for count in H.values())
    pages = defaultdict(Counter)
    for a, j, u in product(R, repeat=3):
        if (j, u) in entry and (a, u) in owner and (a, j) in other:
            pages[owner[a, u], other[a, j]][entry[j, u]] += 1
    assert max([sum(cnt.values()) for cnt in pages.values()] + [0]) <= n
    J = gram(pages)
    L, V = defaultdict(Counter), defaultdict(Counter)
    C, rebuilt = Counter(), Counter()
    for a, h in product(R, repeat=2):
        jp = [(owner[a, z], owner[h, z]) for z in R if (a, z) in owner and (h, z) in owner]
        up = [(other[a, b], other[h, b]) for b in R if (a, b) in other and (h, b) in other]
        for pair in jp:
            L[pair][a, h] += 1
        for pair in up:
            V[pair][a, h] += 1
        for (j, k), (u, w) in product(jp, up):
            C[(j, u), (k, w)] += 1
    for (p, q), weight in C.items():
        if p in entry and q in entry:
            rebuilt[entry[p], entry[q]] += weight
    assert rebuilt == J
    G, H = gram(L), gram(V)
    assert norm2(G) == norm2(H) == cubes
    assert sum(v*H[k] for k, v in G.items()) == norm2(C)
    assert norm2(J) <= n*n*norm2(C) <= n*n*cubes
    assert all(sum(J[x, s] for s in R) <= n**3 for x in R)
    stats["strict comparison"] += int(norm2(J) < n*n*cubes)
    stats["orientations"] += 1


def branch(x, s, prefix):
    b, c = prefix+'b', prefix+'c'
    slots = []
    for i, t in enumerate((x, s)):
        a, j, u = (prefix+str(i)+p for p in 'aju')
        slots.extend([(t, j, u), (a, b, u), (a, j, c)])
    return slots


def rational_rank(columns, vertices):
    basis = {}
    for c in columns:
        row = [Fraction(int(v in c)) for v in vertices]
        for i in range(len(row)):
            if row[i] == 0:
                continue
            if i not in basis:
                basis[i] = [z/row[i] for z in row]
                break
            row = [z-row[i]*w for z, w in zip(row, basis[i])]
    return len(basis)


def pattern(double, step=False):
    cert = [('x', 'y', 'z')] + branch('x', 's', 'a')
    if double:
        cert += [(j, x, u) for x, j, u in branch('y', 't', 'b')]
        owners = [('s', 'p', 'z'), ('u', 't', 'z'), ('s', 't', 'w')]
        target = ('s', 't', 'z')
    else:
        if step:
            cert = [('x','y','z'), ('x','i','k'), ('s','j','k')]
            cert += [(j, x, u) for x, j, u in branch('i', 'j', 'a')]
        owners = [('s', 'p', 'z'), ('s', 'y', 'w')]
        target = ('s', 'y', 'z')
    cols = cert + owners
    vertices = sorted(set(v for slot in cols for v in slot))
    assert all(len(set(e) & set(f)) <= 1 for e in cols for f in cols if e != f)
    assert all(len({i for e in cols for i in range(3) if v == e[i]}) == 1 for v in vertices)
    r = rational_rank(cols, vertices)
    assert rational_rank(cols+[target], vertices) == r+1
    masks = [sum(1 << vertices.index(v) for v in slot) for slot in cols+[target]]
    sums = [0]
    for m in masks[:-1]:
        sums.extend([h ^ m for h in sums])
    assert [i for i, v in enumerate(sums) if v == masks[-1]] == [(1 << len(cert))-1]
    stats["binary subsets"] += len(sums)
    print("length, pattern order, rational ranks", len(cert), len(vertices), r, r+1)


if __name__ == "__main__":
    pattern(False)
    pattern(False, True)
    pattern(True)
    for n, T in tables():
        for i in range(3):
            audit(n, [e[i:]+e[:i] for e in T])
        stats["tables"] += 1
    print(sorted(stats.items()))
