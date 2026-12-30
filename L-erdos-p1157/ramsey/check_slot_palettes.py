"""Independent finite tests for slot-palettes, four-lift-spectrum and private-slots."""
from collections import Counter, defaultdict
from functools import reduce
from itertools import combinations, permutations, product
from operator import xor
from random import Random
import cmath
import math

rng = Random(11571072)


def lines(dim):
    return [(x, y, x ^ y) for x, y in combinations(range(1, 2**dim), 2)
            if y < x ^ y]


def roles(x, y):
    return next((a, b, a ^ b) for a, b in permutations((x, y, x ^ y), 2)
                if (a & -a) < (b & -b) and not a & (b & -b))


def check_spokes():
    n = 0
    for _ in range(32):
        piv = sorted(rng.sample(range(21), 9))
        basis = [2**p + sum((rng.getrandbits(1) << q) for q in range(p+1, 23)
                              if q not in piv) for p in piv]
        W = [reduce(xor, (v for j, v in enumerate(basis) if a >> j & 1), 0)
             for a in range(512)]
        for r, h in enumerate((basis[0], basis[-1], W[-1])):
            for p in W[1:]:
                if p != h:
                    assert roles(p, h)[r] == h
                    n += 1
    print("spoke roles", n)


def check_lifts():
    n = 0
    h = 256
    for L in lines(8):
        lifts = {v: {a: a ^ (h if v and v != a else 0) for a in L}
                 for v in (0, *L)}
        assert all(reduce(xor, B.values()) == 0 for B in lifts.values())
        for omitted in lifts:
            tri = [v for v in lifts if v != omitted]
            # Derive the distinguished leaf at each vertex from incidence alone.
            vertices = {v: set(lifts[v].values()) for v in tri}
            val = {}
            for v in tri:
                a, b = [w for w in tri if w != v]
                leaf, = vertices[v] - vertices[a] - vertices[b]
                val[v] = (leaf % h, -1 if leaf >= h else 1)
            if omitted == 0:
                assert val == {v: (v, 1) for v in L}
            else:
                i = omitted
                j, k = set(L) - {i}
                assert val == {0: (i, 1), j: (k, -1), k: (j, -1)}
            # Use generic integer slots and compute each offset independently.
            Y = {p: rng.randrange(100003) for v in tri for p in vertices[v]}
            beta = {v: sum(Y[p] for p in vertices[v]) for v in tri}
            for v, w in combinations(tri, 2):
                z, = vertices[v] & vertices[w]
                x, u = (lifts[a][val[a][0]] for a in (v, w))
                assert z not in (x, u) and {x ^ h, u} == vertices[w] - {z}
                assert {x, u ^ h} == vertices[v] - {z}
                assert Y[x]-Y[x ^ h]-beta[v] == Y[u]-Y[u ^ h]-beta[w]
                assert len({z, x, u, z ^ x, z ^ u, x ^ u, z ^ x ^ u, 0}) == 8
                n += 1
    assert n == 10795*12
    print("oriented angle sides", n)


def check_conditional_raw():
    n = 0
    for m in (2, 3, 4, 5, 6, 8, 9):
        for B, D in product(range(m), repeat=2):
            law = Counter()
            pinned = set()
            for a, b, s in product(range(m), repeat=3):
                c, d = (B-s-a) % m, (D-s-b) % m
                t = (a-b) % m
                assert (c-d) % m == (B-D-t) % m
                law[t, a, c] += 1
                if s == t == 0:
                    pinned.add((a, c))
                n += 1
            assert len(law) == m**3 and max(law.values()) == 1
            assert len(pinned) == m < m*m
    print("raw cross input triples with offsets", n)


def check_triangles():
    # Selected data are three bits per point. Latent vectors sum to zero.
    # Rotate which latent bit is private in each of the three positions.
    # Thus the output private bit genuinely uses the two inputs' slots.
    V = range(4)
    def row(v, w, a):
        j = [s for s in V if s != v].index(w)
        return ((a << j) | (a >> (3-j))) & 7
    def colour(profile):
        # A linear bit, balanced given any two private inputs.
        return sum(bin(a).count("1") * j for j, a in enumerate(profile)) % 2
    table = {}
    base = {}
    for v in V:
        neigh = [w for w in V if w != v]
        base[v] = Counter()
        for a, b in product(range(8), repeat=2):
            R = a, b, a ^ b
            if colour(R) != 0:
                continue
            base[v][R] += 1
            for w, u in permutations(neigh, 2):
                A, B = (R[neigh.index(q)] for q in (w, u))
                table[v, w, u, A, B] = R
        assert len(base[v]) == 32
        for w, u in combinations(neigh, 2):
            data = Counter()
            for R in base[v]:
                data[tuple((R[neigh.index(q)] >> neigh.index(q)) & 1
                           for q in (w, u))] += 1
            assert len(data) == 4 and set(data.values()) == {8}
    n = 0
    for tri in combinations(V, 3):
        edges = list(combinations(tri, 2))
        joint = Counter()
        for bits in product(range(2), repeat=3):
            priv = {tuple(sorted(e)): p for e, p in zip(edges, bits)}
            choices = []
            for v in tri:
                w, u = [j for j in tri if j != v]
                poss = []
                for A, B in product(range(4), repeat=2):
                    a, b = [row(v, j, 2*d + priv[tuple(sorted((v, j)))])
                            for j, d in ((w, A), (u, B))]
                    if (v, w, u, a, b) in table:
                        poss.append(table[v, w, u, a, b])
                assert len(poss) == 8
                choices.append(poss)
            joint.update(product(*choices))
        assert sum(joint.values()) == 4096
        for j, v in enumerate(tri):
            marg = Counter()
            for pts, weight in joint.items():
                marg[pts[j]] += weight
            assert marg == Counter({R: 128 for R in base[v]})
            for k, w in enumerate(tri):
                if j == k:
                    continue
                cond = defaultdict(Counter)
                for pts, weight in joint.items():
                    cond[pts[j]][pts[k]] += weight
                seen = {}
                ix = [q for q in V if q != v].index(w)
                for R in marg:
                    bit = (R[ix] >> ix) & 1
                    assert cond[R] == seen.setdefault(bit, cond[R])
                    assert len(cond[R]) == 16
                    n += 1
    print("conditioned profile comparisons", n)


def check_phase_equations():
    n = good = 0
    phases = [cmath.exp(2j*math.pi*i/6) for i in range(6)]
    for h, a, b, c in product(phases, repeat=4):
        for x, y in product(phases, repeat=2):
            z = -(a*x+b*y)/c
            U = x, y, z
            A = a, b, c
            n += 1
            if abs(z) < 1e-8:
                continue
            if all(abs(h*U[i] + A[j]*U[k].conjugate() +
                       A[k]*U[j].conjugate()) < 1e-8
                   for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1))):
                assert abs((a*x/(b*y)).imag) < 1e-8
                assert abs(abs(z)-2) < 1e-8
                good += 1
    assert good > 0
    print("phase candidates, nonzero solutions", n, good)


def check_magnitudes():
    count = Counter()
    L = lines(4)
    end = {z: [(x, y) for x, y, w in L if w == z] for z in range(1, 16)}
    q = [0]
    def visit():
        z = len(q)
        if z == 16:
            if max(q) < 4:
                return
            kernel = [x for x in range(16) if not q[x]]
            assert len(kernel) in (4, 8)
            assert all(q[x ^ y] == q[y] for x in kernel for y in range(16))
            count[len(kernel)] += 1
            return
        for c in range(5):
            if all(2*max(q[x], q[y], c) == q[x]+q[y]+c for x, y in end[z]):
                q.append(c)
                visit()
                q.pop()
    visit()
    assert count[8] == 15 and count[4] == 35*3*3
    print("normalized degenerate magnitude tables", dict(count))


def check_filter():
    n = 0
    for q in range(2, 42):
        for j in range(q):
            a = cmath.exp(2j*math.pi*j/q)
            for k in (1, 2, 3, 9, 17, 100):
                assert abs((1+a)*((1-a)/2)**k) <= 2/math.sqrt(k+1)+1e-12
                n += 1
    print("anti-translation bounds", n)


if __name__ == "__main__":
    check_spokes()
    check_lifts()
    check_conditional_raw()
    check_triangles()
    check_phase_equations()
    check_magnitudes()
    check_filter()
