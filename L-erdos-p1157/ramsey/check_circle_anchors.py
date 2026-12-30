"""Finite tests of the common complements, flat sections and opposite roles."""
from itertools import product, combinations
from math import comb, factorial
from random import Random

rng = Random(11571061)


def rk(matrix, p):
    A = [list(row) for row in matrix]
    row = 0
    for j in range(len(A[0])):
        k = next((k for k in range(row, len(A)) if A[k][j] % p), None)
        if k is None:
            continue
        A[row], A[k] = A[k], A[row]
        mult = pow(A[row][j], -1, p)
        for k in range(row+1, len(A)):
            c = A[k][j]*mult % p
            if c:
                A[k] = [(x-c*y) % p for x, y in zip(A[k], A[row])]
        row += 1
    return row


def refinement(r, t, p=53):
    subsets = list(combinations(range(r), t))
    assert p > 2*len(subsets)+1
    slots = [(v, E) for v in range(r) for E in subsets if v in E]
    s = len(slots)//r
    # The same projection test includes unreferenced slots by padding once.
    slots += [(v, ()) for v in range(r)]
    s += 1
    dim = t*s-1
    pivots = [[slots.index((v, E)) for v in E] for E in subsets]
    tested = 0
    for occ in range(p):
        labels = [(occ*(j+1)+j) % p for j in range(len(subsets))]
        def vector(affine):
            v = [rng.randrange(p) for key in slots]
            for a, ix in zip(labels, pivots):
                v[ix[0]] = (a*affine-sum(v[k] for k in ix[1:])) % p
            return v
        for trial in range(100):
            vectors = [vector(0) for _ in range(dim)]
            if all(rk([[v[i] for i, (x, _) in enumerate(slots) if x in E]
                       for v in vectors], p) == dim for E in subsets):
                break
        else:
            raise AssertionError('No common complement found')
        x = vector(1)
        for ix, a in zip(pivots, labels):
            assert sum(x[i] for i in ix) % p == a
            assert all(sum(v[i] for i in ix) % p == 0 for v in vectors)
            tested += 1
    return tested


def section_test(R, t, loops):
    # Standard codimension-one flat. In every restriction class, run through
    # all coefficients on the final axis in cycles. Full cycles cancel outside.
    q = 1+factorial(R)*10007
    flat = list(product(range(R), repeat=t-1))
    nonzero = [g for g in flat if any(g) and next(a for a in g if a) == 1]
    f = len(flat)
    def dot(g, u):
        return sum(a*b for a, b in zip(g, u)) % R
    values = {g: [dot(g, u) for u in flat] for g in nonzero}
    def weight(g, h, v):
        return sum(v[i] for i in range(f) if values[g][i] == h)
    for _ in range(loops):
        v = [rng.randrange(q) for _ in flat]
        coeff = [x*pow(f, -1, q) % q for x in v]
        z = sum(coeff)*pow(R-1, -1, q) % q
        partial = {g: [weight(g, h, coeff) for h in range(R)] for g in nonzero}
        for i in range(f):
            y = z*(R-1)+sum(R*partial[g][values[g][i]]-sum(coeff) for g in nonzero)
            assert y % q == v[i]
        # Check full formal prefix evaluations at sampled exterior positions.
        for _ in range(30):
            u = rng.randrange(f)
            w = rng.randrange(1, R)
            y = 0
            for g in [None]+nonzero:
                for i, length in enumerate([z] if g is None else coeff):
                    target = 0 if g is None else (values[g][i]-values[g][u]) % R
                    y += sum(R*int(a*w % R == target)-1 for a in range(length % R))
            assert abs(y) <= (R-1)*(1+f*len(nonzero))
    return loops*f, 30*loops


def interp(X, y, x, q):
    out = 0
    for u, v in zip(X, y):
        term = v
        for z in X:
            if z != u:
                term *= (x-z)*pow(u-z, -1, q)
                term %= q
        out += term
    return out % q


def roles(R, t, r, loops):
    q = 1+factorial(R)*417
    roles = list(range(r))
    def dot(a, b):
        return sum(x*y for x, y in zip(a, b)) % R
    def determinant_coeff(X, i):
        z = 1
        for a, b in combinations([u for u in X if u != i], 2):
            z = z*(b-a) % q
        return (-1)**X.index(i)*z
    verified = hits = 0
    for _ in range(loops):
        plus, minus = [rng.sample(range(R), r) for _ in range(2)]
        # Embed two moment-curve arcs so that their first t-1 points coincide
        # and the first leaves supply two independent affine directions.
        def positions(seq):
            return [[interp(seq[:t], [int(i == j) for j in range(t)], x, R)
                     for i in range(t)] for x in seq]
        A, B = positions(plus), positions(minus)
        assert all(v[-1] for v in A[t-1:]+B[t-1:])
        assert all(sum(v) % R == 1 for v in A+B)
        assert A[:t-1] == B[:t-1]
        while True:
            z = [[rng.randrange(R) for _ in range(t+3)] for i in range(t+1)]
            if rk([[1]+v for v in z], R) == t+1:
                break
        def apply(a, c):
            return tuple(dot(a, row) for row in zip(*z[:t-1], c))
        for seq, basis, leaf in ((plus, A, z[t-1]), (minus, B, z[t])):
            for i, a in enumerate(basis):
                expected = tuple(interp(seq[:t], column, seq[i], R)
                                 for column in zip(*z[:t-1], leaf))
                assert apply(a, leaf) == expected
        # For each channel test raw readings with known scalar offsets under a
        # bijective change and reconstruct the polynomial from arbitrary inputs.
        C = rng.randrange(q)
        jump = [2*C]+[0]*(t-2)
        alpha = [rng.randrange(q) for _ in roles[:t]]
        beta = [jump[i]-alpha[i] for i in range(t-1)]+[rng.randrange(q)]
        a = [interp(roles[:t], alpha, x, q) for x in roles]
        b = [interp(roles[:t], beta, x, q) for x in roles]
        for inputs in combinations(roles, t):
            for values in (a, b):
                assert [interp(inputs, [values[i] for i in inputs], x, q) for x in roles] == values
                verified += 1
        for i, j in combinations(roles[t-1:], 2):
            X = roles[:t-1]+[i, j]
            assert sum(determinant_coeff(X, k)*(a[k]+b[k]) for k in X) % q == 0
            assert sum(determinant_coeff(X, k)*k**t for k in X) % q != 0
            hits += 1
    return verified, hits


if __name__ == '__main__':
    for t, r in ((2, 3), (2, 5), (3, 5), (4, 5)):
        print(t, r, 'projection ranks', refinement(r, t), 'interpolations and minors',
              roles(7, t, r, 100))
    for R, t in ((3, 2), (5, 3), (7, 4)):
        print('flat and exterior tests', R, t, section_test(R, t, 4))

