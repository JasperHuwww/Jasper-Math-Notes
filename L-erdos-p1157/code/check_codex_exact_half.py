"""Exact finite checks for exact-half-signs, hole-classes, joint-hole-tests.

The tests cover algebra and examples. They do not prove the uniform
small-delta assertions or the asymptotic transfer.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

V = range(4)
axes = range(3)
rng = Random(1092)
counts = Counter()


def sign(i, j):
    return (-1)**(((i >> 1)*(j & 1)) ^ ((i & 1)*(j >> 1)) ^ (j != 0))


def envelope(d):
    return (1-d)/(4-4*d+3*d*d)


corners = list(product((1, -1), repeat=4))
values = {(u, v): sum(u[j]*sign(j, k)*v[k] for j in V for k in V)
          for u in corners for v in corners}
assert min(values.values()) == -8
assert {pair for pair, r in values.items() if r == -8} == {
    (tuple(t*sign(i, j) for j in V), tuple(t*sign(k, i) for k in V))
    for i in V for t in (1, -1)}
counts["corner responses"] = len(values)


def law_test(twist):
    """Use two actual letters per label, with nonuniform laws and errors."""
    U = range(8)
    base = rng.randint(150, 600)
    wt = {t: (base+rng.randint(-8, 8) if not ((t[0]^t[1]^t[2]) & 3)
              else rng.randint(0, twist)) for t in product(U, repeat=3)}
    norm = sum(wt.values())
    wt = {t: F(w, norm) for t, w in wt.items()}
    mu = [[sum(p for t, p in wt.items() if t[r] == x) for x in U]
          for r in axes]
    joint = [Counter() for r in axes]
    for t, p in wt.items():
        for r in axes:
            joint[r][t[r], t[(r+1) % 3]] += p
    P = [{(x, y): joint[r][x, y]/(mu[r][x]*mu[(r+1) % 3][y])
          for x, y in product(U, repeat=2)} for r in axes]
    rho = max(max(row.values()) for row in P)
    delta = rho-1
    assert 0 < delta < F(1, 5)
    b = [[row[i]+row[i+4]-F(1, 4) for i in V] for row in mu]
    bstar = sum(u*u for row in b for u in row)
    cstar = sum(b[0][i]*b[1][j]*b[2][i^j] for i in V for j in V)
    H = E = diff_error = 0
    for r in axes:
        for x in U:
            for j in V:
                k = (x & 3)^j
                a = sum(mu[(r+1) % 3][y]*(rho-P[r][x, y]) for y in (j, j+4))-delta/4
                a1 = sum(mu[r-1][z]*(rho-P[r-1][z, x]) for z in (k, k+4))-delta/4
                H += mu[r][x]*(a*a+a1*a1)/2
                E += mu[r][x]*(a-a1)**2/2
                ideal = rho*(b[(r+1) % 3][j]-b[r-1][k])
                diff_error += mu[r][x]*((a-a1)**2-ideal**2)/2
    assert E == rho**2*(bstar-3*cstar)+diff_error
    assert E <= 2*H
    Jc = Ja = D = pos = two = 0
    for x, y, z in wt:
        w = mu[0][x]*mu[1][y]*mu[2][z]
        a, b1, c = P[0][x, y], P[1][y, z], P[2][z, x]
        D += w*a*b1*c
        f, g, h = rho-a, rho-b1, rho-c
        Ja += w*f*g*h
        if not ((x^y^z) & 3):
            Jc += w*f*g*h
            pos += w*a*b1*c
            two += w*(f*g+g*h+h*f)
    assert D == 1+delta**3-Ja
    assert two == 3*delta**2/4+H-E
    assert 3*Jc <= rho*two
    linear_error = sum(w*(b[r-1][(t[r]^t[(r+1) % 3]) & 3]-b[r-1][t[r-1] & 3])
                       for t, w in wt.items() for r in axes)
    if not twist:
        assert diff_error == linear_error == 0
    assert pos == ((1+delta**3)/4+rho*H-delta*rho**2*bstar+rho**3*cstar
                   -Jc+rho**2*linear_error-rho*diff_error)
    j0 = rho*delta**2/4
    assert envelope(delta) == ((1+delta**3)/4-j0)/(1+delta**3-j0)
    counts["weighted laws"] += 1


def latin(L, a, b):
    if L % 2:
        return (a+b)*((L+1)//2) % L
    q = L-1
    if a == q and b == q:
        return q
    if a == q:
        return latin(q, (b-1) % q, b)
    if b == q:
        return latin(q, a, (a+1) % q)
    return q if b == (a+1) % q else latin(q, a, b)


def single(L):
    entries = []
    for i, j in product(V, repeat=2):
        for a, b in product(range(L), repeat=2):
            c = latin(L, (a+j) % L, b)
            if (a+j) % L != b:
                entries.append((4*a+i, 4*b+j, 4*c+(i^j)))
    return entries


def apply(cols, x):
    y = 0
    for i, col in enumerate(cols):
        if (x >> i) & 1:
            y ^= col
    return y


def maps(Q):
    for cols in product(V, repeat=Q.bit_length()-1):
        yield tuple((i & 3)^apply(cols, i >> 2) for i in range(4*Q))


R = [[2, 2, 0, 0], [1, 2, 1, 1], [1, 0, 2, 0], [1, 2, 1, 1]]
S = [[0, 0, 0, 2], [1, 1, 0, 2], [0, 1, 0, 1], [1, 2, 2, 0]]
for i, j, k in product(V, repeat=3):
    r = i^k
    assert ((R[i][j]+S[j][k]-R[i][r]-S[r][k]) % 3 == 0) == (r == j)


def mixed(Q, s):
    A = {4: [2, 3], 8: [2, 4, 3]}[Q]
    assert len({u^apply(A, u) for u in range(Q)}) == Q
    entries = []
    for x, y in product(range(4*Q), repeat=2):
        i, j, k = x & 3, y & 3, (x^y) & 3
        deleted_block = ((y >> 2) == apply(A, x >> 2))
        r, t = (R[i][j], S[j][k]) if s == 3 else (j, 0)
        for a, b in product(range(s), repeat=2):
            if deleted_block:
                if (a+r) % s == b:
                    continue
                c = (latin(s, (a+r) % s, b)+t) % s
            else:
                c = (a+b) % s
            entries.append((x+4*Q*a, y+4*Q*b, (x^y)+4*Q*c))
    return entries


def dyadic(Q):
    A, B = {16: ([4, 8, 5, 10], [1, 2]),
            32: ([2, 4, 8, 16, 5], [6, 24])}[Q]
    assert len({u^apply(A, u) for u in range(Q)}) == Q
    return [(x, y, x^y) for x, y in product(range(4*Q), repeat=2)
            if (y >> 2) != (apply(A, x >> 2)^apply(B, x & 3))]


def check_table(entries, L, Q, expected):
    n = 4*L
    assert len(entries) == n*(n-4)
    links = [dict() for _ in axes]
    for e in entries:
        assert (e[0]^e[1]^e[2]) % (4*Q) == 0
        for r in axes:
            k = e[r], e[(r+1) % 3]
            assert k not in links[r]
            links[r][k] = e[r-1]
    for r in axes:
        for p in (0, 1):
            degs = Counter(k[p] for k in links[r])
            assert len(degs) == n and set(degs.values()) == {n-4}
    hist = Counter()
    forbidden = 0
    for x, y in product(range(n), repeat=2):
        if (x, y) in links[0]:
            for z in range(n):
                if (y, z) in links[1] and (z, x) in links[2]:
                    hist[(x^y^z) % (4*Q)] += 1
        else:
            for z in range(n):
                if (y, z) not in links[1] and (z, x) not in links[2]:
                    assert (x^y^z) % (4*Q) == 0
                    forbidden += 1
    assert forbidden == n**3//(4*L**2)
    assert len(hist) == 4*Q
    target = envelope(F(1, L-1))
    hits = 0
    for proj in maps(Q):
        price = F(sum(v for h, v in hist.items() if proj[h] == 0), sum(hist.values()))
        assert price >= target
        hits += (price == target)
    assert hits == expected, (L, Q, hits, expected)
    counts["ordered vertex triples"] += n**3
    counts["physical tables"] += 1
    counts["attaining projections"] += hits


def planes():
    # Dimension six. The first plane is fixed, the second is a disjoint plane.
    spaces = {tuple(sorted((u, v, u^v))) for u, v in combinations(range(1, 64), 2)}
    assert len(spaces) == 651
    projections = list(maps(16))
    both = [p for p in projections if all(p[x] for x in (4, 8, 12))]
    histogram = Counter()
    for plane in spaces:
        if set(plane) & {1, 2, 3, 4, 8, 12}:
            continue
        histogram[sum(all(p[x] for x in plane) for p in both)] += 1
    assert set(histogram) == {32, 36}
    counts["third planes"] += sum(histogram.values())


if __name__ == "__main__":
    for _ in range(24):
        law_test(0)
        law_test(2)
    for L in (4, 5, 6, 7, 8, 9, 10, 11, 16):
        check_table(single(L), L, 1, 1)
    for Q, s in ((4, 3), (4, 5), (8, 3)):
        check_table(mixed(Q, s), Q*s, Q, Q*Q)
    for Q in (16, 32):
        check_table(dyadic(Q), Q, Q, 9*Q*Q//64)
    planes()
    print(dict(counts))
