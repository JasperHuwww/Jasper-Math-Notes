"""Local finite checks for quadratic-refinement, exponential-stability and height-distance.

Exact integer/rational checks except the intermediate powers and spectral calculations.
No limit assertion is tested.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import atan2, cos, prod, sin, sqrt
from random import Random

rng = Random(461250)
counts = Counter()


def groups(xs, key):
    ans = defaultdict(list)
    for x in xs:
        ans[key(x)].append(x)
    return list(ans.values())


def table(n, greedy):
    a, b, c = [rng.randint(2, n) for _ in range(3)] if greedy else [n] * 3
    if not greedy:
        p = rng.random()
        return (a, b, c), {(x, y, (x + y) % n) for x in range(n)
                            for y in range(n) if rng.random() <= p}
    cells = list(product(range(a), range(b), range(c)))
    rng.shuffle(cells)
    e = set()
    for t in cells:
        if all(sum(u == v for u, v in zip(t, old)) < 2 for old in e):
            e.add(t)
    return (a, b, c), e


def pivot(sizes, e):
    a, b, c = sizes
    X, Y, Z = map(range, sizes)
    P = [{x: y for x, y, t in e if t == z} for z in Z]
    I = [{y: x for x, y in p.items()} for p in P]
    F = {(x, y) for x, y, z in e}
    f = {(x, y): 2 * int((x, y) in F) - 1 for x in X for y in Y}
    g = {(x, z): 2 * int(x in P[z]) - 1 for x in X for z in Z}
    h = {(y, z): 2 * int(y in I[z]) - 1 for y in Y for z in Z}
    B = Q = 0
    for p in P:
        for i, j in product(p, repeat=2):
            B += (i, p[j]) not in F and (j, p[i]) not in F
            Q += (i, p[j]) in F and (j, p[i]) in F
    terms = sum(f[x, y]*(1+g[x, z])*(1+h[y, z])
                for x, y, z in product(X, Y, Z))
    assert 4*(B-Q) == -terms
    counts["ordered expansions"] += 1
    row = [rng.randrange(2) for _ in X]
    col = [rng.randrange(3) for _ in Y]
    u = {}
    for R in groups(X, lambda i: row[i]):
        r = len(R)
        U = [sum(f[x, y] for x in R) for y in Y]
        for x in R:
            for y in Y:
                u[x, y] = Fr(U[y], r)
        L = max(r, c)
        if r > c:
            counts["alphabet enlargements"] += 1
        YZ = [{z for z in Z if y in I[z] and I[z][y] in R} for y in Y]
        pad = [zs | set(sorted(set(range(L))-zs)[:r-len(zs)]) for zs in YZ]
        assert all(len(s) == r for s in pad)
        total = charge = J = q = 0
        for z, p in enumerate(P):
            C = [p[x] for x in R if x in p]
            if not C:
                continue
            for y, t in product(C, repeat=2):
                w = max(0, U[y]+U[t])
                total += w*(U[y]-r*f[I[z][t], y])
                J += w*w
                q += (I[z][t], y) in F and (I[z][y], t) in F
            for power in (1.25, 1.5, 2):
                A = sum(max(0, U[y])**power for y in C)
                Bm = sum(max(0, -U[y])**power for y in C)
                S = sum(max(0, U[y]+U[t])**power for y, t in product(C, repeat=2))
                for alpha in (.10, .23):
                    assert A <= 4*S/alpha/len(C)+4*alpha/(1-alpha)*Bm+1.e-9
                counts["moment comparisons"] += 1
            charge += len(C)
        assert 2*total >= J-4*r*r*q
        assert 2*charge == sum(r+t for t in U)
        direct = coarse = 0
        for draws in product(range(L), repeat=2):
            def code(x):
                return tuple(U[P[z][x]]//2 if z < c and x in P[z] else None
                             for z in draws)
            classes = groups(R, code)
            for y in Y:
                z = next((t for t in draws if t in pad[y]), None)
                if z not in YZ[y]:
                    if z is not None:
                        counts["dummy hits"] += 1
                    continue
                for D in classes:
                    drift = U[y]*len(D)-r*sum(f[x, y] for x in D)
                    old = U[y]/r
                    new = sum(f[x, y] for x in D)/len(D)
                    if abs(old)+abs(new) > 0:
                        p = 1.5
                        rem = abs(new)**p-abs(old)**p-p*(1 if old > 0 else -1)*abs(old)**(p-1)*(new-old)
                        assert rem+1.e-12 >= p*(p-1)*(new-old)**2*(abs(new)+abs(old))**(p-2)/2
                        counts["Taylor bounds"] += 1
                    weights = set()
                    val = 0
                    for x in D:
                        w = U[P[z][x]] if x in P[z] else None
                        change = U[y]-r*f[x, y]
                        chosen = max(0, U[y]+2*(w//2)) if w is not None else 0
                        weights.add(chosen)
                        direct += change*(max(0, U[y]+w) if w is not None else 0)
                        val += chosen*change
                    assert len(weights) == 1 and val == drift*next(iter(weights))
                    coarse += val
                    counts["conditional replacements"] += 1
        assert direct*r == (L**2-(L-r)**2)*total
        assert abs(coarse-direct) <= L**2*r*b*2*r
        counts["two-draw identities"] += 1
    old = sum(max(0, -u[x, y])*f[x, y]*sum(x in P[z] and y in I[z] for z in Z)
              for x, y in product(X, Y))
    new = bad = 0
    for z, p in enumerate(P):
        for D in groups(Y, lambda y: (col[y], row[I[z][y]] if y in I[z] else -1)):
            for i in p:
                W = [max(0, -u[I[z][d], p[i]]) if d in I[z] else 0 for d in D]
                assert len(set(W)) == 1
                new += W[0]*sum(f[i, d] for d in D)
                bad += W[0]*sum((i, d) not in F and d in I[z]
                                and (I[z][d], p[i]) not in F for d in D)
                counts["reflected classes"] += 1
    assert old+new >= -2*bad and bad <= B

    # Sparse list comparison with the full cut error and the actual positive energy.
    if a <= 5:
        model = {}
        for R in groups(X, lambda x: row[x]):
            for T in groups(Y, lambda y: col[y]):
                C = list(product(R, T))
                model.update(dict.fromkeys(C, Fr(len(F.intersection(C)), len(C))))
        diff = {k: (k in F)-m for k, m in model.items()}
        cut = max(sum(max(0, s*sum(diff[x, y] for x in X if (mask >> x) & 1))
                      for y in Y) for mask, s in product(range(1 << a), (-1, 1)))
        pairs = [(x, v) for x, v in product(X, range(a+1)) if rng.randrange(4) == 0]
        w = {(v, y): rng.randrange(2) for v, y in product(range(a+1), Y)}
        assert abs(sum(diff[x, y]*w[v, y] for x, v in pairs for y in Y)) <= (a+1)*cut
        over = {k: max(0, m-Fr(1, 2)) for k, m in model.items()}
        deg = Counter(x for x, v in pairs)
        assert sum(over[x, y]*w[v, y] for x, v in pairs for y in Y)**2 <= (
            b*sum(t*t for t in deg.values())*sum(t*t for t in over.values()))
        counts["sparse lists"] += 1


def eigvals(A):
    # Jacobi rotations on a real symmetric matrix.
    n = len(A)
    for _ in range(1000):
        i, j = max(combinations(range(n), 2), key=lambda ij: abs(A[ij[0]][ij[1]]))
        a, b, c = A[i][i], A[i][j], A[j][j]
        if abs(b) < 1.e-14:
            return sorted((max(0., A[k][k]) for k in range(n)), reverse=True)
        t = atan2(2*b, a-c)/2
        u, v = cos(t), sin(t)
        A[i][i], A[j][j] = u*u*a + 2*u*v*b + v*v*c, v*v*a - 2*u*v*b + u*u*c
        A[i][j] = A[j][i] = 0.
        for k in set(range(n))-{i, j}:
            x, y = A[k][i], A[k][j]
            A[i][k] = A[k][i] = u*x+v*y
            A[j][k] = A[k][j] = u*y-v*x
    raise AssertionError("Jacobi iteration did not converge")


def score(n, E):
    I = range(n)
    G = {(x, z) for x, b, z in E}
    g = {(x, z): 2*int((x, z) in G)-1 for x, z in product(I, repeat=2)}
    P = [{x: z for x, b, z in E if b == s} for s in I]
    inv = [{z: x for x, z in p.items()} for p in P]
    m = Counter()
    for s, b in permutations(I, 2):
        for a, t in P[s].items():
            if t not in inv[b]:
                continue
            r = inv[b][t]
            if r in P[s]:
                m[a, b, P[s][r]] += Fr(rng.randrange(1, 4), 3)
    for i, b in product(I, repeat=2):
        assert max(sum(m[i, b, j] for j in I), sum(m[j, b, i] for j in I)) <= n
    M = sum(v*v for v in m.values())/n**3
    lhs = sum(v*abs(sum(g[a, z]*g[x, c] for x, z in P[b].items()))
              for (a, b, c), v in m.items())*2/n**4
    Gram = [[sum(g[x, z]*g[y, z] for z in I)/n**2 for x in I] for y in I]
    fourth = sum(v*v for row in Gram for v in row)
    lam = eigvals(Gram)
    assert abs(sum(lam)-1) < 1.e-10 and abs(sum(v*v for v in lam)-fourth) < 1.e-10
    for j in range(1, n+1):
        up = 2*sum(lam[:j])+2*sqrt(M*sum(v*v for v in lam[j:]))
        assert lhs <= up+1.e-10 and up <= 2*sum(lam[:j])+2*sqrt(M/(j+1))+1.e-10
        counts["spectral tests"] += 1
    counts["fractional tips"] += len(m)


def channel(n):
    w = [[rng.randrange(1, 6) for _ in range(3)] for x in range(n)]
    f = [rng.choice((-1, 1)) for _ in w]
    def phi(a):
        return sum(Fr(sum(f[x]*r[i] for x, r in enumerate(a))**2, sum(r[i] for r in a))
                   for i in (0, 1) if sum(r[i] for r in a))
    rhs = 0
    for u in product(range(3), repeat=n):
        mass = prod(Fr(r[i], sum(r)) for i, r in zip(u, w))
        rhs += mass*phi([[int(j == i) for j in range(3)] for i in u])
    assert phi([[Fr(t, sum(r)) for t in r] for r in w]) <= rhs
    counts["channel assignments"] += 3**n


def links(n):
    # Test the angle charge and local crossing optimality with the actual errors.
    edges, shadow = [], set()
    all3 = list(combinations(range(n), 3))
    rng.shuffle(all3)
    for e in all3:
        if not shadow.intersection(combinations(e, 2)):
            edges.append(e)
            shadow.update(combinations(e, 2))
    nx = Counter()
    for four in combinations(edges, 4):
        V = set().union(*four)
        if len(V) <= 7:
            nx.update(V)
    parts = [rng.randrange(3) for _ in range(n)]
    for x in range(n):
        link = [tuple(y for y in e if y != x) for e in edges if x in e]
        extra = 0
        for e, d in combinations(link, 2):
            s = sum(tuple(sorted((i, j))) in shadow for i, j in product(e, d))
            extra += max(s-1, 0)
        assert extra <= 12*nx[x]
        def type_size(i):
            return sum(len({i, parts[p], parts[q]}) == 3 for p, q in link)
        new = parts.copy()
        for y in range(n):
            if rng.randrange(6) == 0:
                new[y] = rng.randrange(3)
        new[x] = max(range(3), key=lambda i: sum(len({i, new[p], new[q]}) == 3 for p, q in link))
        diff = sum(a != b for a, b in zip(parts, new))
        assert type_size(new[x])+2*diff >= type_size(parts[x])
        counts["link tests"] += 1


if __name__ == "__main__":
    for n in range(2, 8):
        for run in range(18):
            sz, E = table(n, run % 2)
            for order in permutations(range(3)):
                pivot([sz[i] for i in order], {tuple(e[i] for i in order) for e in E})
            if len(set(sz)) == 1:
                score(sz[0], E)
            if n <= 4:
                channel(n)
            links(n+5)
    print(dict(counts))
