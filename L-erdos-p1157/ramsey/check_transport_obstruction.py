"""Finite accounting checks. No asymptotic or formal certification."""
from collections import Counter
from itertools import product, combinations
from math import comb, lcm
from random import Random

from check_crossed_spectrum import dot, mm, mv, trace
from check_transport_spaces import crossed, transpose

rng = Random(1157251)
count = Counter()


def signs(n):
    return [rng.choice((-1, 1)) for _ in range(n)]


def gram(v):
    return mm(v, transpose(v))


def weights(n):
    # All products are stored as integer numerators.
    labels = range(n)
    pairs = list(product(labels, repeat=2))
    B = gram([[rng.randrange(2) for _ in range(n+1)] for _ in labels])
    W = [[1 for _ in labels] for _ in labels]
    for _ in range(4):
        r = rng.randrange(1, 6)
        g = gram([signs(r) for _ in labels])
        W1 = [[W[i][j]*(r+g[i][j]) for j in labels] for i in labels]
        for C in (B, [[1]*n]*n):
            assert sum(C[i][j]*(W1[i][j]-r*W[i][j]) for i, j in pairs) >= 0
            count["schur_steps"] += 1
        W = W1
    # Greedy triangle-free graph, possibly nonbipartite.
    D = [[0]*n for _ in labels]
    edges = list(combinations(labels, 2))
    rng.shuffle(edges)
    for i, j in edges:
        if not dot(D[i], D[j]):
            D[i][j] = D[j][i] = 1
    assert trace(mm(gram(D), D)) == 0
    W2 = gram(W)
    cubic = trace(mm(W, W2))
    assert n**3*cubic >= sum(map(sum, W))**3
    assert cubic <= 3*sum(W[i][j]*W2[i][j] for i, j in pairs if not D[i][j])
    count["triangle_charges"] += 1


def cube(b):
    labels = list(range(2**b))
    for mask in range(1, 1 << (2**b)):
        points = [j for j in labels if mask >> j & 1]
        if len(points) < b+1:
            continue
        if not all(any(bin(i & j).count('1') % 2 != bin(i & points[0]).count('1') % 2
                       for j in points[1:]) for i in labels[1:]):
            continue
        reached = {0}
        for _ in range(b):
            reached = {x ^ y for x in reached for y in points}
        assert len(reached) == 2**b
        count["affine_supports"] += 1


def trial(n, full):
    R = range(n)
    def fresh():
        a = list(R)
        rng.shuffle(a)
        return a
    rows, cols, syms = fresh(), fresh(), fresh()
    M = [[syms[(rows[x]+cols[i]) % n] if full or rng.random() < 0.63
          else -1 for x in R] for i in R]
    active = {i for i in R if rng.random() < 0.85}
    f = [[1 if M[i][x] >= 0 else -1 for i in R] for x in R]
    C = [signs(n) for _ in R]
    cls = [rng.randrange(n//2+1) for _ in R]
    U = [[j for j in R if cls[j] == cls[x]] if cls[x] else [] for x in R]
    d = lcm(*[len(a) or 1 for a in U])
    for axis in (0, 1):
        # Mask on the unsmoothed axis. Entries have denominator d.
        W, signed = [], []
        err = 0
        for i in R:
            A, B = [], []
            for x in R:
                a, b = [0]*n, [0]*n
                q, j = (x, i) if axis == 0 else (i, x)
                if j in active:
                    for p in U[q]:
                        y, k = (p, i) if axis == 0 else (x, p)
                        z = M[k][y]
                        unit = d//len(U[q])
                        err += unit*(f[x][i] != f[y][k])
                        if z >= 0:
                            a[z] += unit
                            b[z] += unit*C[k][y]
                A.append(a)
                B.append(b)
            W.append(A)
            signed.append(B)
        for i, x in product(R, repeat=2):
            assert sum(W[i][x]) <= d
            assert sum(W[j][x][i] for j in R) <= d
            assert sum(W[x][j][i] for j in R) <= d
            count["slice_bounds"] += 3
        total = original = 0
        for z in R:
            orig = [(x, i) for x, i in product(R, repeat=2) if M[i][x] == z]
            original += sum(f[x][j] == f[y][i] for (x, i), (y, j) in product(orig, repeat=2))
            support = [(x, i, W[i][x][z]) for x, i in product(R, repeat=2) if W[i][x][z]]
            total += sum(a*b for (x, i, a), (y, j, b) in product(support, repeat=2)
                         if f[x][j] == f[y][i])
        assert total <= original*d*d+2*n*d*err
        count["angle_charges"] += 1
        if n <= 5:
            for op in (lambda x: x, transpose):
                T, tau = crossed(list(map(op, W)))
                S, stau = crossed(list(map(op, signed)))
                assert stau <= tau
                assert all(abs(a) <= b for p, q in zip(S, T) for a, b in zip(p, q))
                # Root cap in product units. Each of the 16 tables contributes d.
                assert tau <= n*max((max(row) for A in W for row in A))*d**15
                count["trace_caps"] += 1

    # Double step with independent labels, holding the comparison probe fixed.
    J = [[sum(int(M[i][x] == z) for i in active) for z in R] for x in R]
    assert all(v in (0, 1) for row in J for v in row)
    K = gram(J)
    v, u, s = signs(n), signs(n), signs(n)
    start = [rng.randrange(2) for _ in R]
    flip = sum(u[x] != s[i]*C[i][x]*v[M[i][x]]
               for i in active for x in R if M[i][x] >= 0)
    inv = [{z: x for x, z in enumerate(M[i]) if z >= 0} for i in R]
    power = start[:]
    unsigned, signed = [0]*n, [0]*n
    for j in range(3):
        mass, corr = [0]*n, [0]*n
        for word in product(active, repeat=2*j):
            for x in R:
                if not start[x]:
                    continue
                y, val = x, u[x]
                for a, b in zip(word[::2], word[1::2]):
                    z = M[a][y]
                    if z not in inv[b]:
                        break
                    val *= C[a][y]*s[a]
                    y = inv[b][z]
                    val *= C[b][y]*s[b]
                else:
                    mass[y] += 1
                    corr[y] += val
                    count["defined_paths"] += 1
        assert mass == power
        scale = comb(2, j)*n**(4-2*j)
        for y in R:
            unsigned[y] += mass[y]*scale
            signed[y] += corr[y]*scale
        power = mv(K, power)
    z = start[:]
    for _ in range(2):
        z = [a+n*n*b for a, b in zip(mv(K, z), z)]
    assert z == unsigned
    # Denominator of either lazy output is 4*n^4. Mean word length is 2.
    assert sum(abs(signed[y]-u[y]*unsigned[y]) for y in R) <= 16*n**3*flip
    count["lazy_products"] += 1

    # Triple product test before removing the H mask, with arbitrary sets
    # depending on the probe. No assumption of exact finite cut uniformity.
    D = [[int(any(M[i][x] == t for i in active)) for t in R] for x in R]
    H = [[2*int(t in inv[i])-1 for t in R] for i in R]
    for k in R:
        blocks = [[rng.randrange(2) for _ in R] for _ in range(3)]
        h = H[k]
        seeds = [mv(transpose(D), a) for a in blocks]
        direct = sum(h[t]*seeds[0][t]*seeds[1][t]*seeds[2][t] for t in R)
        expanded = cap = 0
        for x, y, z0 in product(R, repeat=3):
            r = sum(h[t]*D[x][t]*D[y][t]*D[z0][t] for t in R)
            cap += abs(r)
            expanded += blocks[0][x]*blocks[1][y]*blocks[2][z0]*r
        assert direct == expanded and abs(direct) <= cap
        count["mask_removals"] += 1


def scalar_check(n):
    # A finite residual calculation for the two scalar comparisons.
    R = range(n)
    bit = lambda: rng.randrange(2)
    a, b = [bit() for _ in R], [bit() for _ in R]
    r, p = signs(n), signs(n)
    rev, fwd = signs(n), signs(n)
    h, g = [[bit() for _ in R] for _ in R], [[bit() for _ in R] for _ in R]
    common = [x*y for x, y in zip(a, b)]
    # z-sign test and x-sign test from a fixed pair of labels.
    for mask, w, scalar, row in ((h, [1]*n, rev, p),
                                  (g, common, [x*y for x, y in zip(rev, fwd)], r)):
        full = sum(w[x]*(scalar[k] != row[x]) for k, x in product(R, repeat=2))
        actual = sum(mask[k][x]*w[x]*(scalar[k] != row[x]) for k, x in product(R, repeat=2))
        e = sum((2*mask[k][x]-1)*w[x] for k, x in product(R, repeat=2))
        t = sum((2*mask[k][x]-1)*w[x]*scalar[k]*row[x] for k, x in product(R, repeat=2))
        assert 4*actual-2*full == e-t
        assert min(scalar.count(1), scalar.count(-1))*sum(w) <= full
        count["scalar_cuts"] += 1
    # Finite Jensen error for averaging over a whole aligned class.
    sig = signs(n)
    c = signs(n)
    u = signs(n)
    v = [signs(n) for _ in R]
    for deg in range(1, 5):
        ks = rng.choices(list(R), k=deg)
        y = 1
        for k in ks:
            y *= sig[k]*u[k]
        defects = []
        for j in R:
            z = 1
            for k in ks:
                z *= c[j]*v[k][j]
            defects.append(a[j]*(y-z))
        orig = sum(a[j]*(sig[k]*u[k]-c[j]*v[k][j])**2 for j in R for k in ks)
        assert sum(defects)**2 <= n*sum(z*z for z in defects) <= n*orig
        count["averaged_products"] += 1


def direction_test(n):
    # Orthogonal directions in counting norm squared n (Hadamard order).
    R = range(n)
    H = [[(-1)**bin(i & j).count("1") for j in R] for i in R]
    for b in range(1, n+1):
        p, q = list(R), list(R)
        rng.shuffle(p)
        rng.shuffle(q)
        U, V = [H[i] for i in p[:b]], [H[i] for i in q[:b]]
        J = mm(transpose(U), V)
        G = [[rng.randrange(2) for _ in R] for _ in R]
        assert sum(x*x for row in J for x in row) == b*n*n
        total = sum(G[x][z]*J[x][z]**2 for x, z in product(R, repeat=2))
        bias = sum((2*G[x][z]-1)*U[i][x]*U[j][x]*V[i][z]*V[j][z]
                   for i, j, x, z in product(range(b), range(b), R, R))
        assert 2*total == b*n*n+bias
        # Maximal exact agreement for a freely chosen multiplier at each entry.
        matches = sum(G[x][z]*(abs(J[x][z]) == b) for x, z in product(R, repeat=2))
        assert b*b*matches <= total
        count["direction_caps"] += 1


def block_check(n):
    # A two by two arrangement of independent partial Latin tables.
    # No flip or half condition is forced. Retain the exact defects.
    R = range(n)
    tables = {}
    ranges = {}
    for a, b in product(range(2), repeat=2):
        p, q, r = (list(R) for _ in range(3))
        for order in (p, q, r):
            rng.shuffle(order)
        t = [[r[(p[x]+q[i]) % n] if rng.randrange(2) else -1 for x in R]
             for i in R]
        tables[a, b] = t
        ranges[a, b] = [set(row)-{-1} for row in t]

    def charges(a, b, i, c, k):
        # The sign of the probe belongs to the row side a xor b xor c.
        h = ranges[a ^ b ^ c, c][k]
        x = tables[a, b][i]
        y = tables[a, c][k]
        P = [(y[j] != -1, x[j] in h) for j in R if x[j] != -1]
        agreement = sum(u == v for u, v in P)
        both = sum(u and v for u, v in P)
        imbalance = len(P)-sum(u+v for u, v in P)
        assert agreement == 2*both+imbalance
        return agreement, both, imbalance

    for a, b, c in product(range(2), repeat=3):
        for i, k in product(R, repeat=2):
            x, y = tables[a, b][i], tables[a, c][k]
            hi, hk = ranges[a ^ b ^ c, b][i], ranges[a ^ b ^ c, c][k]
            w, positive, err = charges(a, b, i, c, k)
            z, reverse, err2 = charges(a, c, k, b, i)
            joint = [j for j in R if min(x[j], y[j]) >= 0]
            failed = sum((x[j] in hk) == (y[j] in hi) for j in joint)
            assert abs(positive+reverse-len(joint)) <= failed
            assert abs(w+z-2*len(joint)-err-err2) <= 2*failed
            count["two_block_reversals"] += 1
            if b != c:
                count["cross_block_reversals"] += 1


if __name__ == "__main__":
    for n in range(2, 8):
        for case in range(16):
            weights(n)
            trial(n, case % 5 == 0)
    for b in range(1, 5):
        cube(b)
    for n in (2, 4, 8):
        for _ in range(32):
            block_check(n)
            scalar_check(n)
            direction_test(n)
    print(dict(count))
