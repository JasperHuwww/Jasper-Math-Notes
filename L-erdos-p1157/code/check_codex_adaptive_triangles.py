"""Finite checks for adaptive-triangles.md. No third-party libraries."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles


def column_model(n, rng):
    # Entry-scale sign matrix with exactly known singular projections.
    # A row picks a Walsh character. Multiplicities are nonuniform.
    sigma = [rng.randrange(n) for _ in range(n)]
    if rng.randrange(2):
        sigma = [min(s, rng.randrange(1 + n // 4)) for s in sigma]
    counts = Counter(sigma)
    order = sorted(range(n), key=lambda k: (-counts[k], k))
    lam = [counts[k] for k in order] + [0]   # n times squared singular values
    rank = {k: i+1 for i, k in enumerate(order)}
    mat = [[(-1)**bin(s & j).count("1") for j in range(n)] for s in sigma]
    return mat, [rank[s] for s in sigma], lam


def dyadic(n, C, m, lam):
    j = 1
    while j < C*m:
        j *= 2
    options = []
    while j <= 2*C*C*m:
        options.append(j)
        j *= 2
    return min(options, key=lambda a: a*lam[min(n, a)])


def exact_sums(n, rng, stats):
    mat, rank, lam = column_model(n, rng)
    powers = [2**k for k in range(n.bit_length())]
    assert sum(j*lam[j] for j in powers) <= 2*n
    for C in (1, 2, 4):
        for transpose in (False, True):
            masses = [rng.randrange(1, n+1) if r % 2 else rng.choice(powers) for r in range(n)]
            bins = defaultdict(list)
            for i, m in enumerate(masses):
                j = dyadic(n, C, m, lam)
                assert C*m <= j <= 2*C*C*m
                bins[j].append(i)
            err = 0
            for j, cols in bins.items():
                v = [rng.choice((-1, 0, 1)) for _ in range(n)]
                def response(i):
                    if transpose:
                        return sum(v[p]*mat[i][p] for p in range(n)) if rank[i] > j else 0
                    return sum(v[p]*mat[p][i] for p in range(n) if rank[p] > j)
                squares = [response(i)**2 for i in range(n)]
                assert sum(squares) <= n*lam[min(n,j)]*sum(x*x for x in v)
                err += sum(masses[i]*squares[i] for i in cols)
                stats["rank_bins"] += 1
            assert C*err <= 2*n**3
            # A common test over m different columns as in (9).
            m = rng.randrange(1, n+1)
            cols = rng.sample(range(n), m)
            j = (C*n+m-1)//m
            v = [rng.randrange(2) for _ in range(n)]
            assert C*sum(response(i)**2 for i in cols) <= m*n*n
            stats["moving_ranks"] += 1


def board(n, rng, stats):
    full = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
    if rng.randrange(2):
        full = [(x, y, x ^ y) for x, y, _ in full]
    density = rng.randrange(30, 78)
    arcs, xy, xz, yz = triangles(n, [e for e in full if rng.randrange(100) < density])
    buckets = defaultdict(list)
    for a,b,c,r,s,t in arcs.values():
        if rng.randrange(4):
            buckets[a,b,c].append(s)
    stats["hosts"] += 1
    for (a,b,c), values in buckets.items():
        assert len(values) == len(set(values)) <= n
        inputs = [p for p in range(n) if (p,b) in xy]
        U = {p for p in inputs if ((a,xy[p,b]) in xz) != ((p,c) in xz)}
        A, u = len(inputs), len(U)
        if not A:
            continue
        for s in values:
            I = {p for p in inputs if (p,s) in xy}
            H = {p for p in inputs if (s,xy[p,b]) in yz}
            zero = set(inputs)-I-H
            sign_product = A-2*len(I ^ H)
            assert 4*len(zero) == A-(2*len(I)-A)-(2*len(H)-A)+sign_product
            assert u <= len(zero)+len(I & U)+len(H & U)
            assert 2*sum(1 if p not in U else -1 for p in inputs) == 2*A-4*u
            for D in (I, H):
                # Exact Cauchy for the centred indicator on the matching.
                response = A*(2*len(U & D)-u)-u*(2*len(D)-A)
                assert response**2 <= A*A*u*(A-u)
            stats["occurrences"] += 1
        stats["repeated_tips"] += len(values)>1


def scalar_grid():
    den = 96
    for m, k in product(range(den+1), repeat=2):
        # [(u - (1-u)b)_+]^2 <= [u^2 - u(1-u)b]_+
        diff = m*den-(den-m)*k
        assert max(0, diff)**2 <= max(0, m*den*diff)
        if 2*m <= den:
            assert (diff <= 0) == ((den-2*m)*(den+k) >= den*(den-k))
    return (den+1)**2


if __name__ == "__main__":
    rng = Random(12238)
    stats = Counter()
    for n in (4,8,16,32,64):
        for _ in range(32):
            exact_sums(n, rng, stats)
            if n <= 32:
                board(n, rng, stats)
    stats["scalar_tests"] = scalar_grid()
    print(dict(stats))
