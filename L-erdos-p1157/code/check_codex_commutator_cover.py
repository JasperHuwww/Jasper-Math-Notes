"""Exact integer checks for latin-commutator-cover and latin-slice-defect."""
from collections import Counter
from itertools import product, combinations
from random import Random

from check_codex_crossing_rank import rank
from check_codex_latin_border import multiply

rng = Random(86519)
tot = Counter()


def subset(n):
    return [i for i in range(n) if rng.randrange(3)]


def submatrix(K, V, Y):
    return [[K[v][y] for y in Y] for v in V]


def independent(K, V, Y):
    basis = []
    for v in rng.sample(list(V), len(V)):
        if rank(submatrix(K, basis+[v], Y)) > len(basis):
            basis.append(v)
    return basis


def comm(M, K, N):
    U = multiply(multiply(M, K), N)
    W = multiply(multiply(N, K), M)
    return [[a-b for a, b in zip(u, w)] for u, w in zip(U, W)]


def charges(S, N, table):
    load = Counter()
    for u, v in combinations(range(len(S)), 2):
        bad = 0
        for y in N[u] & N[v]:
            if table[u, y] in S[v] and table[v, y] in S[u]:
                load[y] += 1
            else:
                bad += 1
        assert bad <= len(S[u] ^ S[v])
    return load


def test_cut(n, H, M, N, S, K):
    A = range(n)
    R = 0
    for s, t in product(A, repeat=2):
        users = [u for u in A if s in S[u]]
        C = [y for (u, y), z in H.items() if z == t and s not in S[u]]
        d = rank(comm(M[s], K, M[t]))
        assert d >= rank(submatrix(K, users, C))
        R += d
        tot["local rank bounds"] += 1
    V = independent(K, A, A)
    Y = independent(list(zip(*K)), A, V)
    assert len(V) == len(Y) == rank(K)
    for L, B, T in [(A, V, Y), (A, A, A), (subset(n), subset(n), subset(n))]:
        score = 0
        for u in L:
            b = independent(K, B, set(T) & N[u])
            score += sum(len(S[v]-S[u]) for v in b)
        assert score**2 <= len(T)*len(L)*n*R
        tot["two basis tests"] += 1


def equations(n, M, L):
    # Full matrix of linear conditions on K. Column order v,y.
    U = [[[sum(a*T[i][j] for a, T in zip(s, M)) for j in range(n)]
          for i in range(n)] for s in L]
    return [[A[i][v]*B[y][j]-B[i][v]*A[y][j]
             for v, y in product(range(n), repeat=2)]
            for A, B in combinations(U, 2) for i, j in product(range(n), repeat=2)]


def test_defect(n, M, N, S, X, Y, k):
    # Random label subspace of codimension k, with guaranteed pivot minors.
    p = rng.sample(range(n), n)
    L = [[int(p[j] == i) if p[j] < n-k else rng.choice([-1, 0, 1])
          for j in range(n)] for i in range(n-k)]
    eq = equations(n, M, L)
    a = rank(eq)
    if a == n*n:
        tot["trivial kernels"] += 1
        return
    l = k*(k+1)//2
    for v, y in product(range(n), repeat=2):
        # A nonzero value is possible iff that evaluation is outside the row span.
        if rank(eq+[[int(j == v*n+y) for j in range(n*n)]]) == a:
            continue
        tot["supported positions"] += 1
        exc = {u for u in range(n) if y in N[u] and len(S[v]-S[u]) > l}
        if not X[v] and not Y[y]:
            assert len(exc) <= l
        if k:
            # At row v every nonzero vector in the test has at most the
            # largest b consistent with b*b <= l*(b+2*X[v]).
            b = max(j for j in range(n+1) if j*j <= l*(j+2*X[v]))
            d = sum(y in N[u] and len(S[v]-S[u]) > b for u in range(n))
            assert d*d <= l*(d+2*Y[y])
            tot["load comparisons"] += 1


def board(n, H, extra=False):
    A = range(n)
    M = [[[rng.choice([-2, -1, 1, 2]) if H.get((x, y)) == s else 0
           for x in A] for y in A] for s in A]
    N = [{y for y in A if (u, y) in H} for u in A]
    S = [{H[u, y] for y in N[u]} for u in A]
    Y = charges(S, N, H)
    HT = {(y, u): s for (u, y), s in H.items()}
    X = charges([{s for (y, _), s in HT.items() if y == u} for u in A],
                [{v for (y, v) in HT if y == u} for u in A], HT)
    for d in (1, n):
        K = multiply([[rng.randrange(-1, 2) for _ in range(d)] for _ in A],
                     [[rng.randrange(-1, 2) for _ in A] for _ in range(d)])
        test_cut(n, H, M, N, S, K)
    if n <= 3 or extra:
        for k in range(min(n, 3)):
            test_defect(n, M, N, S, X, Y, k)
    if extra:
        # Count witnesses directly once for comparison with pivot loads.
        edges = [(x, y, z) for (x, y), z in H.items()]
        for i, loads in enumerate([X, Y]):
            raw = Counter()
            for four in combinations(edges, 4):
                if sum(len(set(col)) for col in zip(*four)) > 7:
                    continue
                # With pivot i the OTHER two parts must both have size two.
                if all(len({e[j] for e in four}) == 2 for j in range(3) if j != i):
                    raw.update(k for k, j in Counter(e[i] for e in four).items() if j == 2)
            assert raw == loads
    tot["tables"] += 1


if __name__ == "__main__":
    for n in (2, 3):
        for mask in range(1 << (n*n)):
            board(n, {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)
                      if mask >> (x*n+y) & 1}, True)
    for n in (4, 5, 6, 8):
        for j in range(12):
            H = {(x, y): (x ^ y if n in (4, 8) else (x+y) % n)
                 for x, y in product(range(n), repeat=2) if rng.randrange(3)}
            board(n, H, j < 5 and n <= 5)
    print(dict(tot))
