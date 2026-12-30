"""Check the signed crossing obstruction in opposite-lifts.md section 6."""
from collections import Counter
from itertools import product
from check_codex_three_stars import create

tot = Counter()


def walsh(v):
    a = v[:]
    d = 1
    while d < len(a):
        for i in range(0, len(a), 2*d):
            for j in range(i, i+d):
                a[j], a[j+d] = a[j]+a[j+d], a[j]-a[j+d]
        d *= 2
    return a


def signing(a, m):
    flip = False
    if m % 2 == 0:
        flip = not ((a >> (2*m)) & 7)
        a = (a & ((1 << (2*m))-1)) | ((a >> (2*m+3)) << (2*m))
    w = bin(a).count("1")
    return (-1)**(int(flip)+w*(w-1)//2)


def restrictions(m):
    h = 2**(3*(m-1))
    for i, j in product(range(m), repeat=2):
        groups = [[], [], [], []]
        for a in range(4*h):
            groups[((a >> i) & 1)+2*((a >> (m+j)) & 1)].append(signing(a, m))
        for g in groups:
            assert len(g) == h
            spec = walsh(g)
            assert {v*v for v in spec} == ({h} if m % 2 else {9*h//2, h//2})
            tot["frozen Walsh coefficients"] += h


def actual():
    m = 2
    t = [[0, 1], [1, 0]]
    b = 32
    edges = [[], []]
    for i, j, x, y in product(range(2), range(2), range(b), range(b)):
        z, c = create(t, i, j, x, y)
        edges[c].append((b*i+x, b*j+y, b*t[i][j]+z))
    for e in edges:
        for pivot in range(3):
            board = {(p[(pivot+1) % 3], p[(pivot+2) % 3]): p[pivot] for p in e}
            inv = [dict() for _ in range(2*b)]
            ms = [dict() for _ in range(2*b)]
            for (x, y), s in board.items():
                inv[s][y] = x
                ms[s][x] = y
            links = {}
            for (x, y), d in board.items():
                nbrs = [(inv[s][y], ms[s][x]) for s in range(2*b)
                        if x in ms[s] and y in inv[s] and s != d]
                assert len(nbrs) == 15
                links[x, y] = set(t for t in nbrs if t in board)
                assert len(links[x, y]) == 7
                assert all(board[t] == d for t in links[x, y])
            for u, adj in links.items():
                assert all(links[v] | {v} == adj | {u} for v in adj)
                tot["actual positions"] += 1


def signs():
    n = 8
    for s in product([-1, 1], repeat=n):
        w = walsh(list(s))
        for d in range(n):
            col = [s[x ^ d] if x else 0 for x in range(n)]
            spec = walsh(col)
            for i, v in enumerate(spec):
                assert abs(v) >= 1
                assert v == (-1)**bin(i & d).count("1")*w[i]-s[d]
                tot["signed clique eigenvalues"] += 1


if __name__ == "__main__":
    actual()
    signs()
    for m in (3, 4, 5):
        restrictions(m)
    print(dict(tot))
