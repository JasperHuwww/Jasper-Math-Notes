"""Integer checks for half-records and class-records. No asymptotic inference."""
from itertools import combinations, permutations, product
from random import Random
from collections import Counter, defaultdict
from math import comb

rng = Random(765403)
counts = Counter()


def pm(a):
    return 2 * a - 1


def views(E):
    for k in range(3):
        yield {(e[k], e[(k+1)%3], e[(k+2)%3]) for e in E}


def degree(E):
    return sum(len({e[i] for e in E}) for i in range(3))


def checks(n, E):
    # The crossing identity with bounded and unbounded neighbourhoods.
    N = P = 0
    for A in combinations(E, 4):
        v = degree(A)
        N += v <= 7
        P += v <= 6
        counts["four_sets"] += 1
    total = 0
    for T in views(E):
        U = set(range(n))
        M = [{x: y for x, y, a in T if a == z} for z in range(n)]
        C = [set(m) for m in M]
        B = [set(m.values()) for m in M]
        F = {(x, y) for x, y, a in T}
        assert len(F) == len(T) == sum(map(len, C)) == sum(map(len, B))
        # Unnormalized trace and quadratic form of (1).
        matrix = Counter()
        diagonal = flipped = energy = 0
        for z, m in enumerate(M):
            for i, x in product(C[z], repeat=2):
                p, q = (i, m[x]), (x, m[i])
                matrix[p, q] += 1
                diagonal += 1
                flipped += (p in F) == (q in F)
                energy += pm(p in F) * pm(q in F)
        assert all(v == 1 and matrix[q, p] == 1 for (p, q), v in matrix.items())
        assert sum(v*v for v in matrix.values()) <= n**3
        assert diagonal + energy == 2*flipped
        counts["operators"] += 1
        e = {}
        for a, b in permutations(U, 2):
            R, S = C[a] & C[b], B[a] & B[b]
            ex = sum(M[a][i] in S and M[b][i] in S for i in R)
            ey = sum(j in S and i in R and next(l for l in C[b] if M[b][l] == j) in R
                     for i, j in M[a].items())
            total += ex + ey
            e[a, b] = ex
            d = h = 0
            for z, w in [(a, b), (b, a)]:
                d += sum(pm(i in C[w])*pm(j in B[w]) for i, j in M[z].items())
                h += sum(pm(j in B[w]) for j in B[z])
            neither = sum(M[a][i] not in S and M[b][i] not in S for i in R)
            assert d + h == 4*(ex-neither)
            counts["skew_pairs"] += 1
            if a > b:
                continue
            for x, y in (product(U, repeat=2) if n < 4 else
                         [(rng.randrange(n), rng.randrange(n)) for _ in range(6)]):
                I = {i for i in U if (i,y) in F}
                J = {j for j in U if (x,j) in F}
                c = len((C[a]^C[b]) & I)
                t = len((B[a]^B[b]) & J)
                l = sum((i in I) == (j in J) for z in (a,b) for i,j in M[z].items())
                assert len(R-I) <= ex+l+2*t
                assert len(S-J) <= ey+l+2*c
                for D, A, r, s, p in ((C, I, c, t, ex), (B, J, t, c, ey)):
                    mismatch = sum(pm(i in D[a])*pm(i in D[b]) != pm(i in A) for i in U)
                    assert mismatch <= r+len(U-A)-len(D[a]-A)-len(D[b]-A)+2*(p+l+2*s)
                counts["strip_comparisons"] += 1
        for trial in range(20):
            J = {v for v in U if rng.randrange(2)}
            labels = {v for v in U if rng.randrange(2)}
            m = len(labels)
            h = max((len(J-B[z]) for z in labels), default=0)
            assert m*m*((len(J)-h)**2-2*h*n) <= m*n*n+n*sum(e[z,w] for z,w in permutations(labels,2))
            counts["packing"] += 1
    assert total == 4*(N+5*P)
    counts["tables"] += 1


def ambiguity(n):
    # Every partial Latin table with n labels, grouped by the three shadows.
    def tables(k, T, A, B):
        if k == n*n:
            yield frozenset(T)
            return
        i,j = divmod(k, n)
        yield from tables(k+1, T, A, B)
        for z in range(n):
            if (i,z) not in A and (j,z) not in B:
                yield from tables(k+1, T+[(i,j,z)], A|{(i,z)}, B|{(j,z)})
    groups = defaultdict(list)
    for E in tables(0, [], set(), set()):
        key = tuple(frozenset((i,j) for i,j,z in U) for U in views(E))
        groups[key].append(E)
    for (F,H,G), L in groups.items():
        alt = sum((y,z) in H and (z,x) in G for x,y in F for z in range(n))-len(F)
        assert len(L)**4 <= 1 << alt
        counts["projection_classes"] += 1
        if len(L) == 1:
            continue
        counts["ambiguous_classes"] += 1
        for E in L:
            available = 0
            for I in permutations(range(n)):
                for J in permutations(range(n)):
                    known = set()
                    for x,y in product(I,J):
                        if (x,y) not in F:
                            continue
                        curr = {z for z in range(n) if (y,z) in H and (z,x) in G}
                        curr -= {z for i,j,z in known if i == x or j == y}
                        t, = (z for i,j,z in E if i == x and j == y)
                        assert t in curr
                        available += len(curr)-1
                        known.add((x,y,t))
            lengths = [1,1,2,6]
            assert 4*available == alt*lengths[n]**2
            counts["order_averages"] += 1


for n in (2,3,4,5,6):
    for trial in range(25):
        E = set()
        pairs = set()
        pool = list(product(range(n),repeat=3))
        rng.shuffle(pool)
        for i,j,z in pool:
            if trial % 2:
                if (i+j)%n == z and rng.randrange(10) <= trial%10:
                    E.add((i,j,z))
                continue
            S = {(0,i,j),(1,j,z),(2,z,i)}
            if pairs.isdisjoint(S):
                E.add((i,j,z))
                pairs.update(S)
        checks(n,E)
for n in (2,3):
    ambiguity(n)
print("passed",dict(counts))
