"""Small complex checks for the Gaussian contractions and projection tests."""
from cmath import exp
from collections import Counter
from itertools import product
from math import sqrt, pi
from random import Random

from check_codex_latin_catalan import pairings, cross
from check_codex_latin_tensors import octs

rng = Random(197416)
stats = Counter()


def adj(A):
    return [[x.conjugate() for x in row] for row in zip(*A)]


def mul(A, B):
    cols = list(zip(*B))
    return [[sum(u*v for u, v in zip(row, col)) for col in cols] for row in A]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def add(A, B):
    return [[a+b for a, b in zip(x, y)] for x, y in zip(A, B)]


def tr(A):
    return sum(row[i] for i, row in enumerate(A))


def sq(A):
    return sum(abs(x)**2 for row in A for x in row)


def frame(n, r):
    D = [exp(2j*pi*rng.random())/sqrt(n) for _ in range(n)]
    J = rng.sample(range(n), r)
    return [[D[i]*exp(2j*pi*i*k/n) for k in J] for i in range(n)]


def proj(n, r):
    if not r:
        return [[0]*n for _ in range(n)]
    F = frame(n, r)
    return mul(F, adj(F))


def mix(A, R):
    return [[[sum(c*t for c, t in zip(col, z)) for z in zip(*row)] for row in zip(*A)]
            for col in zip(*R)]


def tree(B, h):
    # Enumerate walks directly on the word tree using the two matrix blocks.
    n = len(B[0])
    adjoints = [adj(Bi) for Bi in B]
    frontier = {(): eye(n)}
    for step in range(2*h):
        new = {}
        for word, term in frontier.items():
            dest = [(word+(i,), i) for i in range(len(B))] if len(word) < 2*h-step else []
            if word:
                dest.append((word[:-1], word[-1]))
            for next_word, i in dest:
                val = mul((adjoints if step % 2 else B)[i], term)
                new[next_word] = add(new[next_word], val) if next_word in new else val
        frontier = new
    return tr(frontier[()])


def wick(B, h):
    n = len(B[0])
    adjoints = [adj(Bi) for Bi in B]
    answer = 0j
    for M in pairings(tuple(range(2*h))):
        ids = {j: i for i, pair in enumerate(M) for j in pair}
        s = 0j
        for labels in product(range(len(B)), repeat=h):
            value = eye(n)
            for i in range(2*h):
                T = adjoints if i % 2 else B
                value = mul(T[labels[ids[i]]], value)
            s += tr(value)
        if not cross(M):
            answer += s
    return answer


def four(A, R, raw):
    n = len(A[0])
    B = mix(A, R)
    Q = mul(R, list(zip(*R)))
    # Four interlaced positions with two equal orientations per paired index.
    X, Y, Z, W = [frame(n, n) for _ in range(4)]

    def contract(a, b, c, d):
        T = X
        for V in (a, Y, adj(b), Z, c, W, adj(d)):
            T = mul(T, V)
        return tr(T)

    scalar = sum(contract(a, b, a, b) for a, b in product(B, repeat=2))
    expanded = 0j
    wrong = 0j
    P = mul(R, adj(R))
    for i, j, k, l in product(range(n), repeat=4):
        t = contract(A[i], A[j], A[k], A[l])
        expanded += Q[i][k]*Q[j][l].conjugate()*t
        wrong += P[i][k]*P[j][l].conjugate()*t
    assert abs(scalar-expanded) < 1e-8
    assert abs(scalar)**4 <= raw/n+1e-7
    stats["wrong transpose separated"] += int(abs(wrong-scalar) > 1e-6)
    stats["K4 contractions"] += 1


def projection(H, A, k):
    n = len(A[0])
    R = frame(n, k)
    P = mul(R, adj(R))
    U, W = [proj(n, rng.randrange(1, n+1)) for _ in range(2)]
    B = mix(A, R)
    actual = sum(sq(mul(mul(W, V), U)) for V in B)/n
    value = xy = xz = yz = dx = dy = dz = 0j
    for ((x, y), z), ((u, v), t) in product(H.items(), repeat=2):
        c = A[z][y][x].conjugate()*A[t][v][u]/n
        a, b, d = U[u][x], W[y][v], P[t][z]
        e = int(t == z)-d
        value += c*a*b*d
        xy += c*a*b*(z == t)
        xz += c*a*e*(y == v)
        yz += c*b*e*(x == u)
        if (x, y) == (u, v):
            dx += c*a*b
            dy += c*a*e
            dz += c*b*e
    assert abs(value-actual) < 1e-8
    assert actual+1e-8 >= xy.real-min(xz.real, yz.real)
    for i, j, h, agg, diagonal in [(0, 1, 2, xy, dx), (0, 2, 1, xz, dy), (1, 2, 0, yz, dz)]:
        T = [(x, y, z) for (x, y), z in H.items()]
        costs = []
        for axis in (i, j):
            nbr = [{t[h] for t in T if t[axis] == v} for v in range(n)]
            costs.append(max(len(nbr[s] & nbr[t]) for s in range(n) for t in range(s)))
        assert abs(agg-diagonal) <= sqrt(costs[0]*costs[1])/n+1e-8
        stats["pair projections"] += 1


def mass_test():
    # Rectangular nonnegative flows. Diagonal weights are the two unsatisfied margins.
    for _ in range(200):
        n = rng.randrange(3, 10)
        D = [[rng.random()**3 for _ in range(n)] for _ in range(n)]
        norm = 1.01*max(map(sum, D+list(zip(*D))))
        D = [[v/norm for v in row] for row in D]
        x = [1-sum(col) for col in zip(*D)]
        y = [1-sum(row) for row in D]
        assert abs(sum(x)-sum(y)) < 1e-8
        t = 10**rng.randrange(1, 13)
        A = [[v/(t*y[j]*x[i]) for i, v in enumerate(row)] for j, row in enumerate(D)]
        C = max(1, max(map(sum, A+list(zip(*A)))))
        m = rng.randrange(2, 8)
        l = min(range(m), key=lambda l: sum(t**(-.25-(l+1)/(2*m)) <= r < t**(-.25-l/(2*m)) for r in x))
        a = .25+l/(2*m)
        h = a+1/(4*m)
        U = [i for i in range(n) if x[i] >= t**(-a)]
        W = [j for j in range(n) if y[j] >= t**(h-1)]
        assert sum(A[j][i] for i in U for j in W)/n <= t**(-1/(4*m))+1e-8
        bound = 1+sum(x)/n-2*t**(-.25)-1/m-C*t**(-1/(4*m))
        assert (len(U)+len(W))/n >= bound-1e-8
        stats["dimension tests"] += 1


if __name__ == "__main__":
    for n in (2, 3, 4):
        for j in range(6):
            H = {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)
                 if not j or rng.randrange(5)}
            A = [[[rng.choice([1, 1j, -1, -1j])/sqrt(n) if H.get((x, y)) == s else 0
                   for x in range(n)] for y in range(n)] for s in range(n)]
            for k in range(1, n+1):
                projection(H, A, k)
            R = frame(n, min(n-1, 2))
            four(A, R, octs(n, H))
            B = mix(A, R)
            for h in (1, 2, 3):
                assert abs(tree(B, h)-wick(B, h)) < 1e-8
                stats["tree traces"] += 1
    mass_test()
    assert stats["wrong transpose separated"] >= 5
    print(dict(stats))
