"""Exact finite tests for the relative matched-square argument."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random

rnd = Random(1157524)
counts = Counter()


def check(elements, mult, generator, order, identity):
    # The kernel here is cyclic. The ambient group may be nonsplit.
    n = len(elements)
    G = range(n)
    t = [[elements.index(mult(a, b)) for b in elements] for a in elements]
    e, j = elements.index(identity), elements.index(generator)
    inv = [row.index(e) for row in t]
    K = [e]
    for _ in range(order-1):
        K.append(t[K[-1]][j])
    assert len(set(K)) == order and t[K[-1]][j] == e
    cosets = sorted(set(tuple(sorted(t[a][x] for x in K)) for a in G))
    Q = range(len(cosets))
    lab = [next(a for a in Q if x in cosets[a]) for x in G]
    mul = [[lab[t[U[0]][V[0]]] for V in cosets] for U in cosets]
    b = [[row.index(c) for c in Q] for row in mul]
    for x, y in product(G, repeat=2):
        assert mul[lab[x]][lab[y]] == lab[t[x][y]]
    for trial in range(6):
        g, h, z = ([rnd.choice(U) for U in cosets] for _ in range(3))
        for c in Q:
            images = []
            for a in Q:
                B = b[a][c]
                r = t[inv[z[c]]][g[a]]
                power = K.index(t[t[r][j]][inv[r]])
                images.append(power)
                shift = K.index(t[r][h[B]])
                for i, l in product(range(order), repeat=2):
                    s = t[t[g[a]][K[i]]][t[K[l]][h[B]]]
                    index = K.index(t[inv[z[c]]][s])
                    assert index == (power*(i+l)+shift) % order
                    # A w-character occurring against conjugated u and v
                    # needs the inverse transport on its frequency.
                    for freq in range(order):
                        transported = (pow(power, -1, order)*freq) % order
                        assert (transported*(index-shift)-freq*(i+l)) % order == 0
                        counts["character transports"] += 1
            for freq in range(order):
                orbit = Counter((pow(p, -1, order)*freq) % order for p in images)
                assert len(set(orbit.values())) == 1
                counts["uniform orbits"] += 1
        col = [rnd.randrange(2) for _ in G]
        row = [rnd.randrange(2) for _ in G]
        p = Counter((lab[x], row[x]) for x in G)
        q = Counter((lab[y], col[y]) for y in G)
        F = [[int(rnd.randrange(5) <= trial % 4) for _ in G] for _ in G]
        sums = Counter()
        for x, y in product(G, repeat=2):
            sums[lab[x], lab[y], row[x], col[y]] += F[x][y]
        A, D = {}, {}
        pairs = list(product(range(2), repeat=2))
        density = R(sum(map(sum, F)), n*n)
        for a, d in product(Q, repeat=2):
            for i, j0 in pairs:
                key = a, d, i, j0
                total = p[a, i]*q[d, j0]
                A[key] = R(sums[key], total or 1)
                D[key] = int(total > 0 and A[key] >= density/4)
        P = [[A[lab[x], lab[y], row[x], col[y]] for y in G] for x in G]
        B = [[F[x][y]*D[lab[x], lab[y], row[x], col[y]] for y in G] for x in G]
        assert sum(map(sum, B)) >= R(3, 4)*n*n*density
        sub = Counter()
        for x, y in product(G, repeat=2):
            sub[lab[x], t[x][y], row[x], col[y]] += B[x][y]
        # g and its clipped version have denominator |K|^2.
        u, v = {}, {}
        for a, s in product(Q, G):
            d = b[a][lab[s]]
            for i, j0 in pairs:
                key = a, s, i, j0
                u[key] = sub[key]*order
                cap = p[a, i]*q[d, j0]*D[a, d, i, j0]
                v[key] = min(u[key], cap)
                counts["clipped positive excess"] += int(v[key] < u[key])
        s0 = s1 = s2 = s3 = T = 0
        for x, X, s in product(G, repeat=3):
            y, Y = t[inv[x]][s], t[inv[X]][s]
            arms = B[x][y]*B[X][Y]
            s0 += F[x][y]*F[X][Y]*F[x][Y]*F[X][y]
            s1 += arms*F[x][Y]*F[X][y]
            s2 += arms*P[x][Y]*F[X][y]
            s3 += arms*P[x][Y]*P[X][y]
            T += arms*D[lab[x], lab[Y], row[x], col[Y]]*D[lab[X], lab[y], row[X], col[y]]
            counts["mixed records"] += 1
        assert s0 >= s1 and s3 >= (density/4)**2*T
        assert s0 >= (density/4)**2*T-abs(s1-s2)-abs(s2-s3)
        original = model = 0
        for a, aa, s in product(Q, Q, G):
            c = lab[s]
            d, dd = b[a][c], b[aa][c]
            for (i, j0), (ii, jj) in product(pairs, repeat=2):
                k, kk = (a, s, i, j0), (aa, s, ii, jj)
                crosses = D[a, dd, i, jj]*D[aa, d, ii, j0]
                original += u[k]*u[kk]*crosses
                if a == aa:
                    continue
                assert d != dd
                mass = v[k]*v[kk]*crosses
                model += mass
                w = p[a, i]*q[d, j0]*p[aa, ii]*q[dd, jj]
                if w:
                    weight = R(v[k], p[a, i]*q[d, j0])*R(v[kk], p[aa, ii]*q[dd, jj])
                    assert weight*w*crosses == mass
                    # Cross weights. Average one representative per label.
                    r, rr = mul[a][dd], mul[aa][d]
                    assert c not in (r, rr)
                    labels = [(l, l) for l in cosets[r]] if r == rr else list(product(cosets[r], cosets[rr]))
                    zprod = sum(v[a, l, i, jj]*v[aa, ll, ii, j0] for l, ll in labels)
                    assert weight*zprod <= mass*len(labels)
                    counts["shared cross label" if r == rr else "distinct cross labels"] += 1
        assert original == T*order**2 and model <= original
        counts["tables"] += 1


for m, d, multiplier in ((3, 2, 2), (4, 2, 3), (5, 4, 2)):
    check(list(product(range(m), range(d))),
          lambda x, y: ((x[0]+multiplier**x[1]*y[0]) % m, (x[1]+y[1]) % d),
          (1, 0), m, (0, 0))
check(list(range(4)), lambda a, b: (a+b) % 4, 2, 2, 0)
# Quaternion group above the Klein four group, central kernel of size two.
check(list(product(range(2), repeat=3)),
      lambda x, y: (x[0]^y[0], x[1]^y[1], x[2]^y[2]^(x[0]&y[0])^(x[1]&y[1])^(x[1]&y[0])),
      (0, 0, 1), 2, (0, 0, 0))
print(dict(counts))
