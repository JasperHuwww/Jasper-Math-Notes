"""Independent finite tests for latin-{tensor-norms,product-space,realignment}."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import product, permutations, combinations_with_replacement
from math import gcd, factorial, sqrt, pi
from cmath import exp
from random import Random

rng = Random(774330)
tot = Counter()


def octs(n, table):
    # Raw ordered rectangles first. Never infer the count from a matrix.
    counts = Counter()
    for i, j, x, y in product(range(n), repeat=4):
        try:
            t = (table[i, x], table[i, y], table[j, x], table[j, y])
        except KeyError:
            continue
        counts[t] += 1
    return sum(v*v for v in counts.values())


def paths(n, table, k, which):
    # Follow the unique alternating path with the specified labels.
    up = {(x, s): y for (x, y), s in table.items()}
    down = {(y, s): x for (x, y), s in table.items()}
    out = []
    for word in product(range(n), repeat=k):
        p = [0]*(n*n)
        for start in range(n):
            pos = start
            for i, symbol in enumerate(word):
                pos = (up if (i+which) % 2 else down).get((pos, symbol))
                if pos is None:
                    break
            if pos is not None:
                p[n*start+pos] = 1
        out.append(tuple(p))
    return out


def dot(p, q):
    return sum(a*b for a, b in zip(p, q))


def gram(words):
    # The second moment of pairwise inner products, grouped by support.
    pairs = Counter()
    for w in words:
        nz = [i for i, a in enumerate(w) if a]
        pairs.update(product(nz, repeat=2))
    return sum(v*v for v in pairs.values())


@lru_cache(None)
def orth(vs):
    if not vs:
        return ()
    old = orth(vs[:-1])
    v = vs[-1]
    for q in old:
        c = dot(q, v)
        if c:
            d = dot(q, q)
            v = tuple(a*d-c*b for a, b in zip(v, q))
            z = gcd(*v)
            if z:
                v = tuple(a//z for a in v)
    return old + ((v,) if any(v) else ())


def dictionary(n, words, oct_count):
    # Exact expected projection over all n independent ordered samples.
    # Cache only canonical lists of distinct nonzero spanning vectors.
    cache = {}

    def capture(L):
        basis = orth(tuple(sorted(set(v for v in L if any(v)))))
        if basis not in cache:
            cache[basis] = sum((Fraction(sum(dot(v, q)**2 for v in words), dot(q, q))
                                for q in basis), Fraction(0))
        return cache[basis]

    r = len(orth(tuple(sorted(set(words)))))
    assert sum(map(sum, words))**2 <= r*oct_count
    weights = Counter(words)
    mean = Fraction(0)
    for sub in combinations_with_replacement(weights, n):
        m = factorial(n)
        for a, t in Counter(sub).items():
            m = m//factorial(t)*weights[a]**t
        energy = capture(sub)
        assert energy**2 <= n*oct_count
        mean += m*energy
    assert (2*n-1)*mean >= Fraction(oct_count*n**(2*n), n)
    tot["ordered dictionaries"] += n**(2*n)


def frob4(A):
    return sum(abs(sum(x.conjugate()*y for x, y in zip(u, v)))**2
               for u in A for v in A)


def complex_test(n, tab, oct_count):
    W = [[[0j]*n for _ in range(n)] for _ in range(n)]
    for (x, y), z in tab.items():
        W[x][y][z] = rng.choice([1, 1j, -1, -1j])
    pairs = list(product(range(n), repeat=2))
    L = [[sum(a*b.conjugate() for a, b in zip(W[x][y], W[u][v]))
          for y, v in pairs] for x, u in pairs]
    fourth = frob4(L)
    assert fourth <= oct_count
    phases = [exp(2j*pi*rng.random()) for _ in range(n)]
    moment = 0
    for i in range(n):
        U = [phases[x]*exp(2j*pi*i*x/n)/sqrt(n) for x in range(n)]
        contraction = [[sum(U[x].conjugate()*W[x][y][z] for x in range(n))
                        for z in range(n)] for y in range(n)]
        v = [U[x]*U[u].conjugate() for x, u in pairs]
        a = sum(abs(sum(col[x].conjugate()*v[x] for x in range(n*n)))**2
                for col in zip(*L))
        b = frob4(contraction)
        assert abs(a-b) < 1e-8
        moment += b*b
    assert moment <= fourth + 1e-7
    tot["complex slices"] += n


def small(n, tab, exhaustive):
    expected = octs(n, tab)
    edges = [(*xy, s) for xy, s in tab.items()]
    for a, b, c in permutations(range(3)):
        tr = {(e[a], e[b]): e[c] for e in edges}
        words = paths(n, tr, 2, 0)
        assert gram(words) == expected
        assert sum(map(sum, words)) == sum(v*v for v in Counter(x for x, y in tr).values())
        tot["axis permutations"] += 1
    if exhaustive:
        dictionary(n, paths(n, tab, 2, 0), expected)
    for k in (3, 4):
        for start in (0, 1):
            words = paths(n, tab, k, start)
            assert gram(words) <= expected*n**(2*k-4)
            assert sum(map(sum, words))*n**(k-1) >= len(tab)**k
            tot["long products"] += 1
    complex_test(n, tab, expected)
    tot["tables"] += 1


def offset(m, b, sharp):
    n = m*b
    xi = [[i*i*j % b if sharp else rng.randrange(b) for j in range(m)] for i in range(m)]
    tab = {(i*b+u, j*b+v): ((i+j) % m)*b+(u+v+xi[i][j]) % b
           for i, j in product(range(m), repeat=2) for u, v in product(range(b), repeat=2)}
    # Avoid a large rectangle dictionary using the exact n^5 trials when small.
    if n <= 16:
        count = octs(n, tab)
    else:
        count = gram(paths(n, tab, 2, 0))
    floor = (m**3-(m-1)**3)*n**5//m**3
    assert count >= floor
    if sharp:
        assert count == floor
    # Block circulant orthogonal projection after column reflection.
    T = {}
    for pair, s in tab.items():
        if rng.randrange(3):
            T[pair] = s
    mult = Counter((x//b, y//b, (x+y) % b, s) for (x, y), s in T.items())
    energy_b = sum(u*u for u in mult.values())
    raw = gram(paths(n, T, 2, 0))
    assert energy_b**4 <= raw*m*n**3*b**4
    assert len(T)**8 <= raw*m*n**11
    tot["offset boards"] += 1


if __name__ == "__main__":
    for n in (2, 3):
        for mask in range(1 << (n*n)):
            board = {(i, j): (i+j) % n for i, j in product(range(n), repeat=2)
                     if mask >> (n*i+j) & 1}
            small(n, board, True)
    for n in (4, 5, 6):
        for _ in range(15):
            board = {(i, j): (i ^ j) if n == 4 else (i+j) % n
                     for i, j in product(range(n), repeat=2) if rng.randrange(4)}
            small(n, board, False)
    for m, b in [(2, 2), (2, 4), (3, 3), (3, 4), (4, 4)]:
        for _ in range(8):
            offset(m, b, False)
    offset(3, 3, True)
    offset(5, 5, True)
    print(dict(tot))
