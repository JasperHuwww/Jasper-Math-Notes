"""Exact finite checks for triple-joins.md and grid-entropy.md.
The last scaling example is numerical only. No analytic or homology tests.
"""
from collections import Counter
from itertools import combinations, product
from math import exp, log, fsum
from check_cyclic_subsquares import chein, binary, bose, divisions
from check_prism_chart import direct, symmetric, quaternion


def components(vertices, edges):
    par = {a: a for a in vertices}

    def find(a):
        while a != par[a]:
            par[a] = par[par[a]]
            a = par[a]
        return a

    for a, b in edges:
        par[find(b)] = find(a)
    return len({find(a) for a in par})


def heisenberg(p):
    def mul(g, h):
        x, y, z = g
        a, b, c = h
        return ((x+a) % p, (y+b) % p, (z+c+x*b) % p)

    group = list(product(range(p), repeat=3))
    rows = [tuple(mul(g, (t, t*t % p, 0)) for t in range(p)) for g in group]
    for i in range(p):
        assert len({w[i] for w in rows}) == len(group)
    for i, j in combinations(range(p), 2):
        assert components(group, ((w[i], w[j]) for w in rows)) == p*p
    for i, j, k in combinations(range(p), 3):
        assert components(group, ((w[i], w[h]) for w in rows for h in (j, k))) == 1
    print("Heisenberg", p, "checked all pair and triple joins")


def grids(t):
    m = len(t)
    _, div = divisions(t)
    for x0, y0, y1, y2 in product(range(m), repeat=4):
        z0, z2 = t[x0][y0], t[x0][y1]
        x1, x2 = div[y2][z0], div[y2][z2]
        z1 = t[x1][y1]
        if t[x2][y0] != z1:
            continue
        x, y, z = (x0, x1, x2), (y0, y1, y2), (z0, z1, z2)
        slots = tuple((x[i], y[(i+s) % 3], z[(i+2*s) % 3])
                      for s in (0, 1) for i in range(3))
        assert all(t[a][b] == c for a, b, c in slots)
        shape = tuple(len(set(a)) for a in (x, y, z))
        assert len(set(shape)) == 1
        assert len(set(slots)) == (1, 3, 6)[shape[0]-1]
        if shape[0] == 2:
            i, = (i for i in range(3) if x[i] == x[(i+1) % 3])
            assert y[i] == y[(i+2) % 3] and z[(i+1) % 3] == z[(i+2) % 3]
            assert all(slots[(i+j) % 3] == slots[3+(i+1-j) % 3] for j in range(3))
        if shape[0] == 3:
            assert all(sum(a == b for a, b in zip(slots[i], slots[j]))
                       == int(i < 3 <= j) for i, j in combinations(range(6), 2))
        yield tuple(a*m+b for a, b, _ in slots)


def check(name, t, group=False):
    m = len(t)
    words = list(grids(t))
    assert len(set(words)) == len(words)
    deg = [w for w in words if len(set(w)) < 6]
    assert len(deg) == 3*m**3-2*m*m
    assert sum(len(set(w)) == 1 for w in deg) == m*m
    marginal = Counter(w[0] for w in words)
    for i in range(6):
        assert Counter(w[i] for w in words) == marginal
        assert Counter(w[i] for w in deg) == {a: 3*m-2 for a in range(m*m)}
    for i, j in combinations(range(6), 2):
        pairs = {(w[i], w[j]) for w in deg}
        assert components(range(m*m), pairs) == (m if i < 3 <= j else 1)
        if i < 3 <= j:
            assert len(pairs) == m**3
        else:
            assert len(pairs) == 3*m**3-2*m*m
    for i, j, k in combinations(range(6), 3):
        assert components(range(m*m), ((w[i], w[h]) for w in deg for h in (j, k))) == 1
    if group:
        comm = sum(t[i][j] == t[j][i] for i, j in product(range(m), repeat=2))
        assert len(words) == m*m*comm
        assert len(set(marginal.values())) == 1
    print(name, m, len(words), len(deg), min(marginal.values()), max(marginal.values()))
    return words


def scale(m, words):
    # Simultaneous scaling of a shared one-cell potential.
    u = [0.]*(m*m)
    for step in range(3000):
        wt = [exp(fsum(u[a] for a in w)) for w in words]
        rows = [0.]*(m*m)
        for w, v in zip(words, wt):
            rows[w[0]] += v
        err = max(abs(v*m*m-1) for v in rows)
        if err < 1.e-12:
            break
        u = [x-log(v*m*m)/6 for x, v in zip(u, rows)]
    assert err < 1.e-12
    h = -fsum(v*log(v) for v in wt)
    sigma = (fsum((x+h/6)**2 for x in u)/(m*m))**.5
    assert abs(h+6*fsum(u)/(m*m)) < 1.e-10
    assert log(3*m**3-2*m*m) < h < log(len(words))-1.e-9
    print("numerical", m, "iterations", step, "residual", err,
          "effective size", exp(h), "sd", sigma)


def cyclic(m):
    return [[(i+j) % m for j in range(m)] for i in range(m)]


if __name__ == "__main__":
    for p in (5, 7):
        heisenberg(p)
    examples = [("C"+str(m), cyclic(m), True) for m in range(2, 8)]
    examples.extend([("S3", symmetric(3), True), ("Q8", quaternion(), True),
                     ("C2xC3", direct(cyclic(2), cyclic(3)), True),
                     ("S3xC2", direct(symmetric(3), cyclic(2)), True),
                     ("Chein", chein(), False), ("Fano", binary(7), False),
                     ("PG15", binary(15), False), ("Bose15", bose(5), False)])
    switched = cyclic(6)
    for i in (0, 3):
        switched[i][0], switched[i][3] = switched[i][3], switched[i][0]
    examples.append(("switch6", switched, False))
    total = deg = 0
    for name, t, group in examples:
        words = check(name, t, group)
        total += len(words)
        deg += 3*len(t)**3-2*len(t)**2
        if name == "switch6":
            scale(len(t), words)
    print("tables", len(examples), "grids", total, "degenerate", deg)
