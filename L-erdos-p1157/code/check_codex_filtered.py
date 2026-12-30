"""Finite accounting checks for filtered-descent.md and unweighted-shadows.md."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from math import sqrt

from check_codex_descent import dot, mv, sorted_eig, gram, normalize
from check_codex_spectrum import tr, mul, diag


def orthonormal(vectors):
    basis = []
    for vec in vectors:
        u = vec[:]
        for q in basis:
            u = [a-dot(u, q)*b for a, b in zip(u, q)]
        size = sqrt(dot(u, u))
        if size > 1e-8:
            basis.append([a/size for a in u])
    return basis


def projection(n, rng, stats):
    ids = list(range(n))
    coarse = [j//3 for j in ids]
    pi = normalize([rng.randint(1, 10) for j in ids])

    def ball(k):
        v = [rng.uniform(-1, 1) for _ in range(k)]
        return [a / max(1, sqrt(dot(v, v))) for a in v]

    Y = [ball(5) for j in ids]
    Z = [ball(4) for j in ids]
    U = [ball(4) for j in ids]
    sigma = mul(tr(Y), mul(diag(pi), Y))
    lam = sorted_eig(sigma)[0][0]
    for c in sorted(set(coarse)):
        group = [i for i in ids if coarse[i] == c]
        basis = orthonormal([Y[i] for i in group])
        proj2 = [sum(dot(v, y)**2 for v in basis) for y in Y]
        weights = [p*t*t for p, t in zip(pi, proj2)]
        wc = mul(tr(Z), mul(diag(weights), Z))
        eig = sorted_eig(wc)
        trace = sum(a for a, q in eig)
        assert trace <= dot(pi, proj2)+1e-8 <= lam*len(basis)+2e-8
        stats['coarse projection traces'] += 1
        for ell in (1, 2, 3):
            for i in group:
                r = U[i][:]
                for val, v in eig[:ell]:
                    r = [a-dot(r, v)*b for a, b in zip(r, v)]
                t = [dot(r, Z[j])*dot(Y[i], Y[j])**2 for j in ids]
                lhs = sum(p*v**2 for p, v in zip(pi, t))
                rhs = dot(r, mv(wc, r))
                assert lhs <= rhs + 1e-8
                assert rhs <= trace/ell+1e-8
                stats['coarse projection costs'] += 1


def check(n, edges, rng, stats):
    V = range(n)
    xy = {(x, b): u for x, b, u in edges}
    xz = {(x, u): b for x, b, u in edges}
    yz = {(b, u): x for x, b, u in edges}

    def g(x, c):
        return 2*((x, c) in xz)-1

    def w(p, a, b):
        return g(a, xy[p, b])

    lists = defaultdict(list)
    W = Counter()
    for a, s, u in edges:
        for b in V:
            if (a, b) in xy or (b, u) not in yz:
                continue
            r = yz[b, u]
            if (r, s) not in xy:
                continue
            c = xy[r, s]
            if (a, c) in xz or (b, c) in yz:
                continue
            lists[s].append((a, b, c))
            for p in V:
                if (p, b) in xy:
                    W[p, s] += int(w(p, a, b) != g(p, c))
    L = [[rng.randrange(-5, 6) for x in V] for y in V]
    for k in (1, 2, 3):
        for trial in range(4):
            ts = rng.choices(list(V), k=k)
            X = [x for x in V if all((x, t) in xz for t in ts)]
            Y = [y for y in V if all((y, t) in yz for t in ts)]
            direct = expanded = 0
            seen_h = set()
            seen_c = set()
            for x in X:
                ss = [xz[x, t] for t in ts]
                for y in Y:
                    term = L[y][x]
                    for s, t in zip(ss, ts):
                        term *= W[yz[y, t], s]
                    direct += term
                for joint in product(*(lists[s] for s in ss)):
                    h_key = (x, tuple((a, b) for a, b, c in joint))
                    c_key = (x, tuple((b, c) for a, b, c in joint))
                    assert h_key not in seen_h and c_key not in seen_c
                    seen_h.add(h_key)
                    seen_c.add(c_key)
                    stats['joint records'] += 1
                    for y in Y:
                        ps = [yz[y, t] for t in ts]
                        if not all((p, b) in xy for p, (_, b, _) in zip(ps, joint)):
                            continue
                        gv = [g(p, c) for p, (a, b, c) in zip(ps, joint)]
                        wv = [w(p, a, b) for p, (a, b, c) in zip(ps, joint)]
                        # Both kinds of exceptional tests are kept in the finite count.
                        missed_flip = any(((p, s) in xy) == ((x, y) in xy)
                                          for p, s in zip(ps, ss))
                        missed_comparison = any((p, s) in xy and u != v
                                                for p, s, u, v in zip(ps, ss, gv, wv))
                        if (x, y) not in xy and not missed_flip and not missed_comparison:
                            assert gv == wv
                            stats['simultaneous comparisons'] += 1
                        if (x, y) not in xy and gv != wv:
                            assert missed_flip or missed_comparison
                            stats['charged exceptions'] += 1
                        terms = [1]
                        for u, v in zip(gv, wv):
                            terms += [-u*v*term for term in terms]
                        expanded += L[y][x]*sum(terms)
                        stats['expanded products'] += 1
            assert expanded == direct*(2**k)
            stats['frozen power tests'] += 1
            if direct:
                stats['nonzero power '+str(k)] += 1


if __name__ == '__main__':
    rng = Random(1157171)
    counts = Counter()
    for n in (4, 6, 9, 12):
        for _ in range(25):
            projection(n, rng, counts)
    for n in (5, 7, 9, 11):
        for _ in range(28):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            rho = rng.uniform(.37, .68)
            edges = [(p[i], q[j], r[(i+j) % n]) for i, j in product(range(n), repeat=2)
                     if rng.random() < rho]
            check(n, edges, rng, counts)
    print(dict(counts))

