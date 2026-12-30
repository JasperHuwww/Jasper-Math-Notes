"""Exact local checks for diffuse-columns.md and column-tournaments.md."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def partial(n):
    rows = [set() for _ in range(n)]
    cols = [set() for _ in range(n)]
    edges = []

    def visit(k):
        if k == n * n:
            yield tuple(edges)
            return
        x, y = divmod(k, n)
        yield from visit(k + 1)
        for z in range(n):
            if z not in rows[x] and z not in cols[y]:
                rows[x].add(z)
                cols[y].add(z)
                edges.append((x, y, z))
                yield from visit(k + 1)
                edges.pop()
                rows[x].remove(z)
                cols[y].remove(z)
    yield from visit(0)


def data(n, edges):
    f = {(x, y) for x, y, _ in edges}
    maps = [{} for _ in range(n)]
    for x, y, z in edges:
        maps[z][x] = y
    hits = [(y, j) for m in maps for x, y in m.items() for u, j in m.items()
            if x != u and (x, j) in f and (u, y) in f]
    return f, maps, hits


def one(n, chart, w):
    f, maps, hits = chart
    p = [sum(w[y] for y in range(n) if (x, y) in f) for x in range(n)]
    e = sum(w[i]*w[j] for i, j in hits) + n*sum(a*a for a in w)
    b = sum(w)
    for subset in range(1 << n):
        mass = [sum(w[i] for x, i in m.items() if subset >> x & 1) for m in maps]
        rhs = 2*sum(u*(b-u) for x, u in enumerate(p) if subset >> x & 1)
        assert sum(mass)**2 <= n*sum(t*t for t in mass)
        assert sum(t*t for t in mass) <= rhs+e
    return p, e


def transfer(n, chart, swapped, w, subset):
    # Test the dimensionless two Jensen steps used in (4), before (5).
    _, maps, _ = chart
    a = b = loss = cost = Q(0)
    d, c = [0]*n, [0]*n
    for m in maps:
        wt = [w[m[x]] if x in m else 0 for x in range(n)]
        bz = sum(wt)
        if bz == 0:
            continue
        r, e = one(n, swapped, wt)
        b += bz
        cost += Q(e, bz)
        for x, y in m.items():
            if subset >> x & 1:
                a += r[y]
                loss += Q(r[y]*(bz-r[y]), bz)
                c[x] += r[y]
                d[x] += bz
    upper = sum(Q(t*(s-t), s) for s, t in zip(d, c) if s)
    assert loss <= upper
    assert a*a <= n*b*(2*loss+cost)


def tournament(items):
    # Each record is (integer mass, twice the weighted loss score).
    s = t = 0
    for w, score in sorted(items, key=lambda a: a[1]):
        t += w * score
        s += w
        assert t >= s*s
    assert t == s*s
    err = 0
    x = 0
    for w, score in sorted(items, key=lambda a: a[1]):
        err += (2*(x+w)-score)**3 - (2*x-score)**3
        x += w
    assert err <= 8*x**3-6*sum(w*u*u for w, u in items)


def chart_test(n, f, h, inv, weights):
    v = range(n)
    w = sum(weights)
    p = [sum(weights[i]*f[x][i] for i in v) for x in v]
    corr = sum(t*t for t in p)
    trans = bad = defect = loss = square = 0
    for z in v:
        groups = {1: [], -1: []}
        for i in v:
            x = inv[z][i]
            a = h[z][i]
            score = weights[i]
            assert a == f[x][i]
            for j in v:
                b = f[x][j]
                c = h[z][j]
                other = f[inv[z][j]][i]
                mass = weights[i]*weights[j]
                trans += mass*b*c
                defect += mass*(b == c == -a)
                bad += mass*(a == c and b == other)
                if i != j and a == c and (b == -a if other != b else i < j):
                    score += 2*weights[j]
            groups[a].append((weights[i], score))
            ideal = a*(w-score)
            loss += weights[i]*abs(ideal-p[x])
            square += weights[i]*ideal*ideal
        for items in groups.values():
            tournament(items)
    assert 3*square <= n*w**3
    assert loss <= 2*(bad+defect)
    assert abs(corr+trans) <= 2*bad
    return corr, trans, defect, bad


def two(n, board, signs, w):
    f = [signs[x*n:(x+1)*n] for x in range(n)]
    rev = [[0]*n for _ in range(n)]
    h = [[0]*n for _ in range(n)]
    for x in range(n):
        for i in range(n):
            z = board[x][i]
            rev[z][i] = x
            h[z][i] = f[x][i]
    c, t, d, b = chart_test(n, f, h, rev, w)
    c2, t2, d2, b2 = chart_test(n, h, f, board, w)
    assert (t, d) == (t2, d2)
    assert n*sum(w)**2-c-c2+t == 4*d
    assert abs(c-c2) <= 2*(b+b2)


def scalar():
    def poly(t):
        return 2*t**3-3*t**2+11*t-6

    d, d2 = Q(60501, 100000), Q(60502, 100000)
    assert poly(d) < 0 < poly(d2)
    assert Q(1, 2)+d2-4*d2/(2+d2) > Q(176, 1000)
    assert (4-6*Q(2257, 10000))**2 > 7

    # Alternating exponential series and the positive log series with tail.
    inv_e = term = Q(1)
    for i in range(1, 20):
        term *= Q(-1, i)
        inv_e += term
    for x in [16845, 16846]:
        a = Q(x, 100000)
        low_b = inv_e/(1-a)**2
        high_b = (inv_e-term/20)/(1-a)**2
        low_l = sum(a**j/j for j in range(1, 20))
        high_l = low_l + a**20/(20*(1-a))
        assert Q(5320, 10000) < low_b <= high_b < Q(5321, 10000)
        if x == 16845:
            assert 2*(low_l-a)+1-high_b > Q(1, 2)
        else:
            assert 2*(high_l-a)+1-low_b < Q(1, 2)
    a, b = Q(16845, 100000), Q(5321, 10000)
    assert b-b*b/2-a*a-Q(1, 4) < Q(1122, 10000)


def main():
    scalar()
    count = laws = moves = full = 0
    rng = Random(690)
    for n in (1, 2, 3):
        for edges in partial(n):
            count += 1
            ch = data(n, edges)
            rev = data(n, [(y, x, z) for x, y, z in edges])
            for w in product(range(3), repeat=n):
                one(n, ch, w)
                laws += 1
            for mask in range(1 << n):
                transfer(n, ch, rev, [rng.randrange(4) for _ in range(n)], mask)
                moves += 1
            if len(edges) == n*n:
                b = [[0]*n for _ in range(n)]
                for x, i, z in edges:
                    b[x][i] = z
                for signs in product([-1, 1], repeat=n*n):
                    for w in [list(range(1, n+1)), [1]*n, [1]+[0]*(n-1)]:
                        two(n, b, signs, w)
                        full += 1
    for n in range(4, 14):
        b = [[(i+x) % n for i in range(n)] for x in range(n)]
        for _ in range(120):
            two(n, b, [rng.choice([-1, 1]) for _ in range(n*n)],
                [rng.randrange(10) for _ in range(n)])
            full += 1
    print(count, "partial boards,", laws, "weighted lists,", moves,
          "transfers,", full, "two-colour lists. Scalar brackets passed.")


if __name__ == "__main__":
    main()
