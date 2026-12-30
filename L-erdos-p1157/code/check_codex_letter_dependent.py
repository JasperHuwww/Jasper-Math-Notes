"""Exact small identities for covariance traces and letter-dependent tables.

This does not test the asymptotic hypotheses or prove the counting theorem.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd
from random import Random

rng = Random(737421)
counts = Counter()


def transpose(a):
    return list(zip(*a))


def times(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in transpose(b)] for row in a]


def gram(a):
    return times(a, transpose(a))


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def check_trace(m, ell):
    # T_s are permutation pullbacks. All class centering uses common denominator m!.
    p = []
    inv = []
    for _ in range(m):
        q = rng.sample(range(2*m), 2*m)
        p.append(q)
        inv.append([q.index(i) for i in range(2*m)])
    l = 1
    for i in range(m):
        l *= i+1
    n = 5
    cl = [rng.randrange(2) for _ in p]
    members = [[i for i in range(m) if cl[i] == c] for c in cl]
    d = [[rng.randrange(2) for _ in range(n)] for _ in p]
    r = [[l*d[i][k] - (l//len(group))*sum(d[j][k] for j in group)
          for k in range(n)] for i, group in enumerate(members)]
    # Uniform weight per diagonal block. Upper bound on the residual covariance.
    cov = gram(transpose(r))
    delta = F(max(sum(map(abs, row)) for row in cov), n*m*l*l)
    direct = 0
    for k in range(n):
        mat = [[sum(r[s][k] for s in range(m) if p[s][i] == j)
                for j in range(2*m)] for i in range(2*m)]
        b = gram(mat)
        power = b
        for _ in range(ell-1):
            power = times(power, b)
        direct += trace(power)
    words = mass = tail = 0
    a = m
    for w in product(range(m), repeat=2*ell):
        perm = list(range(2*m))
        term = [1]*n
        for h, s in enumerate(w):
            perm = list(map((p[s] if h % 2 == 0 else inv[s]).__getitem__, perm))
            term = [x*y for x, y in zip(term, r[s])]
        fixed = sum(j == u for j, u in enumerate(perm))
        words += fixed*sum(term)
        mass += abs(sum(term))
        if fixed > a:
            tail += fixed
        counts["alternating words"] += 1
    assert words == direct
    norm = n*(l*m)**(2*ell)
    assert F(mass, norm)**2 <= 2**(4*ell-2)*delta
    assert direct <= 2**(2*ell)*tail*l**(2*ell)*n + a*mass
    # Positive coupling, using unnormalized 0/1 input vectors.
    x = [[rng.randrange(2) for _ in range(n)] for _ in p[0]]
    y = [[rng.randrange(2) for _ in range(n)] for _ in p[0]]
    b = [[sum(x[i][k]*y[p[s][i]][k]*d[t][k]
              for i in range(2*m) for k in range(n))
          for t in range(m)] for s in range(m)]
    residual = sum(x[i][k]*y[p[s][i]][k]*r[s][k]
                   for s in range(m) for i in range(2*m) for k in range(n))
    averaged = sum(l//len(g)*sum(b[s][t] for t in g)
                   for s, g in enumerate(members))
    assert trace(b)*l == averaged+residual
    for h in range(1, m+1):
        err = len(set(cl))*h*2*m*n*l
        assert h*averaged <= h*err + sum(map(sum, b))*l
        counts["class bounds"] += 1


def latin_matchings(n):
    rows, cols, syms = [rng.sample(range(n), n) for _ in range(3)]
    return [[cols[(rows[i]+s) % n] for i in range(n)] for s in syms]


def check_columns(m, r):
    # Equal-sized row classes for each x, generally different subsets of base rows.
    h = rng.randrange(1, m+1)
    c = [set(rng.sample(range(m), h)) for x in range(r)]
    mask = {(x, y, j): rng.randrange(4) != 0
            for x, y, j in product(range(r), range(r), range(m))}
    g = {(i, x, j, y): int(i in c[x] and mask[x, y, j] and rng.randrange(3) != 0)
         for i, x, j, y in product(range(m), range(r), range(m), range(r))}
    for base in latin_matchings(m):
        w = {(x, y, j): F(m*g[base.index(j), x, j, y], h) for x, y, j in mask}
        a = {}
        for x, y, j in w:
            group = [k for k in range(m) if k % 2 == j % 2
                     and mask[x, y, k] == mask[x, y, j]]
            avg = sum(w[x, y, k] for k in group)/len(group)
            a[x, y, j] = min(F(1), avg)
            assert 0 <= a[x, y, j] <= mask[x, y, j]
            assert max(0, avg-1)*len(group) <= max(
                0, F(m*sum(base.index(k) in c[x] for k in group), h)-len(group))
            counts["clip charges"] += 1
        for match in latin_matchings(r):
            for x, u in product(range(r), repeat=2):
                v, y = match[x], match[u]
                direct = sum(g[i, x, base[i], v]*g[l, u, base[l], y]
                             *mask[x, y, base[l]]*mask[u, v, base[i]]
                             for i, l in product(range(m), repeat=2))

                def lower(z):
                    return (sum(z[x, v, j]*mask[u, v, j] for j in range(m))
                            *sum(z[u, y, j]*mask[x, y, j] for j in range(m))/(m*m))

                assert F(direct, h*h) == lower(w)
                counts["column factorizations"] += 1
                trial = F(0)
                for labels in product(range(m), repeat=r):
                    term = F(1)
                    for i, j in {(x, y), (x, v), (u, y), (u, v)}:
                        term *= a[i, j, labels[j]]
                    trial += term
                trial /= m**r
                if x == u:
                    assert lower(a) == trial**2
                else:
                    assert trial <= lower(a)
                counts["column samples"] += m**r


def check_selector(r):
    # Test the starting Fourier selector as a polynomial of phases mod r.
    units = [a for a in range(r) if gcd(a, r) == 1]
    for a in units:
        b = pow(a, -1, r)
        for i, j, x, y in product(range(r), repeat=4):
            phi = Counter((i*b*(y-t)+j*(a*x+t)) % r for t in range(r))
            if (i-a*j) % r == 0:
                assert phi == Counter({(i*x+j*y) % r: r})
            else:
                q = gcd(i*b-j, r)
                assert q < r and len(phi) == r//q
                assert all(phi[k] == phi[(k+q) % r] for k in range(r))
            counts["Fourier selectors"] += 1
        for c, u, v in product(units, range(r), range(r)):
            d = pow(c, -1, r)
            # Fixed swap followed by coordinate dilation (b,a).
            assert ((b*d*u) % r, (a*c*v) % r) == ((d*b*u) % r, (c*a*v) % r)
            counts["commuting moves"] += 1


def check_obstruction(m):
    def bit(v, i):
        return (v >> i) & 1
    n = 2**m
    for perm in permutations(range(m)):
        act = [sum(bit(x, j) << i for i, j in enumerate(perm)) for x in range(n)]
        hits = 0
        for i, x, u, t in product(range(m), range(n), range(n), range(n)):
            j = perm[i]
            y, v = act[u] ^ t, act[x] ^ t
            diag = bit(y, i)
            other = bit(u, j)
            test = bit(v, i) ^ bit(x, j)
            assert diag ^ other == test == bit(t, i)
            hits += (1-2*diag)*(other == 0)*(test == 0)
            counts["binary positions"] += 1
        assert 4*hits == m*n**3
    for signs in product([-1, 1], repeat=m):
        assert sum(sum(s*(-1)**bit(v, i) for i, s in enumerate(signs))**2
                   for v in range(n)) == n*m
        counts["orthogonal means"] += 1


if __name__ == "__main__":
    for m in range(2, 6):
        for ell in [2, 3]:
            for _ in range(3):
                check_trace(m, ell)
    for m in range(2, 5):
        for r in range(1, 5):
            for _ in range(3):
                check_columns(m, r)
        check_obstruction(m)
    for r in range(2, 11):
        check_selector(r)
    print(dict(counts))
