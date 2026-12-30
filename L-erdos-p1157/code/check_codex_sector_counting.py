"""Independent finite checks of sector-counting.md using integer sums and Jacobi."""
from collections import Counter
from itertools import product
from math import sqrt, isclose
from random import Random

rng = Random(20261230)
totals = Counter()


def near(u, v):
    assert isclose(u, v, abs_tol=2e-8, rel_tol=2e-8), (u, v)


def eigenvalues(a, vectors=False):
    # Small real symmetric matrices only.
    m = len(a)
    if vectors:
        vmat = [[int(i == j) for j in range(m)] for i in range(m)]
    for _ in range(60):
        largest = 0.
        for i in range(m):
            for j in range(i):
                b = a[i][j]
                largest = max(largest, abs(b))
                if abs(b) < 1.e-13:
                    continue
                z = (a[j][j]-a[i][i])/(2*b)
                t = (1 if z >= 0 else -1)/(abs(z)+sqrt(1+z*z))
                c = 1/sqrt(1+t*t)
                s = t*c
                for l in range(m):
                    if l == i or l == j:
                        continue
                    u, v = a[i][l], a[j][l]
                    a[l][i] = a[i][l] = c*u-s*v
                    a[l][j] = a[j][l] = s*u+c*v
                if vectors:
                    for row in vmat:
                        u, v = row[i], row[j]
                        row[i], row[j] = c*u-s*v, s*u+c*v
                a[i][i] -= t*b
                a[j][j] += t*b
                a[i][j] = a[j][i] = 0.
        if largest < 1.e-10:
            if vectors:
                return [(a[i][i], [row[i] for row in vmat]) for i in range(m)]
            return sorted(a[i][i] for i in range(m))
    raise AssertionError("Jacobi iteration did not converge")


def fourth(a, n):
    return sum(sum(a[x, y]*a[u, y] for y in range(n))**2
               for x, u in product(range(n), repeat=2))


def test(n, iteration):
    p = range(n)
    pairs = list(product(p, repeat=2))
    seq = [rng.sample(p, n) for _ in range(3)]
    board = {(x, y): seq[2][(seq[0][x]+seq[1][y]) % n]
             for x, y in pairs if iteration == 0 or rng.random() < .79}
    M = [{x: y for (x, y), z in board.items() if z == s} for s in p]
    inv = [{y: x for x, y in m.items()} for m in M]
    arm = [(s, x, m[x], z, m[z]) for s, m in enumerate(M)
           for x, z in product(m, repeat=2)]
    rect = list(product(p, repeat=4))
    walk = [(s, (x, u, y, v), (inv[s][y], inv[s][v], m[x], m[u]))
            for s, m in enumerate(M)
            for x, u in product(m, repeat=2)
            for y, v in product(inv[s], repeat=2)]

    def h(k, r):
        x, u, y, v = r
        return k[x, y]*k[x, v]*k[u, y]*k[u, v]

    def B(f, g):
        return sum(f(r)*g(t) for _, r, t in walk)/n**5

    def spectrum(mask, delete):
        def key(r):
            x, u, y, v = r
            return min(x, u), max(x, u), min(y, v), max(y, v)
        mult = Counter(key(r) for r in rect if h(mask, r) and
                       (not delete or r[0] != r[1] and r[2] != r[3]))
        ind = {r: j for j, r in enumerate(mult)}
        raw = Counter((key(r), key(t)) for _, r, t in walk)
        mat = [[raw[r, t]/(n*sqrt(mult[r]*mult[t])) for t in ind]
               for r in ind]
        assert all(mat[x][y] == mat[y][x] for x, y in product(range(len(mat)), repeat=2))
        trace2 = sum(v*v for row in mat for v in row)
        vals = eigenvalues(mat)
        near(trace2, sum(v*v for v in vals))
        totals["spectra"] += 1
        return sorted(vals + [0., 0.])[-2]

    one = {a: 1 for a in pairs}
    raw2 = spectrum(one, False)
    near(B(lambda r: 1, lambda r: 1), sum(len(m)**4 for m in M)/n**5)
    lower = sum((len(m)*(len(m)-1)/(n*(n-1)))**2 for m in M)/n
    assert raw2+1.e-9 >= lower
    if n == 3 and iteration == 0:
        near(raw2, 1)
    for mask in (one, {a: int(rng.random() < .76) for a in pairs},
                 {a: int((a[0]-a[1]) % n != 0) for a in pairs}):
        lam = spectrum(mask, True)
        nu = 1-(1-1/n)**2
        zeta = sum(abs(mask[x, v]-mask[z, y]) for s, x, y, z, v in arm)/n**3
        k = {a: rng.choice([-1, 0, 1])*mask[a] for a in pairs}
        l = {a: rng.choice([-1, 1])*mask[a] for a in pairs}
        H = lambda r: h(mask, r)
        K = lambda r: h(k, r)
        L = lambda r: h(l, r)
        pull = [{(x, y): k[inv[s][y], m[x]] if x in m and y in inv[s] else 0
                 for x, y in pairs} for s, m in enumerate(M)]
        cut = max(abs(sum(k[x, y] for x in p if a >> x & 1
                          for y in p if b >> y & 1))
                  for a, b in product(range(2**n), repeat=2))/n**2
        off = B(K, H)
        assert abs(off) <= min(4*cut, fourth(k, n)/n**4)+4*zeta+1.e-10
        assert B(K, K) <= 2*lam+4*cut+4*zeta+4*nu+1.e-10
        mixed = B(L, K)
        near(mixed, sum(fourth({a: l[a]*ks[a] for a in pairs}, n) for ks in pull)/n**5)
        image = Counter()
        for _, r, t in walk:
            image[r] += K(t)
        near(sum(v*v for v in image.values())/n**6,
             sum(fourth({a: ks[a]*kt[a] for a in pairs}, n)
                 for ks, kt in product(pull, repeat=2))/n**6)
        g = {a: rng.choice([-1, 1]) for a in board}
        N = sum(g[x, y]*g[z, v]*k[x, v]*k[z, y] for s, x, y, z, v in arm)/n**3
        assert N**4 <= B(K, K)+1.e-10
        totals["mask tests"] += 1
    ones = lambda r: 1
    for _ in range(5):
        f, g = ([rng.randint(-2, 2) for x in p] for j in range(2))
        U = lambda r: (f[r[0]]+f[r[1]])/2
        R = lambda r: f[r[0]]*f[r[1]]
        J = lambda r: g[r[2]]*g[r[3]]
        near(B(U, ones), sum(len(m)**3*sum(f[x] for x in m) for m in M)/n**5)
        near(B(U, U), B(R, ones))
        near(B(U, U), sum(len(m)**2*sum(f[x] for x in m)**2 for m in M)/n**5)
        near(B(R, R), sum(sum(f[x] for x in m)**4 for m in M)/n**5)
        near(B(R, J), sum(len(m)**2*sum(f[x]*g[y] for x, y in m.items())**2
                          for m in M)/n**5)
        totals["unary identities"] += 5
    totals["boards"] += 1


def model(n):
    def density():
        v = [rng.randint(0, 5) for i in range(n)]
        v[rng.randrange(n)] += 1
        return [n*a/sum(v) for a in v]
    r, c, t = density(), density(), density()
    p = range(n)
    beta = 1/max(t)
    h = {(s, x, y): beta*t[s]*r[x]*c[y]*rng.choice([0, .35, 1])
         for s, x, y in product(p, repeat=3)}
    a = {(x, y): sum(h[s, x, y] for s in p)/n for x, y in product(p, repeat=2)}
    d = sum(a.values())/n**2
    exact = sum(h[s, x, y]*h[s, u, v]*a[x, v]*a[u, y]
                for s, x, y, u, v in product(p, repeat=5))/n**5
    bound = d**6/(beta**2*(sum(v**(2/3) for v in t)/n)**3)
    assert exact+1.e-10 >= bound
    totals["weighted models"] += 1


if __name__ == "__main__":
    for n in range(2, 6):
        for i in range(9):
            test(n, i)
        for i in range(175):
            model(n)
    print(dict(totals))
