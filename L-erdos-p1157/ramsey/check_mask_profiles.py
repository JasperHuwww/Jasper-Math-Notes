"""Finite accounting for mask-profiles and mask-saturation, Python 3.9+."""

from fractions import Fraction as Fr
from itertools import product
from random import Random

SEED = 1157278
rng = Random(SEED)


def cut_num(rows):
    """Signed cut numerator from a rectangular array of integers."""
    columns = len(rows[0])
    return max(sum(abs(sum(a * b for a, b in zip(row, signs))) for row in rows)
               for signs in product((-1, 1), repeat=columns))


def check_transitions():
    legal = {(0, 0), (1, 2), (2, 1), (2, 2)}
    cases = 0
    for s, t, d in product(range(3), range(3), range(2)):
        q, a = int(s == 0), int(s < 2)
        r, b = int(t == 0), int(t < 2)
        table = [[q, 0, 0], [0, 0, a-q], [0, b-r, 1-a-b+q]]
        bad = int(d and (s, t) not in legal)
        assert d*abs(q-r) <= bad
        for u, v in product(range(3), repeat=2):
            assert d*abs(int((s, t) == (u, v)) - table[u][v]) <= 2*bad
        cases += 1
    for p, q, r in product(range(11), repeat=3):
        assert q*max(0, p-q) <= q*max(0, p-r) + p*abs(q-r)
        cases += 1
    return cases


def trial(n, periodic):
    points = range(n)
    labels = rng.sample(list(points), n)
    syms = rng.sample(list(points), n)
    # A partial group table. In the periodic tests the three masks come
    # from a quotient by parity, with a pivot-specific pair of cosets.
    E = [(x, k, syms[(x+labels[k]) % n]) for x, k in product(points, repeat=2)
         if rng.randrange(4)]
    F = [[0]*n for _ in points]
    H = [[0]*n for _ in points]
    G = [[0]*n for _ in points]
    nt = [[None]*n for _ in points]
    for x, k, z in E:
        assert F[x][k] == H[k][z] == G[x][z] == 0
        F[x][k] = H[k][z] = G[x][z] = 1
        nt[z][x] = k
    piv = rng.sample(list(points), rng.randint(1, n))
    h = len(piv)
    A, B, C = {}, {}, {}
    for i in piv:
        if periodic:
            u, v = rng.randrange(2), labels[i] % 2
            A[i] = [int(x % 2 == u) for x in points]
            B[i] = [int(labels[k] % 2 == v) for k in points]
            C[i] = [int(syms.index(z) % 2 == (u+v) % 2) for z in points]
        else:
            A[i] = [F[x][i]*rng.randrange(2) for x in points]
            B[i] = [rng.randrange(2) for k in points]
            C[i] = [0]*n
            for x, k, z in E:
                if i == k:
                    C[i][z] = A[i][x]
        assert sum(A[i]) == sum(C[i])
        tri = [(A[i][x], B[i][k], C[i][z]) for x, k, z in E]
        bad = sum(a+b+c == 2 for a, b, c in tri)
        selected = sum(b*abs(a-c) for a, b, c in tri)
        loss = sum(a*c for a, b, c in tri) - sum(a*b*c for a, b, c in tri)
        assert bad == selected+loss
        if periodic:
            assert bad == 0
    m = {i: sum(A[i]) for i in piv}
    d = Fr(sum(m.values()), n*n)
    beta = Fr(cut_num([[n*B[i][k]-m[i] for k in points] for i in piv]), h*n*n)
    df, dh, dg = (Fr(cut_num([[2*b-1 for b in row] for row in table]), 2*n*n)
                  for table in (F, H, G))
    total, samples = 0, 0
    first, second = 0, 0
    for k in points:
        J = [[0]*n for _ in points]
        for x, j, z in E:
            if j in B:
                J[x][z] = B[j][k]
        for i, t in product(piv, points):
            seed = [B[i][l] if l is not None else 0 for l in nt[t]]
            pull = [sum(J[x][z]*seed[x] for x in points) for z in points]
            for z in points:
                first += abs(n*pull[z]-m[i]*sum(J[x][z]*G[x][t] for x in points))
                second += m[i]*abs(sum(J[x][z]*(2*G[x][t]-1) for x in points))
            for y in points:
                raw = sum(J[y][z]*pull[z] for z in points)
                total += abs(Fr(raw, n*n)-Fr(m[i], n)*d*d/8)
                samples += 1
    assert Fr(first, samples*n*n) <= beta
    assert Fr(second, 2*samples*n*n) <= dg
    assert total/samples <= beta + dg + (dh+beta/2)/2 + d*(df+beta/2)/4

    weights = 0
    L = rng.sample(list(points), rng.randint(1, n))
    for b in [1, 2, 3]:
        # Telescoping cost for tuple coverage with independent repetitions.
        cut_a = Fr(cut_num([[n*A[i][x]-m[i] for x in points] for i in piv]), h*n*n)
        err = 0
        target_err = 0
        for ids in product(piv, repeat=b):
            count = sum(all(A[i][x] for i in ids) for x in L)
            mass = 1
            for i in ids:
                mass *= m[i]
            err += abs(count*n**b - len(L)*mass)
            weights += 1
        assert Fr(err, h**b*n**(b+1)) <= b*cut_a
        for ks in product(points, repeat=b):
            count = sum(all(B[i][k] for k in ks) for i in piv)
            target_err += abs(count*n**b - sum(m[i]**b for i in piv))
            weights += 1
        assert Fr(target_err, h*n**(2*b)) <= b*beta
    return len(E)*h, samples, weights


def main():
    transitions = check_transitions()
    tally = [0, 0, 0]
    cases = 0
    for n in range(2, 8):
        for rep in range(16):
            vals = trial(n, n % 2 == 0 and rep % 2 == 0)
            tally = [a+b for a, b in zip(tally, vals)]
            cases += 1
    print("seed", SEED, "scalar tests", transitions, "tables", cases,
          "cell probes", tally[0], "round trips", tally[1], "tuple tests", tally[2])


if __name__ == "__main__":
    main()
