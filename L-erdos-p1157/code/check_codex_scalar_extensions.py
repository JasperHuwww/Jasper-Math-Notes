"""Independent small checks of scalar extensions, weighted traces and affine products."""

from collections import Counter
from itertools import permutations, product
from random import Random

rng = Random(863710)
checked = Counter()


def group_test():
    perms = [u for u in permutations(range(5)) if
             sum(u[i] > u[j] for i in range(5) for j in range(i+1, 5)) % 2 == 0]
    n = len(perms)
    assert n == 60
    G = range(n)
    idx = {u: i for i, u in enumerate(perms)}
    mul = [[idx[tuple(u[j] for j in v)] for v in perms] for u in perms]
    inv = [row.index(0) for row in mul]

    def move(s, i, j):
        return mul[s][inv[j]], mul[inv[i]][s]

    for _ in range(4000):
        s, t, i, j, I, J = rng.choices(G, k=6)
        a, b = move(s, i, j)
        A, B = move(s, I, J)
        assert mul[inv[a]][A] == mul[j][inv[J]]
        assert mul[B][inv[b]] == mul[inv[I]][i]
        g = mul[t][inv[s]]
        assert move(t, a, b) == (mul[g][i], mul[j][mul[inv[s]][mul[g][s]]])
        checked["group relative moves"] += 1

    def centred():
        v = [rng.randrange(-5, 6) for i in range(n*n)]
        total = sum(v)
        return [x*n*n-total for x in v]

    for _ in range(6):
        F, H = centred(), centred()
        sums = []
        for s in G:
            z = sum(F[n*i+j]*H[n*mul[s][inv[j]]+mul[inv[i]][s]] for i, j in product(G, repeat=2))
            sums.append(z)
        assert 3*sum(x*x for x in sums) <= 2*n*sum(x*x for x in F)*sum(x*x for x in H)
        checked["group squared pairings"] += 1


def matrix_test(q):
    field = range(q)
    V = list(product(field, repeat=2))
    n = len(V)
    nz = range(1, q)

    def dot(x, y):
        return (x[0]*y[0]+x[1]*y[1]) % q

    def mul(l, x):
        return (l*x[0] % q, l*x[1] % q)

    def add(x, y):
        return ((x[0]+y[0]) % q, (x[1]+y[1]) % q)

    def bil(x, M, y):
        return (x[0]*(M[0]*y[0]+M[1]*y[1])+x[1]*(M[2]*y[0]+M[3]*y[1])) % q

    for _ in range(4000):
        x, X, b = rng.choices(V, k=3)
        l = rng.choice(nz)
        y, Y = add(mul(l, X), b), add(mul(l, x), b)
        M = rng.choices(field, k=4)
        R = (M[0], M[2], M[1], M[3])
        assert (bil(X, M, Y)-bil(x, R, y)-bil(X, M, b)+bil(x, R, b)) % q == 0
        assert (bil(x, M, Y)-bil(x, R, Y)-bil(x, M, b)+bil(x, R, b)) % q == 0
        checked["transposed tags"] += 1

    if q > 3:
        return
    for _ in range(4):
        # Independent arrays at four positions for the character bound.
        f, g, h, k = [{(x, y): rng.randrange(-1, 2) for x in V for y in V} for _ in range(4)]
        K = {(u, v): sum(f[x, y]*g[add(x, u), y]*h[x, add(y, v)]*k[add(x, u), add(y, v)]
                         for x, y in product(V, repeat=2)) for u, v in product(V, repeat=2)}
        for u, eta in product(V, repeat=2):
            for l in field:
                r, t = mul(l, u), mul(l, eta)
                direct = [sum(K[r, v] for v in V if (-dot(t, v)) % q == z) for z in field]
                coeff = [0]*q
                for x, y, Y in product(V, repeat=3):
                    coeff[(dot(t, y)-dot(t, Y)) % q] += f[x, y]*g[add(x, r), y]*h[x, Y]*k[add(x, r), Y]
                assert direct == coeff
                checked["line coefficients"] += 1
        if q == 3:
            proj = sum((K[u, v]-K[mul(2, u), mul(2, v)])**2 for u, v in product(V, repeat=2))
            assert (proj*(q-1))**2 <= q*(4*n**6)**2
            checked["character projections"] += 1

    def base_kernel():
        base = range(2)
        f = {(i, j, x, y): rng.randrange(-1, 2) for i, j in product(base, repeat=2)
             for x, y in product(V, repeat=2)}
        # Box average over i,I,j,J,x,y, numerator only.
        K = {}
        for u in V:
            A = {(i, I, x, y): sum(f[i, j, x, y]*f[I, j, add(x, u), y] for j in base)
                 for i, I in product(base, repeat=2) for x, y in product(V, repeat=2)}
            for v in V:
                K[u, v] = sum(t*A[i, I, x, add(y, v)] for (i, I, x, y), t in A.items())
        denom = 16*n*n
        c = {}
        for u, eta in product(V, repeat=2):
            a = [sum(K[u, v] for v in V if dot(eta, v) == l) for l in field]
            assert len(set(a[1:])) == 1
            c[u, eta] = a[0]-a[1]
            assert c[u, eta] >= 0
        assert all(sum(c[u, t] for t in V) <= denom*n for u in V)
        return K, c, denom

    for _ in range(4):
        f, cf, denom = base_kernel()
        g, cg, _ = base_kernel()
        inc = sum(cf[u, i]*cg[z, j] for u, z, i, j in product(V, repeat=4)
                  if (dot(i, z)+dot(j, u)) % q == 0)
        scalar = sum(f[u, mul(l, z)]*g[z, mul(l, u)] for l in field for u, z in product(V, repeat=2))
        assert scalar*n*n == q*inc
        # The part of the common incidence supported on bases, bounded
        # by the maximum mass on a matrix graph, in full denominators.
        best = max(sum(cf[u, (dot(u, M[:2]), dot(u, M[2:]))] for u in V)
                   for M in product(field, repeat=4))
        den = n*n*denom
        assert q*inc**2 <= (q*best+2*den)*den**3
        checked["matrix incidence bounds"] += 1


def weighted_word_test():
    for m in (3, 4, 5):
        # A cyclic base. The row and column coordinates act independently
        # after an even word. Compute the trace via the cell matrix and
        # separately via the full rectangle for short lengths.
        S = range(m)
        R = list(product(S, repeat=2))
        slopes = rng.choices(range(1, 6), k=m)
        mod = 7
        signs = [1 if z in (1, 2, 4) else -1 for z in slopes]
        cells = lambda s, r: ((s-r[1]) % m, (s-r[0]) % m)
        for t in [2, 4, 6]:
            trace = 0
            emp = Counter()
            for word in product(S, repeat=t):
                h, off = 1, 0
                for j, s in enumerate(word):
                    h = h*pow(slopes[s], (-1)**j, mod) % mod
                    off = (s-off) % m
                emp[h] += m**4*(off == 0)
                if t <= 4:
                    r = (0, 0)
                    for s in word:
                        r = cells(s, r)
                    assert (r == (0, 0)) == (off == 0)
            for x in R:
                for y in R:
                    walk = {(x, y): 1}
                    for _ in range(t):
                        new = Counter()
                        for (v, w), mass in walk.items():
                            for s in S:
                                new[cells(s, v), cells(s, w)] += mass*signs[s]
                        walk = new
                    trace += walk.get((x, y), 0)
            assert trace == sum((1 if h in (1, 2, 4) else -1)*z for h, z in emp.items())
            checked["weighted traces"] += 1


def affine_test(q):
    inv = [None]+[pow(i, -1, q) for i in range(1, q)]
    U = range(1, q)
    L = rng.sample(list(product(U, range(q))), q)

    # After an odd prefix h is the x coefficient in the second coordinate.
    def check(word):
        h, B, C = 1, 0, 0
        for j, (a, b) in enumerate(word):
            B, C = (C-b)*inv[a] % q, (a*B+b) % q
            h = h*(a if j % 2 == 0 else inv[a]) % q
        for x, y in [(0, 0), (1, 0), (0, 1)]:
            X, Y = x, y
            for a, b in word:
                X, Y = (Y-b)*inv[a] % q, (a*X+b) % q
            assert X == (h*x+B) % q and Y == (inv[h]*y+C) % q
        return h, B, C
    for j in (1, 2):
        law = Counter(check(w) for w in product(L, repeat=2*j))
        for (h, b, c), v in law.items():
            assert v == law[inv[h], -b*inv[h] % q, -c*h % q]
        checked["alternating products"] += sum(law.values())
        for axis in (0, 1):
            mu = Counter()
            for (h, b, c), v in law.items():
                mu[(h, b) if axis == 0 else (inv[h], c)] += v
            assert max(mu.values()) <= q**(2*j-1)
            conv = Counter()
            for (a, b), v in mu.items():
                for (u, w), z in mu.items():
                    conv[a*u % q, (a*w+b) % q] += v*z
            assert sum(v*v for v in conv.values()) == sum(v*conv[inv[h], -b*inv[h] % q] for (h,b), v in conv.items())
            checked["product energies"] += 1


if __name__ == "__main__":
    group_test()
    for q in (2, 3, 5, 7):
        matrix_test(q)
        if q > 2:
            affine_test(q)
    weighted_word_test()
    for key, count in sorted(checked.items()):
        print(f"{key}: {count}")
