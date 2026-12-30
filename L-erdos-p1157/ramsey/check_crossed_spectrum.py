"""Small integer tests for crossed-spectrum.md. Denominators kept outside."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157246)
counts = Counter()


def adj(a):
    b = [-1]*len(a)
    for i, j in enumerate(a):
        if j >= 0:
            assert b[j] < 0
            b[j] = i
    return tuple(b)


def chain(*maps):
    a = maps[0]
    for b in maps[1:]:
        a = tuple(b[i] if i >= 0 else -1 for i in a)
    return a


def fixed(a):
    return sum(i == j for i, j in enumerate(a))


def dot(a, b):
    return sum(i*j for i, j in zip(a, b))


def mv(A, v):
    return [dot(row, v) for row in A]


def mm(A, B):
    bt = list(zip(*B))
    return [[dot(row, col) for col in bt] for row in A]


def trace(A):
    return sum(row[j] for j, row in enumerate(A))


def square(v):
    return [x*y for x in v for y in v]


def kron_sum(terms, n):
    out = [[0]*(n*n) for _ in range(n*n)]
    for a, b, weight in terms:
        for i, x in enumerate(a):
            if x >= 0:
                for j, y in enumerate(b):
                    if y >= 0:
                        out[i*n+j][x*n+y] += weight
    return out


def traces(words, n, probes):
    # All weights have denominator 2*n**l. The traces below are numerators.
    L = kron_sum(((a, a, w) for a, w in words.items()), n)
    Q = Counter()
    for a, wa in words.items():
        for b, wb in words.items():
            Q[chain(adj(a), b)] += wa*wb
    T = kron_sum(((a, adj(a), w) for a, w in Q.items()), n)
    assert T == list(map(list, zip(*T)))
    gram = mm(list(zip(*L)), L)
    assert gram == kron_sum(((a, a, w) for a, w in Q.items()), n)
    tau = sum(z*z for row in mm(T, T) for z in row)
    # Independent walk enumeration. Group two blocks at a time.
    halves = Counter()
    swap = 0
    for q, x in Q.items():
        for r, y in Q.items():
            a = chain(q, r)
            b = chain(adj(q), adj(r))
            halves[a, b] += x*y
            swap += x*y*fixed(chain(a, a))
    W = mm(gram, gram)
    assert swap == sum(W[i*n+j][j*n+i] for i, j in product(range(n), repeat=2))
    direct = 0
    for (a, b), x in halves.items():
        for (c, d), y in halves.items():
            direct += x*y*fixed(chain(a, c))*fixed(chain(b, d))
    assert tau == direct
    counts["block_expansions"] += len(halves)**2
    for v in probes:
        v2 = square(v)
        z = mv(L, v2)
        assert dot(z, z) == dot(v2, mv(T, v2))
        counts["tensor_identities"] += 1
    counts["traces"] += 1
    return tau, trace(W)+swap


def moment(probes):
    return sum(dot(a, b)**4 for a, b in product(probes, repeat=2))


def trial(M, length, start, full):
    n = len(M)
    words = Counter()
    for w in product(range(n), repeat=length):
        b = chain(*(adj(M[j]) if (i+start)%2 else M[j] for i, j in enumerate(w)))
        weight = 2 if full else rng.randrange(3)
        if weight and (max(b) >= 0):
            words[b] += weight
    dual = {adj(a): w for a, w in words.items()}
    K = n+1
    U, V = [[[rng.choice((-1, 0, 1)) for _ in range(n)] for _ in range(K-1)]
            + [[1]*n] for _ in range(2)]
    tau, s = traces(words, n, V)
    tau_dual, sd = traces(dual, n, U)
    assert s == sd and s%2 == 0
    p = sum(w*sum(u[i]*v[j] for i, j in enumerate(a) if j >= 0)**2
            for u, v in zip(U, V) for a, w in words.items())
    # P = p/(K*n**2*den), D_v = dv/(K**2*n**4), tr(T^4) = tau/den**8.
    du, dv = moment(U), moment(V)
    assert p**8 <= min(tau*dv, tau_dual*du)*K**6*n**12
    assert 4*p**8 <= s**2*du*dv*K**4*n**8
    counts["probe_families"] += 1
    counts["positive_tests"] += int(p > 0)


def odd(M):
    n = len(M)
    lab = {(x, z): j for j, a in enumerate(M) for x, z in enumerate(a) if z >= 0}
    pairs = list(product(range(n), repeat=2))
    G = [[int(lab.get((x, t), -1) == lab.get((y, z), -2))
          for y, t in pairs] for x, z in pairs]
    G2 = mm(G, G)
    G3 = mm(G2, G)
    G5 = mm(G3, G2)
    for r, target in [(3, G3), (5, G5)]:
        total = 0
        for w in product(M, repeat=r):
            walk = chain(*(adj(a) if i%2 else a for i, a in enumerate(w+w)))
            total += fixed(walk)
        assert trace(target) == total
        counts["odd_traces"] += 1
    # Describe the 3-step closed walks using the six-cell display (4).
    direct = 0
    inv = list(map(adj, M))
    for (x, t), b in lab.items():
        for (y, v), e in lab.items():
            p = inv[b][v]
            s = lab.get((y, t), -1)
            if p >= 0 and s >= 0 and M[e][x] == M[s][p] >= 0:
                direct += 1
    assert trace(G3) == direct
    counts["ordered_with_repetitions"] += direct


def graph_test(l, r):
    # Omit the edge between the first two chosen rungs on the upper cycle.
    b = 2*l
    m = b*r
    keep = (0, 1, b, 2*b)
    adjacencies = [set() for _ in range(2*m)]

    def join(x, y):
        assert x != y and y not in adjacencies[x]
        adjacencies[x].add(y)
        adjacencies[y].add(x)

    for i in range(m):
        if i != 0:
            join(i, (i+1)%m)
        join(i+m, (i+1)%m+m)
        if i in keep:
            join(i, m+i//b*b+(b-1-i%b))
    for v, ns in enumerate(adjacencies):
        if len(ns) == 2:
            x, y = ns
            adjacencies[x].remove(v)
            adjacencies[y].remove(v)
            ns.clear()
            join(x, y)
    live = {k for k, s in enumerate(adjacencies) if s}
    assert len(live) == 6
    right = adjacencies[min(live)]
    left = live-right
    assert len(right) == 3
    assert all(adjacencies[x] == right for x in left)
    assert all(adjacencies[x] == left for x in right)
    counts["subdivisions"] += 1


if __name__ == "__main__":
    for length, r in product(range(1, 9), range(3, 10)):
        graph_test(length, r)
    for n in range(2, 6):
        for j in range(10):
            perm = rng.sample(range(n), n)
            M = [tuple(perm[(x+y)%n] if j == 0 or rng.random() < 0.77 else -1
                       for x in range(n)) for y in range(n)]
            odd(M)
            for length in range(1, 1+(3 if n == 2 else 2 if n <= 4 else 1)):
                for start in range(2):
                    trial(M, length, start, j == 0)
    print(dict(counts))
