"""Finite accounting checks for local-completion. No asymptotic tests."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(1157303)
stats = Counter()


def boards():
    for n in (3, 4, 5, 6, 8, 10, 12, 16):
        for trial in range(24):
            p, q, r = (rng.sample(range(n), n) for _ in range(3))
            use_xor = (n & (n-1)) == 0 and trial % 2 == 0
            den = rng.choice((.38, .52, .66, .8))
            E = {(x, b): r[(p[x] ^ q[b]) if use_xor else (p[x]+q[b]) % n]
                 for x, b in product(range(n), repeat=2) if rng.random() < den}
            D = {(b, s) for b in range(n) for s in range(b)
                 if rng.randrange(3)}
            D |= {(s, b) for b, s in D}
            yield n, E, D


def check(n, P, D):
    R = range(n)
    pairs = list(product(R, repeat=2))
    T = {(b, t): x for (x, b), t in P.items()}
    M = {(x, t): b for (x, b), t in P.items()}
    assert len(M) == len(T) == len(P)
    f = {(x, b): 2*((x, b) in P)-1 for x, b in pairs}
    g = {(x, t): 2*((x, t) in M)-1 for x, t in pairs}
    h = {(b, t): 2*((b, t) in T)-1 for b, t in pairs}
    L, U, keys = defaultdict(dict), defaultdict(dict), set()
    for b, s in D:
        for a in R:
            if (a, b) in P or (a, s) not in P:
                continue
            t = P[a, s]
            if (b, t) not in T:
                continue
            i = T[b, t]
            if (i, s) not in P:
                assert f[a, b] == f[i, s]
                continue
            c = P[i, s]
            if h[b, c] == 1 or g[a, c] == 1:
                assert h[b, c] == h[s, t] or g[a, c] == g[i, t]
                continue
            assert (b, c, s) not in keys
            keys.add((b, c, s))
            L[a, b][s] = c
            U[b, c][s] = a
            assert T[s, c] == i and T[s, P[i, b]] == a
    stats["triangles"] += len(keys)

    def choose(actual, holes):
        Q = actual.copy()
        for ij, counts in holes.items():
            Q[ij] = Counter(counts.values()).most_common(1)[0][0]
        return Q

    phi, psi = choose(P, L), choose(T, U)
    for b in R:
        s0 = next((t for t in R if (b, t) not in T), 0)
        x0 = next((x for x in R if (x, b) not in P), 0)
        for x in R:
            phi.setdefault((x, b), s0)
            psi.setdefault((b, x), x0)
            assert f[x, b] == h[b, phi[x, b]]
            assert h[b, x] == f[psi[b, x], b]

    # Every error at two holes is paid by a flip or a changed test column.
    for (a, b), lookup in L.items():
        for p in R:
            for s in lookup.keys() & L.get((p, b), {}).keys():
                t, u = P[a, s], P[p, s]
                i, j = T[b, t], T[b, u]
                c, d = P[i, s], P[j, s]
                assert c == lookup[s] and d == L[p, b][s]
                assert T[s, P[j, b]] == p and T[s, P[i, b]] == a
                defects = [g[a, d] == g[j, t], g[p, c] == g[i, u],
                           g[j, t] == g[i, u], g[a, d] != g[a, phi[p, b]],
                           g[p, c] != g[p, phi[a, b]]]
                assert (g[a, phi[p, b]] == g[p, phi[a, b]]) == (sum(defects) % 2 == 1)
                stats["two holes"] += 1
                stats["clean distinct"] += int(a != p and not any(defects))
    # Verify both scalar expansions and both signs in the active branch.
    for b, d in D:
        for z in R:
            y, r = psi[b, z], psi[d, z]
            c1, c2 = phi[y, d], phi[r, b]
            s1, s2 = h[b, z]*f[y, d], h[d, z]*f[r, b]
            for x in R:
                left, right = s1*g[x, c1], s2*g[x, c2]
                assert (left == right) == (g[x, c1]*g[x, c2] == s1*s2)
                stats["signed comparisons"] += 1
                if f[x, b] < 0 or f[x, d] < 0:
                    continue
                t, u = P[x, d], P[x, b]
                if h[b, t] > 0 or h[d, u] < 0:
                    continue
                a = T[d, u]
                if L.get((a, b), {}).get(d) != t:
                    continue
                failures = [g[x, c1]*f[y, d] != -g[y, t],
                            g[x, c2]*f[r, b] != -g[r, u],
                            -h[b, z]*g[y, t] != -g[psi[b, t], z],
                            -h[d, z]*g[r, u] != g[a, z],
                            g[psi[b, t], z] != g[a, z]]
                assert (left == right) == (sum(failures) % 2 == 1)
                stats["active branch"] += 1

    for (a, i), t in P.items():
        for k in R:
            if (i, k) not in D or (k, t) not in T:
                continue
            x = T[k, t]
            for p in R:
                if (p, i) not in P:
                    continue
                w = P[p, i]
                flip = f[a, k]*g[p, phi[a, k]] == f[x, i]*g[p, phi[x, i]]
                skew = f[x, i]*g[p, phi[x, i]] == g[x, w]
                assert (g[x, w] != f[a, k]*g[p, phi[a, k]]) == (flip ^ skew)
                stats["diagonal leg"] += 1
    stats["boards"] += 1


if __name__ == "__main__":
    for data in boards():
        check(*data)
    assert stats["clean distinct"] > 0
    print(dict(stats))

