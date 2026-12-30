"""Small exact checks for histogram-compression.md. Phase exponents mod two."""
from collections import Counter
from itertools import permutations, product
from random import Random

rng = Random(94217)
checked = Counter()


def table_moves(n, op, order):
    entries = [(x, y, op(x, y)) for x, y in product(range(n), repeat=2)]
    cells = [tuple(e[i] for i in order) for e in entries]
    p = {(s, x): y for x, y, s in cells}
    sy = {(x, y): s for x, y, s in cells}
    assert len(p) == len(sy) == n*n
    edges = []
    for u, y, s in cells:
        for x in range(n):
            v = p[s, x]
            edges.append((n*x+y, n*u+v, n*u+y, n*x+v))
    return p, sy, edges


def reduce_mod2(deltas):
    basis = {}
    coords = []
    for value in deltas:
        label = 0
        while value:
            i = value.bit_length()-1
            if i not in basis:
                basis[i] = (value, 1 << len(basis))
            v, mask = basis[i]
            value ^= v
            label ^= mask
        coords.append(label)
    return len(basis), coords


def sign(t):
    return 1-2*(bin(t).count("1") & 1)


def components(n, edges):
    groups = []
    unseen = set(range(n*n))
    while unseen:
        group = {min(unseen)}
        while True:
            enlarged = group | {d for a, d, _, _ in edges if a in group}
            if enlarged == group:
                break
            group = enlarged
        groups.append(sorted(group))
        unseen -= group
    return groups


def gradients(edges, phases, groups):
    z = {g[0]: 1 for g in groups}
    while len(z) < sum(map(len, groups)):
        for (a, d, _, _), s in zip(edges, phases):
            if a in z:
                z[d] = z.get(d, z[a]*s)
    return all(z[a]*z[d] == s for (a, d, _, _), s in zip(edges, phases))


def hist(n, op):
    _, _, edges = table_moves(n, op, (0, 1, 2))
    w = n*n
    two = [(1 << a) ^ (1 << d) for a, d, _, _ in edges]
    four = [k ^ (((1 << a) ^ (1 << b)) << w) ^ (((1 << a) ^ (1 << c)) << (2*w))
            for k, (a, d, b, c) in zip(two, edges)]
    r2, c2 = reduce_mod2(two)
    r4, c4 = reduce_mod2(four)
    groups = components(n, edges)
    assert r2 == w-len(groups)
    g = 1 << r2
    from_pair = {tuple(sign(ch & v) for v in c2) for ch in range(g)}
    assert len(from_pair) == g
    # Compare every surviving gradient character with the endpoint group.
    assert r4 <= 17
    grad = set()
    for ch in range(1 << r4):
        phases = tuple(sign(ch & v) for v in c4)
        if gradients(edges, phases, groups):
            grad.add(phases)
        if ch:
            for j in range(4):
                means = Counter()
                for e, value in zip(edges, phases):
                    means[e[j]] += value
                assert sum(map(abs, means.values())) < len(edges)
                checked["strict marginal contractions"] += 1
        checked["twists"] += 1
    assert grad == from_pair

    # Degree at most two conditioned on the components. Check the Fourier proof
    # of (7) for every tag with an exact summed projection error bound.
    bits = tuple(1 << j for j in range(w))
    # Uniform integral, common denominator w**length. Keep the sum of
    # cylinder coefficients and its moments under the histogram.
    ctr = {x: x-(sum(group)//len(group)) for group in groups for x in group}
    data = {0: (1, 0, 0, 0, 0)}
    from math import comb
    for length in range(1, 14):
        nex = {}
        for tag, sums in data.items():
            for x in range(w):
                target = nex.setdefault(tag ^ bits[x], [0]*5)
                for j in range(5):
                    target[j] += sum(comb(j, k)*sums[k]*ctr[x]**(j-k) for k in range(j+1))
        data = nex
        total2 = sum(v[2] for v in data.values())
        total4 = sum(v[4] for v in data.values())
        # For a sign on local cells compute the exact squared norm nu
        # of its component projection, with denominator (w*n!).
        from math import factorial
        h = factorial(w)
        den = h*w
        residual = bad = 0
        for mask in range(1 << w):
            num = sum(sum(sign(bits[x] & mask) for x in group)**2*(h//len(group))
                      for group in groups)
            if num < den:
                bad += 1
                residual += sum(comb(length, k)*num**(length-k)*(den-num)**k
                                for k in range(min(2, length)+1))
        assert (1 << w)-bad == (1 << w)//g
        for vals in data.values():
            # Fourier sum over the bad characters by Cauchy, then
            # squared degree at most two of the test (sum ctr)**2.
            diff = (1 << w)*vals[2] - ((1 << w)//g)*total2
            assert diff <= 0 or diff**2*den**length <= bad*residual*total4*w**length
            checked["histogram bounds"] += 1
    print("order", n, "ranks", r2, r4, "gradient characters", len(grad))


def monomial(n, op):
    for order in permutations(range(3)):
        p, sy, edges = table_moves(n, op, order)
        for exponent in (2, 3, 5):
            phi = [rng.randrange(exponent) for _ in range(n*n)]
            hg = [rng.randrange(exponent) for _ in range(n*n)]
            kg = [rng.randrange(exponent) for _ in range(n*n)]
            u0, y0 = rng.randrange(n), rng.randrange(n)
            # Pullback operators represented by output -> (source, phase).
            def mat(u, y):
                return [(p[sy[u, y], x], phi[n*x+p[sy[u, y], x]]) for x in range(n)]

            def inv(a):
                out = [None]*n
                for i, (k, t) in enumerate(a):
                    out[k] = (i, -t % exponent)
                return out

            def mul(a, b):
                return [(b[k][0], (b[k][1]+t) % exponent) for k, t in a]

            for u, y in product(range(n), repeat=2):
                lu = mul(inv(mat(u, y0)), mat(u0, y0))
                ry = mat(u0, y)
                gauge = mul(inv(ry), mul(mat(u, y), lu))
                if u == u0 or y == y0:
                    assert gauge == [(i, 0) for i in range(n)]
                assert mul(ry, mul(gauge, inv(lu))) == mat(u, y)
                world, normalized = [], []
                for x in range(n):
                    v = p[sy[u, y], x]
                    world.append((phi[n*x+v]+hg[n*u+v]-kg[n*x+y]) % exponent)
                    j, phase = gauge[x]
                    vin, vp = inv(lu)[j]
                    xx, xp = inv(ry)[x]
                    normalized.append((phase+vp+hg[n*u+vin]-xp-kg[n*xx+y]) % exponent)
                    checked["monomial terms"] += 1
                assert sorted(world) == sorted(normalized)


if __name__ == "__main__":
    for n in (2, 3):
        hist(n, lambda x, y: (x+y) % n)
    for n in (2, 3, 4, 5):
        monomial(n, lambda x, y: (x+y) % n)
    monomial(6, lambda i, j: 2*((i//2+(-1)**(i%2)*(j//2)) % 3) + ((i+j) % 2))
    print(dict(checked))
