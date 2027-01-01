"""Small exact checks for tensor-curve-1157.md. Standard library only."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb


def orbit_pairs():
    """Two C3 orbits. Enumerate the limiting cross law, without simulating packing."""
    for alphabet in ((0, 1, 2), (1, 2)):
        total = len(alphabet) ** 9
        count = Counter()
        majority_hits = majority_mass = 0
        for w in product(alphabet, repeat=9):
            # Fix the starting arms i=j=0. Forward reads (0,h), reverse (g,0).
            for g, h in product(range(3), repeat=2):
                count[g, h] += (w[h] == 1 and w[3 * g] == 2)
            majority_mass += w.count(1) >= 5
            majority_hits += w.count(1) >= 5 and w.count(2) >= 5
        assert all(count[g, h] == (total // len(alphabet)**2 if g or h else 0)
                   for g, h in product(range(3), repeat=2))
        assert majority_hits == 0
        assert (2 * majority_mass == total) == (len(alphabet) == 2)
        print("C3 patterns", total, "majority mass", Q(majority_mass, total))


def boolean_law():
    """Enumerate every rule pair on three coordinates at delta = 1/3."""
    r = 3
    states = range(1 << r)
    rules = range(1 << len(states))
    pairs = [(u, v) for u, v in product(states, repeat=2) if not u & v]
    assert len(pairs) == 3**r
    mass = [sum((f >> u) & 1 for u, _ in pairs) for f in rules]
    # Products of (3 u_i - 1) differ from normalized characters by constants.
    def character(u, subset):
        return (-1) ** ((subset & ~u).bit_count()) * 2 ** (subset & u).bit_count()

    for u, subset in product(states, repeat=2):
        vs = [v for a, v in pairs if a == u]
        observed = Q(sum(character(v, subset) for v in vs), len(vs))
        assert observed == Q(-1, 2) ** subset.bit_count() * character(u, subset)

    selectors = {sum(1 << u for u in states if u & (1 << i)) for i in range(r)}
    equality = set()
    for f, g in product(rules, repeat=2):
        a, b = mass[f], mass[g]
        both = sum((f >> u) & (g >> v) & 1 for u, v in pairs)
        # Clear denominators in the absolute covariance estimate.
        assert 4 * (27 * both - a * b) ** 2 <= a * (27 - a) * b * (27 - b)
        if min(a, b) >= 9 and both == 0:
            equality.add((f, g))
    assert equality == {(f, f) for f in selectors}
    majority = {u for u in states if u.bit_count() >= 2}
    assert len(majority) * 2 == len(states)
    assert all(7 - u not in majority for u in majority)

    # Product expansion for ||S Z||^2 in §2.1, with kappa^2 = 1/2.
    for r in range(2, 12):
        value = 0
        for t in range(r + 1):
            s = 3 * t - r
            z = (s * s - (4 * t + r - t)) // 2
            value += comb(r, t) * 2 ** (r - t) * s**2 * z**2
        norm_sq = Q(value, 3**r * 8 * r * comb(r, 2))
        assert norm_sq == Q(2 * (r - 1) + 2 + 3 * (r - 2), r)
    print("Boolean pairs:", len(rules) ** 2, "equality pairs:", len(equality),
          "majority at 1/2: OK, SZ dimensions: 2..11")


def common_row():
    """p=3, m=2, M=1, j=2. All affine lines and all central translates."""
    p = 3
    rows = list(product(range(p), repeat=2))
    centers = range(p)

    def wedge(r, s):
        return (r[0] * s[1] - r[1] * s[0]) % p

    lines = set()
    for d, v in product(rows, repeat=2):
        if v != (0, 0):
            lines.add(tuple(sorted(((d[0] + t*v[0]) % p, (d[1] + t*v[1]) % p)
                                   for t in centers)))
    assert len(lines) == 12
    edges = Counter((r, s) for line in lines for r, s in product(line, repeat=2) if r != s)
    assert len(edges) == 72 and set(edges.values()) == {1}
    beta = Q(4, 9)
    for seed in range(7):
        def mark(r, a, b):
            i, j = r
            return int((a*b + (i+1)*a + (j+2)*b + i*j + seed) % 7 < 2 + i)
        means = {r: Q(sum(mark(r, a, b) for a, b in product(centers, repeat=2)), 9)
                 for r in rows}
        u = {(h, r, a): Q(sum(mark(r, a, b) if h == 0 else mark(r, b, a)
                               for b in centers), p)
             for h, r, a in product(range(2), rows, centers)}
        raw = 0
        for (r, s), a, b, c in product(edges, centers, centers, centers):
            shift = wedge(r, s)
            raw += mark(r, a, b) * (mark(s, (a+shift) % p, c) +
                                    mark(s, c, (b+shift) % p))
        nu = Q(raw, 72 * 2 * p**3)
        projected = sum(u[h, r, a] * u[h, s, (a+wedge(r, s)) % p]
                        for h, (r, s), a in product(range(2), edges, centers))
        assert nu == projected / (2 * 72 * p)
        high = 0
        deleted_sq = 0
        for line in lines:
            d = line[0]
            surv, loss = Counter(), Counter()
            for h, c in product(range(2), centers):
                v = {r: u[h, r, (c+wedge(d, r)) % p] for r in line}
                # Each sampled graph is K_3. Keep the largest positive vertex.
                keep = max(line, key=lambda r: (v[r], r))
                for r in line:
                    if r == keep:
                        surv[h, r] += Q(int(v[r] > 0), p)
                    else:
                        loss[h, r] += v[r] / p
                        deleted_sq += v[r]**2 / (len(lines) * len(line) * p)
            for r in line:
                assert means[r] <= surv[0, r]*surv[1, r] + loss[0, r] + loss[1, r]
            if min(means[r] for r in line) >= beta:
                high += 1
                assert sum(loss.values()) / 3 >= Q(2, 9)
        assert deleted_sq <= 2 * nu
        # sqrt(beta) = 2/3, independence fraction = 1/3, D = j = 2.
        assert nu >= Q(high, len(lines)) * Q(2, 9)**2 / 4
        print("Row seed", seed, "nonloop product", nu, "high lines", high)


def all_pivots():
    """Construct the crossings by exchanging occupied arms on every axis."""
    for q in (2, 4, 8):
        table = [(x, y, x ^ y) for x, y in product(range(q), repeat=2)]
        n = len(table)
        neighbors = [dict() for _ in table]
        for axis in range(3):
            i, j = (axis+1) % 3, (axis+2) % 3
            at = {(t[i], t[j]): a for a, t in enumerate(table)}
            for s in range(q):
                arms = [t for t in table if t[axis] == s]
                for t, u in product(arms, repeat=2):
                    if t == u:
                        continue
                    a, b = at[t[i], u[j]], at[u[i], t[j]]
                    assert b not in neighbors[a]
                    neighbors[a][b] = axis*q + s
        # All signings have the same reduction modulo two.
        rows = [sum(1 << b for b in nbrs) for nbrs in neighbors]
        for a, nbrs in enumerate(neighbors):
            assert len(nbrs) == 3*(q-1)
            square = 0
            for b, pivot in nbrs.items():
                assert neighbors[b][a] == pivot
                square ^= rows[b]
            assert square == 1 << a
        # Dynamic programming for coefficients of B^l. XOR tracks sign parity.
        # Fixing a start cell tests the squared row norm of each Walsh level.
        steps = 4 if q == 8 else 2
        dp = Counter({(0, 0): 1})
        for length in range(1, steps+1):
            new = Counter()
            for (a, mask), weight in dp.items():
                for b, pivot in neighbors[a].items():
                    new[b, mask ^ (1 << pivot)] += weight
            dp = new
            if length % 2:
                continue
            symbol_only = [v for (_, mask), v in dp.items()
                           if mask.bit_count() == length and mask % (1 << (2*q)) == 0]
            assert len(symbol_only) == comb(q-1, length)
            assert all(v == (2 if length == 2 else 24) for v in symbol_only)
            if length == 2:
                assert sum(v*v for v in dp.values()) <= 27*q*q
        print("All pivots, order", q, "mod-2 square: I, sign degrees through", steps)


def signed_traces():
    """Translation matrices in the symbol orientation on binary addition tables."""
    for q in (2, 4, 8):
        sums = Counter()
        for signs in product((-1, 1), repeat=q):
            for d in range(q):
                row = [0 if t == 0 else signs[d ^ t] for t in range(q)]
                # The matrix entry at x,y is row[x xor y].
                square = [sum(row[t] * row[t ^ z] for t in range(q)) for z in range(q)]
                eig = [sum(c * (-1)**((t & w).bit_count()) for t, c in enumerate(row))
                       for w in range(q)]
                assert all(eig)
                assert q * square[0] == sum(x*x for x in eig)
                assert q * sum(x*x for x in square) == sum(x**4 for x in eig)
                sums.update(x*x for x in eig)
        def moment(i):
            return Q(sum(x**i * n for x, n in sums.items()), sum(sums.values()))
        assert moment(1) == q-1 and moment(2) == 3*(q-1)**2 - 2*(q-1)
        # q_*(x) = 1 - product_a (1-x/a) in (7).
        coeff = [Q(1)]
        for atom in sorted(sums):
            coeff = [a-Q(b, atom) for a, b in zip(coeff+[0], [0]+coeff)]
        coeff = [-c for c in coeff[1:]]
        assert all(sum(c * moment(i+j) for j, c in enumerate(coeff, 1)) == moment(i)
                   for i in range(1, len(coeff)+1))
        assert sum(c * moment(i) for i, c in enumerate(coeff, 1)) == 1
        print("Binary order", q, "signs", 2**q, "squared atoms", sorted(sums),
              "degree-one bound", moment(1)**2 / moment(2), "interpolated", 1)


if __name__ == "__main__":
    orbit_pairs()
    boolean_law()
    common_row()
    all_pivots()
    signed_traces()
