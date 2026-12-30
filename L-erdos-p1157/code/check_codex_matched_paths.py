"""Finite accounting for matched-paths.md and long-dispersion.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from random import Random


def sign_audit(stats):
    # Enumerate balanced supports by a necessary condition on distances:
    # to every supported vector a, the mean distance must be 3/2.
    cube = list(product((-1, 1), repeat=3))
    def dist(a, b):
        return sum(x != y for x, y in zip(a, b))

    def eligible(C):
        return (all(max(dist(a, b) for b in C) >= 2 for a in C)
                and all(len(set(col)) == 2 for col in zip(*C)))

    supports = [C for n in range(2, 9) for C in combinations(cube, n) if eligible(C)]
    for A, B in product(supports, repeat=2):
        bad = False
        parity = equality = True
        for a, b in product(A, B):
            d = dist(a, b)
            if d == 1:
                bad = True
                break
            parity &= d % 2 == 0
            equality &= d in (0, 3)
        if not bad:
            assert parity != equality
            stats["triple supports"] += 1
            stats["equal supports" if equality else "parity supports"] += 1
    triples = list(combinations(range(4), 3))
    edges = list(combinations(range(4), 2))
    for types in product((0, 1), repeat=4):
        laws = []
        for vals in product((-1, 1), repeat=6):
            output = dict(zip(edges, vals))
            for tri, typ in zip(triples, types):
                x, y, z = [output[e] for e in combinations(tri, 2)]
                if not (x == y == z if typ else x*y*z == 1):
                    break
            else:
                laws.append(vals)
        assert bool(all(len(set(col)) == 2 for col in zip(*laws))) == (len(set(types)) == 1)
        stats["quadruple types"] += 1

    delta = Q(1, 10**32)
    root = Q(1, 10**16)
    triple_loss = 64*3*(Q(1, 10**20) + delta/16 + root)*10**8 + 6*4*root*100
    assert root**2 == delta and triple_loss < Q(1, 10**5)
    assert 4*triple_loss + 12*4*root*100 < Q(5, 10**5)
    assert Q(9, 1000) < Q(1, 64)
    assert (Q(1485, 1000)-1-Q(8, 100000))/2 > Q(24, 100)
    for j in range(200):
        b = 1/(Q(2)+Q(j, 96))
        assert b-b*b/96 <= 1/(Q(2)+Q(j+1, 96))


def graph_audit(stats):
    # Check (4) and equality on all directed squares of order <=4.
    for n in range(1, 5):
        bits = [1 << i for i in range(n)]
        for rows in product(range(2**n), repeat=n):
            cols = [sum(bits[i] for i in range(n) if rows[i] & b) for b in bits]
            w = sum(bin(x).count("1") for x in rows)
            deg2 = sum(bin(x).count("1")**2 for x in list(rows)+cols)
            triples = sum(bin(rows[i] & rows[j]).count("1")
                          for i, j in product(range(n), repeat=2) if rows[i] & bits[j])
            assert 2*w*w <= n*deg2 and deg2 <= n*w + triples
            if triples == 0 and 2*w == n*n:
                U = rows[0]
                assert bin(U).count("1")*2 == n
                assert all(r == (2**n-1-U if U & bits[i] else U)
                           for i, r in enumerate(rows))
                stats["sharp cuts"] += 1
            stats["squares"] += 1


def grid(n, cells):
    P, T, H = {}, {}, {}
    adj = defaultdict(dict)
    for x, t, d in cells:
        assert (x, t) not in P and (x, d) not in T and (t, d) not in H
        P[x, t], T[x, d], H[t, d] = d, t, x
    for (x, t), r in P.items():
        for d in range(n):
            if (x, d) in T:
                adj[t, d][T[x, d], r] = x
    return P, T, H, adj


def check(n, cells, rng, stats):
    P, T, H, adj = grid(n, cells)
    m = Counter()
    paths = {}
    for x, b in product(range(n), repeat=2):
        a = {t: (P[x, t], P[b, t]) for t in range(n) if (x, t) in P and (b, t) in P}
        d = {v: (T[x, v], T[b, v]) for v in range(n) if (x, v) in T and (b, v) in T}
        for t, v in product(a, d):
            m[a[t] + d[v]] += 1
        paths[x, b] = a, d
    assert sum(m.values()) == sum(len(v)**2 for v in adj.values())
    for z, w in product(list(adj), repeat=2):
        c, r = z
        y, s = w
        assert m[r, s, c, y] == len(set(adj[z]) & set(adj[w]))
        stats["codegrees"] += 1
    for j in range(4):
        load = Counter()
        for key, a in m.items():
            load[key[:j]+key[j+1:]] += a
        assert max(load.values(), default=0) <= n
    for L in {1, max(2, n//3), n}:
        inv = [defaultdict(set) for _ in range(4)]
        for key, k in m.items():
            if k >= L:
                for j in range(4):
                    inv[j][key[:j]+key[j+1:]].add(key[j])
        assert all(L*len(v) <= n for D in inv for v in D.values())
        U = {p for p in H if rng.randrange(4)}
        au, bv = Counter(x for x, y in U), Counter(y for x, y in U)
        coeff = sum((Q(1, min(au[x], bv[y])) for x, y in U), Q(0))
        assert coeff <= 2*n
        assert 2*n*sum(min(au[x], bv[y]) for x, y in U) >= len(U)**2
        charges = Counter()
        for (x, b), (a, d) in paths.items():
            W = {(t, v) for t, v in product(a, d) if m[a[t]+d[v]] >= L}
            R, C = Counter(t for t, v in W), Counter(v for t, v in W)
            J = {}
            total = 0
            for z, (i, j) in enumerate(((x, b), (b, x))):
                for h in a:
                    e = P[j, h]
                    if e not in d:
                        continue
                    keep = h not in J and e not in J.values()
                    if keep:
                        J[h] = e
                    for t, v in product(a, d):
                        slots = ((t, e), (t, v), (h, v))
                        if all(k in W for k in slots):
                            r, s = P[i, t], P[j, t]
                            c1, c0, y0 = T[i, e], T[i, v], T[j, v]
                            assert h in inv[3][r, s, c1]
                            assert y0 in inv[3][r, s, c0]
                            assert P[i, h] in inv[0][e, c0, y0]
                            stats["reconstructions"] += 1
                            total += int(keep)
                        if z == 1 and all(k in U for k in slots):
                            wt = Q(n, max(au[t], bv[v]))
                            for pos, k in enumerate(slots):
                                if k not in W:
                                    charges[x, b, pos, k] += wt
                                    stats["charged paths"] += 1
            if a and d:
                w = len(W)
                deg2 = sum(i*i for i in R.values()) + sum(j*j for j in C.values())
                assert (len(a)+len(d))*w*w <= len(a)*len(d)*deg2
                assert deg2 <= (len(a)+len(d)-len(J))*w + total
        assert max(charges.values(), default=0) <= n
        stats["weighted checks"] += 1

        # Exact weighted version of (6), before the asymptotic loss (5).
        A = {v: {u for u in adj[v] if (v in H) != (u in H)} for v in list(adj)}
        scale = max(1, max(map(len, A.values()), default=0))
        J = set(A)-set(H)
        heavy = {v: Counter() for v in J}
        ell = Counter()
        for u in H:
            for v, w in product(A.get(u, set()), repeat=2):
                if len(set(adj[v]) & set(adj[w])) >= L:
                    heavy[v][w] += 1
                else:
                    ell[u] += 1
        f = {v: 1 for v in J}
        den = 1
        for _ in range(6):
            g = {u: sum(f[v]**2 for v in A.get(u, set())) for u in H}
            h = {v: sum(f[w]*count for w, count in row.items()) for v, row in heavy.items()}
            assert all(0 <= h[v] <= f[v]*scale**2 for v in J)
            assert sum(t*t for t in h.values()) <= scale**2*sum(f[v]*h[v] for v in J)
            assert 2*scale*sum(f[v]*h[v] for v in J) <= sum(
                g[u]*(2*scale**2-ell[u]) for u in H)
            f, den = h, den*scale**2
            stats["power comparisons"] += 1
    stats["boards"] += 1


def main():
    stats, rng = Counter(), Random(1200376)
    sign_audit(stats)
    graph_audit(stats)
    for n in range(2, 8):
        group = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        if n == 6:
            pi = list(permutations(range(3)))
            group = [(i, j, pi.index(tuple(p[k] for k in q))) for i, p in enumerate(pi)
                     for j, q in enumerate(pi)]
        check(n, group, rng, stats)
        for _ in range(6):
            check(n, [e for e in group if rng.randrange(3)], rng, stats)
        for _ in range(3):
            grid0 = list(product(range(n), repeat=3))
            rng.shuffle(grid0)
            used, cells = set(), []
            for t in grid0:
                pairs = {(j, t[:j]+t[j+1:]) for j in range(3)}
                if used.isdisjoint(pairs):
                    cells.append(t)
                    used.update(pairs)
            check(n, cells, rng, stats)
    assert min(stats.values()) > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
