"""Exact tests over Q(zeta_3) by integer counts. One central mode at a time."""
from collections import Counter
from itertools import product

p = 3
V = list(product(range(p), repeat=3))
n = len(V)
pairs = [(0, 1), (0, 2), (1, 2)]


def phase(q, x, y):
    return sum(a * (x[i]*y[j]-x[j]*y[i]) for a, (i, j) in zip(q, pairs)) % p


def mag(v):
    a, b, c = v
    return a*a + b*b + c*c - a*b - b*c - c*a


def diff(u, v):
    return tuple(a-b for a, b in zip(u, v))


def mul(x, scale):
    return tuple(scale*a for a in x)


def norm(values, rows):
    return sum(mag(values[x]) for x in rows)


def walk(q, f, rows):
    out = {}
    for x in rows:
        a = [0]*p
        for y in rows:
            a[phase(q, x, y)] += f[y]
        out[x] = mul(a, n//len(rows))
    return out


def projection(q, f):
    # Scaled by n.
    chars = {x: tuple(phase(q, x, y) for y in V) for x in V}
    k = len(set(chars.values()))
    proj = {x: k * sum(f[y] for y in V if chars[y] == chars[x]) for x in V}
    return k, proj


def choose_hyperplanes():
    for a in V[1:]:
        if next(t for t in a if t) != 1:
            continue
        yield [[x for x in V if sum(i*j for i, j in zip(x, a)) % p == s]
               for s in range(p)]


def run():
    tally = Counter()
    for q in V:
        f = {x: ((7*i*i + 3*i + sum(x)*5 + 2*q[1]) % 17)-8
             for i, x in enumerate(V)}
        k, c = projection(q, f)
        t = walk(q, f, V)
        norm0 = sum(v*v for v in f.values())*n*n
        assert norm(t, V)*k == sum(v*v for v in c.values())
        for parts in choose_hyperplanes():
            rows0 = parts[0]
            small = len({tuple(phase(q, x, y) for y in rows0) for x in rows0})
            dh = 0
            error = 0
            for rows in parts:
                th = walk(q, f, rows)
                dh += norm(th, rows)
                err = sum(mag(diff(th[x], t[x])) for x in rows)
                error += err
                # Conditional support inequality, walk term.
                price = sum(2*n*f[x]*c[x]-c[x]**2 for x in rows)
                if small == k:
                    assert walk(q, c, rows) == {x: mul(t[x], n) for x in rows}
                    assert k*(norm(th, rows)-err) == price
                    tally["preserved strips"] += 1
                else:
                    # Negative control for the false extrapolation to all ranks.
                    tally["unequal dropped"] += k*(norm(th, rows)-err) != price
                    tally["dropped strips"] += 1
            base = (n//k)*norm0 + n*norm(t, V)
            delta = (n//small)*norm0 + n*dh - base
            assert 4*delta >= n*error
            if small == k:
                assert delta == n*error
            else:
                assert delta >= (n//small-2*(n//k))*norm0
            tally["energy"] += 1
        # The adaptive high-frequency Gram formula averaged over source rows.
        for other in V:
            vec = tuple((i-j) % p for i, j in zip(q, other))
            g = {x: ((9*i + i*i + other[0]) % 13)-6 for i, x in enumerate(V)}
            fg = {x: f[x]*g[x] for x in V}
            gram = norm(walk(vec, fg, V), V)
            d, pf = projection(vec, fg)
            assert d*gram == sum(v*v for v in pf.values())
            assert gram*d <= n*n*sum(v*v for v in fg.values())
            tally["Gram"] += 1
    assert tally["unequal dropped"] > 0
    print(tally)


if __name__ == '__main__':
    run()
