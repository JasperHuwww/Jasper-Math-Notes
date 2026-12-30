"""Exact finite checks for crossed-partitions sections 5-6 and diagonal-spread."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, combinations
from random import Random

from check_codex_crossed_partitions import words, four_cycles


def multiply(values):
    out = 1
    for v in values:
        out *= v
    return out


def counts(rows, cols):
    result = Counter()
    for rec, w in rows.items():
        result[tuple(rec[i] for i in cols)] += w
    return result


def entropy_power(hist):
    """exp(total weight * H) for a positive integer histogram."""
    total = sum(hist.values())
    return Fraction(total**total, multiply(u**u for u in hist.values()))


def diagonals(n, E, rows, stats):
    # Integer multiplicities on (a,b,c,d,x,y,z).
    N = sum(rows.values())
    if not N:
        return
    tables = [{}, {}, {}, {}, {}]
    for rec in rows:
        a, b, c, d, x, y, z = rec
        assert E[x, y] == z
        for tab, (u, v, t) in zip(tables, ((a, b, x), (c, d, x), (a, c, y),
                                            (b, d, y), (a, d, z))):
            assert tab.setdefault((u, v), t) == t
    F, G, H, I, J = tables
    triples = tuple(combinations(range(4), 3))
    unweighted = dict.fromkeys(rows, 1)
    K = max(max(counts(unweighted, key).values()) for key in triples)
    L = max(max(counts(unweighted, key).values()) for key in [(0, 1, 3), (0, 2, 3)])
    R = max(Counter((a, z) for (a, d), z in J.items()).values())
    m = counts(unweighted, (0, 3, 4, 5))
    assert sum(v*v for v in m.values()) <= L**2*R*n**3
    assert len(rows)**2 <= len(m)*L**2*R*n**3

    edges, group = {}, defaultdict(set)
    for a, b, c, d, x, y, z in rows:
        edge = ((a, x), (d, y))
        if edge not in edges:
            edges[edge] = b
            group[b].add(edge)
    assert len(edges) == len(m)
    coloured = sum(four_cycles(g) for g in group.values())
    raw = four_cycles(edges)
    assert len(m)**4 <= coloured*n**7 <= raw*n**7
    U = words(n, {i: [z] for i, z in E.items()})
    V = words(n, {i: [z] for i, z in J.items()})
    NE, NJ = (sum(x*x for x in h.values()) for h in (U, V))
    upper = sum(v*U[k] for k, v in V.items())
    assert raw <= upper and upper**2 <= NE*NJ
    assert len(rows)**16 <= (L**2*R)**8 * NE*NJ*n**38
    assert NE <= n**5

    ad = counts(rows, (0, 3))
    az, dz = counts(rows, (0, 6)), counts(rows, (3, 6))
    weight = {(a, d): Fraction(t, max(az[a, J[a, d]], dz[d, J[a, d]]))
              for (a, d), t in ad.items()}
    for axis in (0, 1):
        cap = Counter()
        for pair, w in weight.items():
            cap[pair[axis], J[pair]] += w
        assert max(cap.values()) <= 1

    # Weighted rectangle upper bound using arithmetic means, no real arithmetic.
    alt = Counter()
    for i, j, s, t in product(range(n), repeat=4):
        corners = ((i, s), (i, t), (j, s), (j, t))
        if all(pair in J for pair in corners):
            alt[tuple(J[pair] for pair in corners)] += multiply(weight[pair] for pair in corners)
    assert max(alt.values()) <= n
    assert sum(alt[k]*v for k, v in V.items()) <= n**5

    nN = n**N
    power = lambda key: entropy_power(counts(rows, key))
    defect = nN**3/min(power(t) for t in triples)
    hx, hy, hz = [power((i,)) for i in (4, 5, 6)]
    h = max(hx, hy, hz)
    eq = power((0, 3, 4, 5))
    costs = (entropy_power(ad)/entropy_power(az), entropy_power(ad)/entropy_power(dz))
    assert eq * defect**(2 if h in (hx, hy) else 5) >= nN**2*h
    assert max(costs)*h <= nN*defect**(2 if h in (hx, hy) else 3)
    # This is the lower certificate for W^(2N) in (6).
    cert = eq**2 * multiply(weight[pair]**v for pair, v in ad.items())
    assert cert * multiply(costs) >= eq**2
    assert (NE*n**19)**N >= cert**4
    exp = 32 if h in (hx, hy) else 64
    assert NE**N * nN**11 * defect**exp >= h**16
    value_cap = min(max(counts(unweighted, (i,)).values()) for i in (4, 5, 6))
    assert len(rows)**80 <= value_cap**16 * K**64 * NE * n**203

    stats['laws'] += 1
    stats['support'] += len(rows)
    stats['multiple key'] += K > 1
    stats['non-Latin diagonal'] += R > 1
    stats['nondistinct projections'] += len(m) < len(rows)
    stats['diagonal largest strictly'] += hz > max(hx, hy)
    stats['cycles'] += raw


def run():
    rng = Random(62109)
    stats = Counter()
    for n in (2, 4, 8):
        for mask in range(n):
            # Coarse projections. These include all five constant maps.
            E = {(a, b): a ^ b for a, b in product(range(n), repeat=2)}
            T = {(a, b, c, a ^ b ^ c, (a ^ b) & mask, (a ^ c) & mask, (b ^ c) & mask): 1
                 for a, b, c in product(range(n), repeat=3)}
            diagonals(n, E, T, stats)
            if n <= 4:
                many = {(a, b, c, d, (a ^ b) & mask, (a ^ c) & mask, (a ^ d) & mask):
                        rng.randrange(1, 4) for a, b, c, d in product(range(n), repeat=4)
                        if ((a ^ b ^ c ^ d) & mask) == 0}
                diagonals(n, E, many, stats)
    for n in range(2, 7):
        grid = list(product(range(n), repeat=2))
        for _ in range(18):
            # Partial cyclic target, arbitrary edits to the five descriptions.
            E = {(x, y): (x+y) % n for x, y in grid if rng.randrange(7)}
            F, G, H, I, J = [
                {pair: v if rng.randrange(6) else rng.randrange(n) for pair, v in table.items()}
                for table in ({(a, b): (a+b) % n for a, b in grid},
                              {(c, d): (c+d) % n for c, d in grid},
                              {(a, c): (a-c) % n for a, c in grid},
                              {(b, d): (d-b) % n for b, d in grid},
                              {(a, d): (a+d) % n for a, d in grid})]
            T = {}
            for a, b, c, d in product(range(n), repeat=4):
                x, y, z = F[a, b], H[a, c], J[a, d]
                if x == G[c, d] and y == I[b, d] and E.get((x, y)) == z and rng.randrange(5):
                    T[a, b, c, d, x, y, z] = rng.randrange(1, 6)
            diagonals(n, E, T, stats)
    assert min(stats.values()) > 0
    print(dict(stats))
    # Thinning a transitive link at all keys simultaneously.
    trials = 0
    for n in range(2, 19):
        for _ in range(20):
            hits = kept = 0
            for _ in range(n):
                u, v = [[rng.randrange(4) for i in range(n)] for _ in range(2)]
                m = Counter(a for a in u for b in v if a == b and rng.randrange(3))
                k = max(m.values(), default=0)
                assert k*n*n >= sum(m.values())**2
                hits += sum(m.values())
                kept += k
            assert kept*n**3 >= hits**2
            trials += 1
    print("transitive thinning trials", trials)


if __name__ == "__main__":
    run()
