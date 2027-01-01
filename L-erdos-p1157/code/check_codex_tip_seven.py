"""Small exact checks of tip lists, the reshuffle, loads and template."""
from itertools import product, combinations
from collections import Counter, defaultdict
from random import Random

rng = Random(1071044)
stats = Counter()


def exact_pattern():
    # Coordinates are global point names. Each part uses four names.
    center = (0, 4, 8)
    pattern = (center, (1, 6, 10), (2, 4, 10), (2, 6, 9),
               (1, 7, 11), (3, 5, 11), (3, 7, 8))
    target = (0, 5, 9)
    assert all(len(set(e) & set(target)) <= 1 for e in pattern)
    valid = []
    for bits in product(range(2), repeat=7):
        degree = Counter(j for x, e in zip(bits, pattern) if x for j in e)
        if all(degree[k] % 2 == (k in target) for k in range(12)):
            valid.append(bits)
    assert valid == [(1,)*7]
    # An integral left-null vector separating the target over the rationals.
    # The free tip on the first triangle carries weight two.
    wt = {9: 2, 10: 1, 6: -1, 2: -1}
    assert all(sum(wt.get(k, 0) for k in e) == 0 for e in pattern)
    assert sum(wt.get(k, 0) for k in target) != 0
    stats["template masks"] += 128


def triangles(edges):
    xy = {(i, j): t for i, j, t in edges}
    xz = {(i, t): j for i, j, t in edges}
    yz = {(j, t): i for i, j, t in edges}
    assert len(xy) == len(xz) == len(yz) == len(edges)
    pages = []
    for i, j, t in edges:
        for (r, s), c in xy.items():
            if j != s or i == r or (r, t) not in xz:
                continue
            b = xz[r, t]
            assert j != b and c != t
            pages.append((i, b, c, r, j, t))
    return pages


def gram_norm(rows):
    return sum(sum(x*y for x, y in zip(a, b))**2 for a in rows for b in rows)


def test(edges, n):
    pages = triangles(edges)
    centers = {(b,c):x for x,b,c in edges}
    by_l, by_r = defaultdict(list), defaultdict(list)
    M = Counter()
    for i,b,c,r,j,t in pages:
        M[i,b,c] += 1
        by_l[i,b].append((c,r,j,t))
        by_r[i,c].append((b,r,j,t))
    for group in [by_l,by_r]:
        for records in group.values():
            assert all(len({rec[k] for rec in records}) == len(records)
                       for k in [1,2,3])
    for c in range(n):
        for cutoff in (1, 2, 3):
            I = {i for i in range(n) if len(by_r[i,c]) >= cutoff}
            B = {b for b in range(n) if (b,c) in centers}
            sub = {(i,j,t) for i,j,t in edges if i in I and j in B}
            first = [(i,j,t) for i,b,w,r,j,t in pages if i in I and w == c]
            assert len(first) == len(set(first)) and set(first) <= sub
            for i,b,w,r,j,t in triangles(sub):
                assert (b,c) in centers and len(by_r[i,c]) >= cutoff
                assert M[i,b,w] > 0
                stats["renewed triangles"] += 1
    counts, root = Counter(), Counter()
    for (b,c), x in centers.items():
        for i in range(n):
            for (v,r,j,t),(u,s,k,p) in product(by_l[i,b], by_r[i,c]):
                counts[x,u,v] += 1
                root[0,x] += 1
                root[1,u] += 1
                root[2,v] += 1
                if len({x,i,r,s}) == len({b,u,j,k}) == len({c,v,t,p}) == 4:
                    stats["injective"] += 1
    assert max(root.values(), default=0) <= n**4
    stats["assignments"] += sum(counts.values())
    stats["tables"] += 1
    A = range(n)
    rows = [[M[i,b,c] for b,c in product(A, repeat=2)] for i in A]
    norm = gram_norm(rows)
    P = [[sum(M[i,b,v]*M[i,u,c] for i in A)
          for u,v in product(A,repeat=2)] for b,c in product(A,repeat=2)]
    assert sum(v*v for row in P for v in row) == norm
    for x,u,v in product(A, repeat=3):
        value = sum(P[b*n+c][u*n+v] for i,b,c in edges if i == x)
        assert value == counts[x,u,v]
    assert sum(m*m for m in counts.values()) <= n*norm
    board = {(i,j):t for i,j,t in edges}
    words = Counter()
    for i,j,r,s in product(A,repeat=4):
        word = tuple(board.get((x,y)) for x in (i,j) for y in (r,s))
        if None not in word:
            words[word] += 1
    assert norm <= n*n*sum(m*m for m in words.values())


def main():
    exact_pattern()
    for n in range(2, 9):
        for step in range(12):
            table = {(x,y,(x+y) % n) for x,y in product(range(n),repeat=2)
                     if step == 0 or rng.randrange(6) < step % 5 + 1}
            test(table,n)
        if n in [2,4,8]:
            test({(x,y,x^y) for x,y in product(range(n),repeat=2)},n)
    print(dict(stats))


if __name__ == "__main__":
    main()
