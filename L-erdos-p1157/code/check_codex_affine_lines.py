"""Exact finite accounting for affine-lines.md. No asymptotic inference."""

from collections import Counter, defaultdict
from itertools import product
from random import Random


class Field:
    """Small prime fields and polynomial quotients by the given monic polynomial."""

    def __init__(self, p, poly):
        d = len(poly)
        q = p**d
        self.p, self.q = p, q
        self.F, self.U = range(q), range(1, q)
        digits = [[x//p**i % p for i in range(d)] for x in range(q)]

        def pack(v):
            return sum((x % p) * p**i for i, x in enumerate(v))

        def mul(x, y):
            a = [0] * (2*d-1)
            for i, b in enumerate(digits[x]):
                for j, c in enumerate(digits[y]):
                    a[i+j] += b*c
            for i in range(2*d-2, d-1, -1):
                for j in range(d):
                    a[i-d+j] -= a[i]*poly[j]
            return pack(a[:d])

        self.add = [[pack([i+j for i, j in zip(a, b)]) for b in digits] for a in digits]
        self.sub = [[pack([i-j for i, j in zip(a, b)]) for b in digits] for a in digits]
        self.mul = [[mul(x, y) for y in range(q)] for x in range(q)]
        self.inv = [None] + [self.mul[x].index(1) for x in self.U]
        assert all(sorted(self.mul[x]) == list(self.F) for x in self.U)


def verify(field, counts):
    q, p, F, U = field.q, field.p, field.F, field.U
    a, d, m, inv = field.add, field.sub, field.mul, field.inv
    rng = Random(50112+q)

    def div(x, y):
        return m[x][inv[y]]

    def image(line, x):
        return a[m[line[0]][x]][line[1]]

    def ratio(l, r):
        return div(r[0], l[0]), div(d[r[1]][l[1]], l[0])

    # The character tests the constant coefficient. All finite character
    # identities below are checked over integers before evaluating a root.
    def zero_mass(hist):
        # Represent a sum in Z[z]/(1+z+...+z^(p-1)) when constant.
        assert len(set(hist[1:])) == 1
        return hist[0]-hist[1]

    hyper = Counter((a[x][y], a[inv[x]][inv[y]]) for x, y in product(U, repeat=2))
    energy = sum(v*v for v in hyper.values())
    assert energy <= 3*q*q
    kl = {}
    for u, v in product(F, repeat=2):
        hist = [0]*p
        for x in U:
            hist[a[m[u][x]][div(v, x)] % p] += 1
        kl[u, v] = hist
        if u == 0 and v:
            assert zero_mass(hist) == -1
    full = [0]*p
    for (u, v), hist in kl.items():
        for l in U:
            assert kl[m[u][l], div(v, l)] == hist
        diffs = [sum(hist[i]*hist[(i-j) % p] for i in range(p)) for j in range(p)]
        for i, j in product(range(p), repeat=2):
            full[(i+j) % p] += diffs[i]*diffs[j]
    assert zero_mass(full) == q*q*energy
    counts["Kloosterman orbits"] += len(kl)-1

    # For every input frequency and direction check both the phase and the
    # permutation of the normalized auxiliary variables.
    for l in U:
        for r, t in product(F, repeat=2):
            if r == t == 0:
                continue
            R, T = m[l][t], div(r, l)
            k = m[r][t]
            assert m[R][T] == k
            for i, j in product(F, repeat=2):
                di, dj = div(j, l), m[l][i]
                if k:
                    assert (m[r][di], m[t][dj]) == (m[T][j], m[R][i])
                elif t:
                    assert (m[t][dj], div(di, t)) == (m[R][i], div(j, R))
                else:
                    assert (m[r][di], div(dj, r)) == (m[T][j], div(i, T))
                b = rng.randrange(q)
                left = a[m[r][div(d[j][b], l)]][m[t][a[m[l][i]][b]]]
                right = a[a[m[R][i]][m[T][j]]][m[d[t][T]][b]]
                assert left == right
                counts["Fourier moves"] += 1

    # Main, pencil and repeated-slope inputs. Preserve all repetitions.
    parabola = [(x, m[x][x]) for x in U]
    systems = [parabola, [(x, d[1][x]) for x in U], [(1, x) for x in F]]
    systems += [rng.sample(list(product(U, F)), q) for _ in range(2)]
    for lines in systems:
        by_slope = defaultdict(list)
        for slope, b in lines:
            by_slope[slope].append(b)
        quot = Counter(ratio(i, j) for i, j in product(lines, repeat=2))
        slopes = Counter(div(j[0], i[0]) for i, j in product(lines, repeat=2))
        E, M = (sum(x*x for x in c.values()) for c in (quot, slopes))
        terms = []
        for l, h, w in product(U, repeat=3):
            ls = (l, m[l][h], m[l][w], m[m[l][h]][w])
            for bs in product(*(by_slope[j] for j in ls)):
                b, c, e, f = bs
                D1 = d[d[b][c]][div(d[e][f], w)]
                D2 = d[d[b][e]][div(d[c][f], h)]
                four = list(zip(ls, bs))
                assert (D1 == 0) == (ratio(*four[:2]) == ratio(*four[2:]))
                terms.append((l, D1, D2))
        assert len(terms) == M and sum(t[1] == 0 for t in terms) == E
        for k in F:
            entries = {}
            for R, r in product(U, repeat=2):
                slope = div(m[R][r], k) if k else div(R, r)
                z = d[div(k, r)][div(k, R)] if k else r
                entries[R, r] = [m[z][b] for b in by_slope[slope]]
            # Independent trace calculation via the row Gram matrix.
            trace = [0]*p
            for R, S in product(U, repeat=2):
                gram = Counter(d[v][w] % p for r in U
                               for v in entries[R, r] for w in entries[S, r])
                for i, x in gram.items():
                    for j, y in gram.items():
                        trace[(i-j) % p] += x*y
            calc = [0]*p
            for l, D1, D2 in terms:
                u, v = (d[0][div(D2, l)], m[k][D1]) if k else (D1, 0)
                for i, x in enumerate(kl[u, v]):
                    calc[i] += x
            assert calc == trace and sum(trace) == M*(q-1)
            counts["fourth traces"] += 1
            counts["trace monomials"] += sum(trace)

        # Only actual retained cells are used for matching counts.
        cells = {}
        for letter, line in enumerate(lines):
            for x in F:
                cells.setdefault((x, image(line, x)), letter)
        if lines == parabola:
            assert 2*len(cells) >= q*(q-1)
        inter = 0
        for (x, Y), (X, y) in product(cells, repeat=2):
            s = cells[x, Y]
            if cells[X, y] != s:
                continue
            assert d[m[x][y]][m[X][Y]] == m[lines[s][1]][d[x][X]]
            counts["tagged pairs"] += 1
            if x == X or (x, y) not in cells or (X, Y) not in cells:
                continue
            if cells[x, y] == cells[X, Y]:
                assert lines[cells[x, y]][0] == d[0][lines[s][0]]
                inter += 1
            else:
                counts["exact seven-vertex boxes"] += 1
        assert inter <= q*sum(v*v for v in Counter(x for x, _ in lines).values())

    def kernels(f):
        K, c = {}, {}
        for u, v in product(F, repeat=2):
            K[u, v] = sum(f[x, y]*f[a[x][u], y]*f[x, a[y][v]]*f[a[x][u], a[y][v]]
                          for x, y in product(F, repeat=2))
        for u, l in product(F, repeat=2):
            hist = [0]*p
            for v in F:
                hist[m[l][v] % p] += K[u, v]
            c[u, l] = hist
        return K, c

    for _ in range(3):
        f, g = ({(x, y): rng.choice((-1, 0, 1)) for x, y in product(F, repeat=2)}
                for __ in range(2))
        kf, cf = kernels(f)
        kg, cg = kernels(g)
        # Equality after adding a=0, including the two exceptional axes.
        lhs = sum(kf[u, m[l][z]]*kg[z, m[l][u]] for l, u, z in product(F, repeat=3))
        rhs = [0]*p
        for u, z, i, j in product(F, repeat=4):
            if a[m[i][z]][m[j][u]]:
                continue
            for l, r in product(range(p), repeat=2):
                rhs[(l+r) % p] += cf[u, i][l]*cg[z, j][r]
        assert zero_mass(rhs) == q*lhs
        for l in U:
            ia = sum(kf[u, v]*kg[div(v, l), m[l][u]] for u, v in product(F, repeat=2))
            assert ia >= 0
            if q <= 5:
                check = 0
                for B, C in product(F, repeat=2):
                    tab = {(x, y): f[x, y]*g[a[div(y, l)][B], a[m[l][x]][C]]
                           for x, y in product(F, repeat=2)}
                    check += sum(kernels(tab)[0].values())
                assert check == ia
                counts["translated boxes"] += 1
        counts["uniform slope identities"] += 1


if __name__ == "__main__":
    summary = Counter()
    for params in [(2, [0]), (3, [0]), (2, [1, 1]), (5, [0]), (7, [0]),
                   (2, [1, 1, 0]), (3, [1, 0]), (11, [0])]:
        verify(Field(*params), summary)
    for name, count in sorted(summary.items()):
        print(f"{name}: {count}")
