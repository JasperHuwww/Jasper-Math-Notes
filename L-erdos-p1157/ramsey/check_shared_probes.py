"""Small independent checks for shared-probes.md. Integer tests except stated logs."""
from collections import Counter
from itertools import product
from math import lcm, log2, prod
from random import Random

rng = Random(1157378)
stats = Counter()


def entropy(p):
    return sum(-x*log2(x) for x in (p, 1-p) if x)


def trial(n):
    S = range(n)
    P = {(a, b): (a+b) % n for a in S for b in S if rng.randrange(3)}
    G = {(a, z) for (a, b), z in P.items()}
    def sign(a, z):
        return 2*((a, z) in G)-1
    D = [z for z in S if rng.randrange(2)] or [0]
    A = [a for a in S if rng.randrange(2)] or [n-1]
    u = len(A)
    hit = [sum((a, z) in G for a in A) for z in D]
    visits = [sum(P.get((a, b)) in D for a in A) for b in S]
    dbl = sum((x, P.get((y, b))) in G and (y, P.get((x, b))) in G
              for x in A for y in A for b in S)
    assert sum(hit) == sum(visits)
    assert sum(hit)**2 <= n*sum(t*t for t in visits)
    assert sum(t*t for t in visits) <= 2*sum(t*(u-t) for t in hit)+dbl
    assert sum(hit)**2 <= n*(sum(entropy(t/u) for t in hit)*u*u/2+dbl)+1e-8
    stats["entropy charges"] += 1
    m = 4
    probes = [rng.choice(D) for _ in range(m)]
    X = [tuple(sign(a, z) for z in probes) for a in S]
    Z = [Counter(x[:j] for x in X) for j in range(m+1)]
    for x in X:
        assert abs(sum(log2(Z[j][x[:j]]/Z[j+1][x[:j+1]]) for j in range(m))
                   -log2(n/Z[m][x])) < 1e-9
        stats["telescoping information tests"] += 1
    for j in range(m):
        for prefix, total in Z[j].items():
            yes = Z[j+1][prefix+(1,)]
            z = sum(log2(total/Z[j+1][x[:j+1]]) for x in X if x[:j] == prefix)
            assert abs(z/total-entropy(yes/total)) < 1e-9
            stats["posterior tests"] += 1
    scale = lcm(*range(1, n+1))
    d = [[scale*x[j]-sum(y[j] for y in X if y[:j] == x[:j])*(scale//Z[j][x[:j]])
          for j in range(m)] for x in X]
    Y = [[rng.choice((-1, 1)) for _ in range(m)] for a in S]
    for j in range(m):
        quad = sum(d[a][j]*d[b][j]*Y[a][j]*Y[b][j] for a in A for b in A)
        assert quad == sum(d[a][j]*Y[a][j] for a in A)**2
        stats["conditional squares"] += 1
    base = 9*scale*scale
    for b in S:
        resp = [rng.choice((-1, 1)) for _ in range(m)]
        v = sum(prod(base+d[a][j]*d[b][j]*resp[j]*Y[b][j] for j in range(m))
                for a in S)
        assert v == n*base**m
        stats["positive product normalizations"] += 1
    # All rows with a given admissible pair of strings form a product set.
    family = list(product((-1, 1), repeat=m))
    target = [tuple(rng.choice(family)) for _ in range(2)]
    cap = rng.randrange(1, n+1)
    actual = 0
    count = 0
    for x, y in product(Z[m], repeat=2):
        if Z[m][x] > cap or Z[m][y] > cap:
            continue
        v = tuple(a*b*c*d for a, b, c, d in zip(x, y, *target))
        if len(set(v)) == 1:
            count += 1
            actual += Z[m][x]*Z[m][y]
    assert actual <= count*cap**2 and count <= 4*2**m
    stats["joint string bounds"] += 1


def word_law(n, k):
    S = range(n)
    U = list(product(S, repeat=k))
    L = {}
    for b in S:
        for s in S:
            pi = rng.sample(list(S), n)
            for x in S:
                if rng.randrange(4):
                    L[b, s, x] = pi[x]
    inv = {(b, s, c): x for (b, s, x), c in L.items()}
    forwards = Counter()
    direct = Counter()
    reverse = Counter()
    for a in U:
        for b, s in product(S, repeat=2):
            c = tuple(L.get((b, s, x)) for x in a)
            if None in c:
                continue
            forwards[a, b, c] += 1
            reverse[b, c] += 1
            for t in S:
                w = tuple(inv.get((b, t, z)) for z in c)
                if None not in w:
                    direct[a, w] += 1
    for a in U:
        assert sum(forwards[a, b, c] for b in S for c in U) <= n**2
    assert all(v <= n for v in reverse.values())
    for a, w in product(U, repeat=2):
        assert direct[a, w] == sum(forwards[a, b, c]*forwards[w, b, c]
                                  for b in S for c in U)
        stats["synchronized returns"] += 1


def translations(d, k):
    n = 2**d
    S = range(n)
    law = Counter()
    def f(x, z):
        return bin(x & z).count("1") % 2
    for w in S:
        D = [z for z in S if not f(w, z)]
        assert len(D)*2 >= n
        for a in product(S, repeat=k):
            dest = tuple(x ^ w for x in a)
            law[a, dest] += 1
            assert all(f(x, z) == f(y, z) for x, y in zip(a, dest) for z in D)
            stats["translations"] += 1
    assert len(law) == n**(k+1)
    assert all(v*n**(2*k) == n**(k-1)*n**(k+1) for v in law.values())


for n in range(3, 10):
    for _ in range(40):
        trial(n)
for n in (2, 3, 4):
    for k in (1, 2, 3):
        word_law(n, k)
for d in (1, 2, 3):
    for k in (1, 2, 3):
        translations(d, k)
for key, value in sorted(stats.items()):
    print(key, value)

