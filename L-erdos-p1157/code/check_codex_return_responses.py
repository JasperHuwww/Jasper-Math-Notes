"""Exact integer walk and Walsh identities. Retain the angular defects."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random

rng = Random(1157356)
stats = Counter()


def transpose(A):
    return list(zip(*A))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mat(A, B):
    cols = transpose(B)
    return [[dot(x, y) for y in cols] for x in A]


def inverse(A):
    n = len(A)
    W = [list(map(Fraction, x))+[Fraction(j == i) for j in range(n)]
         for i, x in enumerate(A)]
    for i in range(n):
        pos = next((j for j in range(i, n) if W[j][i]), None)
        if pos is None:
            return None
        W[i], W[pos] = W[pos], W[i]
        W[i] = [x/W[i][i] for x in W[i]]
        for j in range(n):
            if i != j:
                W[j] = [x-W[j][i]*y for x, y in zip(W[j], W[i])]
    return [x[n:] for x in W]


def char(s, x):
    return (-1)**bin(s & x).count("1")


def patterns(base, path, power, probes, positive, C, den):
    n, size = len(path), 2**len(probes)
    ix = range(n)
    codes = [sum(1 << i for i, z in enumerate(probes) if not positive(x, z))
             for x in ix]
    tests = [[int(x in C)*char(j, codes[x]) for x in ix] for j in range(size)]
    response = mat(path, transpose(tests))
    H = mat(tests, response)
    H1 = mat(mat(tests, base), transpose(tests))
    law = Counter()
    for x, y in product(C, repeat=2):
        law[codes[x], codes[y]] += path[x][y]
    assert sum(law.values()) == H[0][0]
    for i in range(size):
        assert H[i][i] >= 0
        # Both path kernels use ordinary counting, with den^power removed.
        assert H[i][i]*len(C)**(power-1) >= H1[i][i]**power
        for j in range(size):
            assert H[i][j] == sum(w*char(i, a)*char(j, b)
                                  for (a, b), w in law.items())
            uniform_sum = sum(w*sum(char(i, u)*char(j, u ^ a ^ b)
                                    for u in range(size))
                              for (a, b), w in law.items())
            assert uniform_sum == (size*H[i][i] if i == j else 0)
            stats["response entries"] += 1
    assert max(map(sum, path)) <= den**power
    left = inverse(H)
    if left is None:
        stats["singular tests"] += 1
        return
    for target in range(size):
        mass = sum(codes[x] == target for x in C)
        rhs = [char(i, target)*mass for i in range(size)]
        beta = [dot(row, rhs) for row in left]
        approx = [dot(row, beta) for row in response]
        for j in range(size):
            assert sum(approx[x] for x in C if codes[x] == j) == mass*(j == target)
        stats["exact interpolants"] += 1


def activation(half, C, P, n, G):
    # Test the column law of the endpoint-restricted half walk on each input.
    for col in transpose(half):
        w = {x: col[x] for x in C if col[x]}
        m = sum(w.values())
        if not m:
            continue
        occ = [sum(v for x, v in w.items() if (x, z) in G) for z in range(n)]
        active = [sum(v for x, v in w.items() if (x, b) in P) for b in range(n)]
        double = sum(v*u for x, v in w.items() for y, u in w.items()
                     for b in range(n) if (x, b) in P and (y, b) in P
                     and (x, P[y, b]) in G and (y, P[x, b]) in G)
        var = sum(k*(m-k) for k in occ)
        assert sum(occ) == sum(active)
        assert sum(occ)**2 <= n*sum(k*k for k in active) <= n*(2*var+double)
        rho = sum(v*u*sum(1 if ((x, z) in G) == ((y, z) in G) else -1
                          for z in range(n)) for x, v in w.items() for y, u in w.items())
        assert rho == n*m*m-4*var
        assert n*rho <= (n*m)**2-2*sum(occ)**2+2*n*double
        stats["midpoint laws"] += 1
        stats["nontrivial midpoint laws"] += int(len(w) > 1)


def board(n, E):
    ix = range(n)
    P = {(x, b): z for x, b, z in E}
    T = {(b, z): x for x, b, z in E}
    G = {(x, z) for x, b, z in E}
    out = [[0]*(n*n) for _ in ix]
    for r, b, t in E:
        for s in ix:
            if (s, t) not in T or (r, s) not in P:
                continue
            a, c = T[s, t], P[r, s]
            if ((a, b) not in P and (a, c) not in G and (b, c) not in T
                    and rng.randrange(8)):
                out[a][b*n+c] += 1
    if not any(map(sum, out)):
        return
    stats["boards"] += 1
    walk = mat(out, transpose(out))
    rotated = [[0]*n for _ in ix]
    for d, a, i in product(ix, repeat=3):
        if (a, d) in P and (i, d) in P:
            rotated[P[a, d]][P[i, d]] += walk[a][i]
    assert sum(rotated[i][i] for i in ix) <= n*sum(walk[i][i] for i in ix)
    for mode, base in enumerate((walk, rotated)):
        C = {x for x in ix if rng.randrange(6)}
        den = n**(3+mode)
        path = [[int(i == j) for j in ix] for i in ix]
        positive = (lambda x, z: (z, x) in G) if mode else (lambda x, z: (x, z) in G)
        for power in range(1, 5):
            path = mat(path, base)
            if not mode:
                half = [[int(i == j) for j in ix] for i in ix]
                for _ in range(power//2):
                    half = mat(half, base)
                if power % 2:
                    half = mat(half, out)
                assert path == mat(half, transpose(half))
                activation(half, C, P, n, G)
            for h in (1, 2):
                probes = rng.sample(list(ix), h)
                patterns(base, path, power, probes, positive, C, den)


for n in range(5, 10):
    for trial in range(10):
        add = (lambda x, b: x ^ b) if n == 8 and trial % 2 else lambda x, b: (x+b) % n
        board(n, [(x, b, add(x, b)) for x in range(n) for b in range(n)
                  if rng.random() < .61])
assert stats["exact interpolants"] and stats["nontrivial midpoint laws"]
print(dict(stats))
