"""Integer checks for six-at-density.md and two-end-bands.md."""
from collections import Counter
from itertools import product, permutations
from random import Random

rng = Random(1157365)
stats = Counter()


def basis(n):
    rows = rng.sample(range(n), n)
    result = []
    m = rng.choice([n, n//2, max(n//4, 1)])
    for start in range(0, n, m):
        for r in range(m):
            v = [0]*n
            for i in range(m):
                v[rows[start+i]] = 1-2*(bin(r & i).count("1") % 2)
            result.append(v)
    return rng.sample(result, n), m


def bands(n):
    u, a = basis(n)
    v, b = basis(n)
    weights = sorted((rng.randint(0, 9) for _ in range(n)), reverse=True)
    mats, ops, fourth = [], [], []
    for j in range(n):
        if not (j & (j+1)):
            mats.append([[0]*n for _ in range(n)])
            ops.append(a*b*weights[j]**2)
            fourth.append(0)
        fourth[-1] += (a*b*weights[j]**2)**2
        for i, t in product(range(n), repeat=2):
            mats[-1][i][t] += weights[j]*u[j][i]*v[j][t]
    totals = [sum(w*w for row in M for w in row) for M in mats]
    assert sum(totals) == a*b*sum(w*w for w in weights)
    assert sum((1 << i)*w for i, w in enumerate(ops)) <= 3*sum(totals)
    return list(zip(mats, ops, totals, fourth))


def latin(n):
    u, v, w = [rng.sample(range(n), n) for _ in range(3)]
    return [(u[i], v[j], w[(i+j) % n]) for i, j in product(range(n), repeat=2)
            if rng.randrange(3)]


def transpose(A):
    return [list(row) for row in zip(*A)]


def column(A):
    return [sum(x*x for x in t) for t in zip(*A)]


def rectangles(n, D, P):
    d = {(y, z): x for x, y, z in D}
    R = Counter()
    I = range(n)
    for y, z, p, q in product(I, repeat=4):
        keys = (y, z), (y, q), (p, z), (p, q)
        if all(k in d for k in keys):
            R[tuple(d[k] for k in keys)] += 1
    assert max(R.values(), default=0) <= n
    for i in range(4):
        load = Counter()
        for X, wt in R.items():
            load[X[:i]+X[i+1:]] += wt
        assert max(load.values(), default=0) <= n
    for A, op, energy, fourth in P:
        full = [sum(A[i][s]*A[i][t] for i in I) for s, t in product(I, repeat=2)]
        assert sum(v*v for v in full) == fourth
        assert fourth <= op*energy
        C = {q: sum(A[x][s]*A[y][s]*A[z][s]*A[w][s] for s in I)
             for q in R for x, y, z, w in [q]}
        mass = sum(R[q]*abs(C[q]) for q in R)
        assert mass*mass <= sum(v*v for v in R.values())*sum(v**4 for v in full)
        for t in (1, 2, n):
            light = sum(R[q]*abs(C[q]) for q in R if R[q] < t)
            assert light**2 <= t*n**4*sum(v**4 for v in full)
        for s in I:
            for i in range(4):
                moment = 0
                for X, wt in R.items():
                    x, y, z = X[:i]+X[i+1:]
                    moment += wt*(A[x][s]*A[y][s]*A[z][s])**2
                assert moment <= n*column(A)[s]**3
                stats['triple moments'] += 1
        for _ in range(2):
            U = {e: rng.choice([-1, 1]) for e in D}
            V, W = [[[rng.choice([-1, 1]) for _ in I] for _ in I] for __ in range(2)]
            score = sum(U[x, y, z]*A[x][s]*V[y][s]*W[z][s]
                        for x, y, z in D for s in I)
            assert score**4 <= n**7*mass
            stats['rectangle tests'] += 1


def pair(n, D, E, bands):
    I = range(n)
    l, r = [{e: rng.choice([-1, 1]) for e in cells} for cells in (D, E)]
    xv, yu, yv, zu, zs = [[[rng.choice([-1, 0, 1]) for _ in I] for _ in I]
                           for _ in range(5)]
    T = {(s, v): u for u, s, v in E}
    M = {(x, z): y for x, y, z in D}
    for A, op, total, fourth in bands:
        limit = rng.randrange(1+max(column(A)))
        S = [s for s in I if column(A)[s] > limit]
        H = [[A[x][s] if s in S else 0 for s in I] for x in I]
        rows = column(transpose(H))
        J = [x for x in I if rows[x] > limit]
        assert len(J)*limit <= total and len(S)*limit <= total
        B = [[H[x][s] if x in J else 0 for s in I] for x in I]
        for K in (A, H, B):
            score = sum(l[x, y, z]*r[u, s, v]*K[x][s]*xv[x][v]*yu[y][u]
                        *yv[y][v]*zu[z][u]*zs[z][s]
                        for x, y, z in D for u, s, v in E)
            left = sum((l[x, y, z]*xv[x][v])*K[x][s]
                       *(yu[y][u]*yv[y][v]*r[u, s, v])*(zu[z][u]*zs[z][s])
                       for v in I for x, y, z in D for s in I
                       if (s, v) in T for u in [T[s, v]])
            right = sum((r[u, s, v]*zu[z][u]*zs[z][s])*K[x][s]
                        *yu[y][u]*(xv[x][v]*yv[y][v]*l[x, y, z])
                        for z in I for u, s, v in E for x in I
                        if (x, z) in M for y in [M[x, z]])
            assert score == left == right
            if K is B:
                assert score**2 <= n**4*len(J)*len(S)*total
                stats['nonzero after both'] += score != 0
            stats['two orientations'] += 1


def tri_tests(n, D, P):
    I = range(n)
    for X, Y, Z in product(enumerate(P), enumerate(bands(n)), enumerate(bands(n))):
        (i, (A, a, _, _)), (j, (B, b, _, _)), (k, (C, c, _, _)) = X, Y, Z
        J = [s for s in I if rng.randrange(3)]
        S = [x for x in I if rng.randrange(3)]
        A = [[v if x in S and s in J else 0 for s, v in enumerate(row)]
             for x, row in enumerate(A)]
        U = {e: rng.choice([-1, 1]) for e in D}
        score = sum(U[x, y, z]*A[x][s]*B[y][s]*C[z][s]
                    for x, y, z in D for s in I)
        for K, L, N in permutations([(A, a, i), (B, b, j), (C, c, k)]):
            M, op, idx = K
            norm1, norm2 = column(M), column(N[0])
            rank = min(1 << idx, n+1-(1 << idx))
            assert score**2 <= n*rank*L[1]*sum(x*y for x, y in zip(norm1, norm2))
            stats['restricted rank checks'] += 1


for n in (4, 8):
    for _ in range(22):
        D, E = latin(n), latin(n)
        P = bands(n)
        pair(n, D, E, P)
        rectangles(n, D, P)
        tri_tests(n, D, P)
        stats['boards'] += 1
print(dict(sorted(stats.items())))

def monomials():
    # Coordinates on different sides 0,1,2. Check separations after freezing.
    slots = list(permutations(range(3), 2))
    case = Counter()
    for mask in range(1, 64):
        A = [q for i, q in enumerate(slots) if mask & (1 << i)]
        single = [q for q in A if q[::-1] not in A]
        if single:
            slot = single[0]
            z, = set(range(3))-set(slot)
            assert all(q == slot or z in q for q in A)
            case['singleton'] += 1
        else:
            assert len(A) in [2, 4, 6]
            case[str(len(A))+' slots'] += 1
    assert case == Counter({'singleton': 56, '2 slots': 3, '4 slots': 3, '6 slots': 1})
    return case


def orders():
    count = 0
    for target in product(*[[j for j in range(3) if j != i] for i in range(3)]):
        for ranks in product([1, 3, 10, 30, 100, 300], repeat=3):
            values = [max(ranks[j] for j in range(3) if i in (j, target[j]))
                      for i in range(3)]
            for a, b, c in permutations(values):
                assert a <= b*c
            count += 1
    return count


def clipping():
    count = 0
    n = 4
    I = range(n)
    for _ in range(24):
        E, E1 = latin(n), latin(n)
        matrices = [rng.choice(bands(n))[0] for _ in range(4)]
        norms = []
        for A in matrices:
            C = max(column(A)+column(transpose(A)))
            q = 1
            while q*q*n < C:
                q += 1
            norms.append(q)
        U = [(x, s, z, u, v) for x, y, z in E for u, s, v in E1]
        for j in range(4):
            q = 1
            for i, w in enumerate(norms):
                if i != j:
                    q *= w
            for threshold in (1, 3, 6, 12):
                loss = 0
                for x, s, z, u, v in U:
                    h = 1
                    for i, (a, b) in enumerate([(x, s), (s, z), (u, z), (x, v)]):
                        val = abs(matrices[i][a][b])
                        h *= max(0, val-threshold) if i == j else val
                    loss += h
                err = sum(max(0, abs(v)-threshold) for row in matrices[j] for v in row)
                assert loss <= err*q*n*n
                count += 1
    return count


print('Monomials, rank covers, clipping tests:', dict(monomials()), orders(), clipping())
