"""Exact integer checks for page-blocks §§3–7. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import product

from check_shared_pin import raw, tables

stats = Counter()


def square(n, A):
    return {(i, j): sum(A[i, h]*A[h, j] for h in range(n))
            for i, j in product(range(n), repeat=2)}


def test(n, table, A, B, D):
    # A and B here have common denominator D.
    R = range(n)
    pairs = list(product(R, repeat=2))
    F = {(x, y): z for x, y, z in table}
    G = {(x, z): y for x, y, z in table}
    H = {(y, z): x for x, y, z in table}
    assert len(table) == len(F) == len(G) == len(H)
    for a in (A, B):
        assert all(a[i, j] == a[j, i] >= 0 for i, j in pairs)
        assert all(sum(a[i, j] for j in R) <= D for i in R)
    P, Q = square(n, A), square(n, B)
    rx, ry = sum(P[x, x] for x in R), sum(Q[y, y] for y in R)
    fk = {(x, y): int((x, y) in F) for x, y in pairs}
    neg = [(x, s, y, t) for x, s, y, t in product(R, repeat=4)
           if fk[x, y] ^ fk[s, y] ^ fk[x, t] ^ fk[s, t]]

    def error(a, b):
        return sum(a[x, s]*b[y, t] for x, s, y, t in neg)

    e = error(A, B)
    ex, ey = error(P, B), error(A, Q)
    assert max(ex, ey) <= 2*D*e
    assert error(P, Q) <= 4*D*D*e
    zz = [(x, y, a, b) for x, y, z in table for a, b, c in table if z == c]
    all_hits = sum(fk[x, b]*fk[a, y] for x, y, a, b in zz)
    traces = sum(P[x, a]*Q[y, b] for x, y, a, b in zz)
    actual = sum(A[x, a]*B[y, b] for x, y, a, b in zz)
    plain, occupied = Counter(), 0
    for x, y, z in table:
        for s, t in pairs:
            w = A[x, s]*B[y, t]
            plain[s, t, z] += w
            if F.get((s, t)) == z:
                occupied += w
    assert sum(v*v for v in plain.values()) == traces <= n*D*D*min(rx, ry)
    assert occupied == actual and actual**2 <= n*n*rx*ry
    for ij in ((0, 1), (0, 2), (1, 2)):
        proj = Counter()
        for v, w in plain.items():
            proj[v[ij[0]], v[ij[1]]] += w
        assert max(proj.values(), default=0) <= D*D
    for L in (2, 32, 2**24):
        cx, cy = L*rx//(n*D), L*ry//(n*D)
        a = {ij: A[ij] if A[ij] <= cx else 0 for ij in pairs}
        b = {ij: B[ij] if B[ij] <= cy else 0 for ij in pairs}
        assert L*sum(A[ij]-a[ij] for ij in pairs) <= n*D
        assert L*sum(B[ij]-b[ij] for ij in pairs) <= n*D
        if sum(a.values()) < sum(A.values()) or sum(b.values()) < sum(B.values()):
            stats["trims"] += 1
        rows = defaultdict(list)
        for x, y, z in table:
            for s, t in pairs:
                if fk[s, y] or fk[x, t]:
                    continue
                w = a[x, s]*b[y, t]
                if w:
                    rows[s, t, z].append((x, y, w))
        cols = Counter()
        for (s, t, z), bases in rows.items():
            mass = sum(w for x, y, w in bases)
            cols["all"] += mass*mass
            if fk[s, t] and F[s, t] != z and (s, z) in G and (t, z) in H:
                stats["owner targets"] += 1
                assert H[t, z] != s and G[s, z] != t
                for x, y, w in bases:
                    assert H[t, z] != x and G[s, z] != y
            for (x, y, w), (u, v, h) in product(bases, repeat=2):
                if not fk[u, y]:
                    assert fk[x, y] ^ fk[u, y] ^ fk[x, t] ^ fk[u, t]
                    assert fk[u, v] ^ fk[u, y] ^ fk[s, v] ^ fk[s, y]
                    cols["error"] += w*h
                if fk[u, y] and fk[x, v]:
                    cols["hits"] += w*h
                    stats["distinct hits"] += int(x != u)
        assert cols["error"] <= min(cy*ex, cx*ey)
        assert cols["hits"] <= all_hits*cx*cy*D*D
        assert cols["all"] <= 2*cols["error"] + cols["hits"]
        stats["nonzero error"] += int(cols["error"] > 0)
        stats["cap checks"] += 1
    stats["matrix pairs"] += 1


if __name__ == "__main__":
    for n, T in tables():
        for i in range(3):
            U = [e[i:]+e[:i] for e in T]
            _, X = raw([(y, z, x) for x, y, z in U])
            _, Y = raw([(x, z, y) for x, y, z in U])
            test(n, U, X, Y, n**4)
            # Independent uniform transitions exercise collisions even on tiny tables.
            J = Counter({ij: 1 for ij in product(range(n), repeat=2)})
            test(n, U, J, J, n)
        stats["tables"] += 1
    assert min(stats.values()) > 0
    print(sorted(stats.items()))
