"""Finite checks for the compact diagonal and the two private-reading arguments."""
from cmath import exp as cexp
from collections import Counter
from itertools import permutations, product
from math import exp, log, pi, sqrt
from random import Random

rng = Random(119019)
stats = Counter()


def avg(values):
    seq = list(values)
    return sum(seq) / len(seq)


def dist(v, w):
    return avg(abs(a-b)**2 for a, b in zip(v, w))


def scale(rows, t):
    n = len(rows)
    d = [[dist(u, v) for v in rows] for u in rows]
    b = [[exp(-t * r) for r in row] for row in d]
    s = [1.] * n
    for _ in range(500):
        a = [avg(s[i]*b[i][j]*s[j] for j in range(n)) for i in range(n)]
        if max(abs(x-1) for x in a) < 1.e-12:
            break
        s = [x/sqrt(y) for x, y in zip(s, a)]
    else:
        raise AssertionError("scaling failed")
    kernel = [[s[i]*b[i][j]*s[j] for j in range(n)] for i in range(n)]
    cost = sum(d[i][j]*kernel[i][j] for i, j in product(range(n), repeat=2))/n**2
    for mask in range(1 << n):
        block = [i for i in range(n) if mask >> i & 1]
        assert sum(kernel[i][j] for i in block for j in block)+1.e-8 >= len(block)**2
        stats["psd masks"] += 1
        if not block or len(block) == n:
            continue
        other = [i for i in range(n) if not (mask >> i & 1)]
        compare = sum(sum(d[i][j] for i in h for j in h)/len(h)/n +
                      (len(h)/n)*log(n/len(h))/t for h in (block, other))
        assert cost <= compare + 1.e-8
        stats["entropy partitions"] += 1
    return s, kernel


def rotations():
    n = 4
    phases = [1, 1j, -1, -1j]
    for _ in range(6):
        a = [rng.randrange(4) for i in range(n)]
        b = [rng.randrange(4) for i in range(n)]
        types = [0, 0, 1, 1]
        pair = [[rng.randrange(4) for j in range(2)] for i in range(2)]
        base = [[rng.random()*cexp(rng.random()*2j*pi) for j in range(n)]
                for i in range(n)]
        rows = [[phases[(a[i]+b[j]+pair[types[i]][types[j]]) % 4]*base[i][j]
                 for j in range(n)] for i in range(n)]
        for i, j, l, k in product(range(n), repeat=4):
            if types[i] != types[j]:
                continue
            left = dist([phases[l]*v for v in rows[i]], [phases[k]*v for v in rows[j]])
            right = dist([phases[(l+a[i])%4]*v for v in base[i]],
                         [phases[(k+a[j])%4]*v for v in base[j]])
            assert abs(left-right) < 1.e-10
            stats["phase distances"] += 1
        sc, kc = scale(rows, 1.7)
        sd, kd = scale(base, 1.7)
        # Compare scalings in a second model with no unary rotations.
        plain = [[phases[pair[types[i]][types[j]]]*base[i][j] for j in range(n)]
                 for i in range(n)]
        sc, kc = scale(plain, 1.7)
        for i, j in product(range(n), repeat=2):
            if types[i] == types[j] and (sc[i] <= sd[i]) == (sc[j] <= sd[j]):
                assert (kc[i][j] if sc[i] <= sd[i] else kd[i][j]) <= min(kc[i][j], kd[i][j])+1.e-10
                stats["scale comparisons"] += 1
    for n in (6, 8, 10):
        for t in (0.25, 1., 4., 12.):
            scale([[rng.random()*cexp(rng.random()*2j*pi) for j in range(n)]
                   for i in range(n)], t)


S = list(permutations(range(3)))
E = S[0]


def mul(a, b):
    return tuple(a[b[i]] for i in range(3))


def inv(a):
    return tuple(a.index(i) for i in range(3))


def sign(a):
    return sum(a[i] > a[j] for i in range(3) for j in range(i+1, 3)) % 2


def conj(a, b):
    return mul(mul(a, b), inv(a))


def check_nonabelian():
    # The second component selects the two offsets, preserving bijectivity.
    X = list(product(S, repeat=2))
    for anti, l, r in product([False, True], S, S):
        def A(u):
            return (inv(u[0]), inv(u[1])) if anti else u
        def b(u):
            return l if sign(u[1]) else E
        def d(u):
            return r if not sign(u[1]) else E
        def P(u):
            return (mul(mul(b(u), A(u)[0]), d(u)), A(u)[1])
        assert len({P(u) for u in X}) == len(X)
        for x in X:
            def reading(y):
                return conj(x[0], y[0])
            def image(u):
                val = reading(A(u))
                return inv(val) if anti else val
            for u in X:
                s = image(u)
                a, c = conj(x[0], b(u)), conj(x[0], d(u))
                t = inv(s) if anti else s
                assert mul(mul(a, t), c) == reading(P(u))
                stats["S3 transports"] += 1
                stats["reversed offsets fail"] += (mul(mul(c, t), a) != reading(P(u)))
                stats["missing anti correction fails"] += (mul(mul(a, s), c) != reading(P(u)))
    assert stats["reversed offsets fail"] and stats["missing anti correction fails"]


def check_subdirect():
    # Common smaller quotient, full graph, product, and intermediate fibres.
    all_maps = [lambda x: 0]
    for i in range(3):
        all_maps.append(lambda x, i=i: x[i])
        all_maps.append(lambda x, i=i: sign(x[i]))
    all_maps.append(lambda x: sign(x[0]) ^ sign(x[1]))
    all_maps.append(lambda x: (x[2], sign(x[1])))
    Y = list(product(S, repeat=3))
    for i, j, k in product(all_maps, repeat=3):
        joint = Counter((i(y), j(y), k(y)) for y in Y)
        assert len(set(joint.values())) == 1
        zero = k((E, E, E))
        sub = [(a, b) for a, b, t in joint if t == zero]
        m = len(set(a for a, b in sub))
        if m != len(set(b for a, b in sub)):
            continue
        l = len(sub)//m
        for fixed in set(k(y) for y in Y):
            pairs = [(a, b) for a, b, t in joint if t == fixed]
            by_b = {b: {a for a, u in pairs if u == b} for _, b in pairs}
            assert len(pairs) == m*l and all(len(h) == l for h in by_b.values())
            assert all(not (h & g) or h == g for h, g in product(by_b.values(), repeat=2))
            if l == 1:
                assert len(set(next(iter(h)) for h in by_b.values())) == m
                stats["conditional bijections"] += 1
            else:
                vals = {}
                for h in by_b.values():
                    for rank, a in enumerate(sorted(h)):
                        vals[a] = 2*rank-l+1
                for b in by_b:
                    assert sum(vals[a] for a, u in pairs if u == b) == 0
                stats["smaller quotients"] += 1
                stats["proper intermediate"] += l < m
    assert stats["proper intermediate"]


def check_cyclic():
    for n in range(2, 15):
        e = [cexp(2j*pi*j/n) for j in range(n)]
        for a in range(1, n):
            if len({a*t % n for t in range(n)}) < n:
                continue
            b = rng.randrange(n)
            psi = [rng.randrange(n) for _ in range(n)]
            f = [[rng.choice([-1, 1]) for _ in range(n)] for _ in range(n)]
            w = [[e[rng.randrange(n)] for j in range(n)] for i in range(n)]
            v = [e[rng.randrange(n)] for _ in range(n)]
            for x, u in product(range(n), repeat=2):
                assert abs(e[psi[x]*(a*u+b)%n]-e[psi[x]*a*u%n]*e[psi[x]*b%n]) < 1.e-10
                stats["cyclic transports"] += 1
            for x in range(n):
                y = [f[x][j]*v[j] for j in range(n)]
                for k in range(n):
                    raw = avg(y[j]*e[-k*j%n] for j in range(n))
                    expanded = avg(y[(p+r)%n]*e[-k*p%n]*e[-k*r%n]
                                   for p, r in product(range(n), repeat=2))
                    assert abs(raw-expanded) < 1.e-10
                    stats["splitting identities"] += 1
            h = [[e[rng.randrange(n)] for j in range(n)] for i in range(n)]
            total = avg(f[x][(p+r)%n]*w[x][p]*h[x][r]*v[p*r%n]
                        for x, p, r in product(range(n), repeat=3))
            bound = avg(max(abs(avg(f[x][y]*f[u][y]*e[-k*y%n] for y in range(n)))
                            for k in range(n)) for x, u in product(range(n), repeat=2))
            assert abs(total)**2 <= bound+1.e-10
            stats["split Cauchy"] += 1


if __name__ == "__main__":
    rotations()
    check_nonabelian()
    check_subdirect()
    check_cyclic()
    for key in sorted(stats):
        print(key, stats[key])
