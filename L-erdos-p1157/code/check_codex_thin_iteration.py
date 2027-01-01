"""Exact local checks for thin-neighbours, thin-caps and thin-iteration.

All graphs retain their original missing sets when restricted.
The integer tests below do not verify the asymptotic argument.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(1071038)
stats = Counter()


def tables(n, a):
    row = [set() for _ in range(n)]
    col = [set() for _ in range(n)]
    entries = []

    def step(k):
        if k == n * n:
            yield entries[:]
            return
        y, z = divmod(k, n)
        yield from step(k + 1)
        for i in range(a):
            if i not in row[y] and i not in col[z]:
                row[y].add(i)
                col[z].add(i)
                entries.append((y, z + n, i))
                yield from step(k + 1)
                entries.pop()
                col[z].remove(i)
                row[y].remove(i)

    yield from step(0)


def graph(n, a, entries):
    adj = [{} for _ in range(2 * n)]
    for v, w, i in entries:
        assert v < n <= w and w not in adj[v]
        assert i not in adj[v].values() and i not in adj[w].values()
        adj[v][w] = adj[w][v] = i
    missing = [set(range(a)) - set(row.values()) for row in adj]
    return adj, missing


def all_pairs(adj, miss, a):
    vertices = range(len(adj))
    q = u2 = p2 = p1 = q2 = trace = 0
    for v in vertices:
        for w in adj[v]:
            u2 += len(miss[v] & miss[w])
            for t in adj[v]:
                q += int(w != t and adj[v][t] not in miss[w]
                         and adj[v][w] not in miss[t])
        for w in vertices:
            common = adj[v].keys() & adj[w].keys()
            trace += len(common)**2
            if v == w:
                continue
            p = sum(adj[v][y] in miss[w] for y in common)
            p1 += p
            p2 += p * (p - 1)
            q2 += sum(adj[v][y] not in miss[w] and adj[w][y] not in miss[v]
                      for y in common)
    assert q2 == q
    assert p2 <= a * q + 2 * a * u2
    assert trace <= len(adj)*a*a + 3 * (2*(p1+p2)+a*q)
    stats["tables"] += 1
    stats["p(p-1)"] += p2
    stats["reciprocals"] += q
    return q, u2


def local(adj, miss, a, D):
    if not D:
        return
    classes = {}
    for i in range(a):
        classes.setdefault(rng.randrange(1 + a//2), []).append(i)
    parts = list(classes.values())
    s = len(D)
    B = {v: [sum(i in miss[w] for w in adj[v] if w in D)
             for i in range(a)] for v in D}
    threshold = rng.randint(1, a)
    errors = penalties = swaps = F(0)
    low = high = q = u2 = 0
    for v in D:
        u2 += sum(B[v][i] for i in miss[v])
        for C in parts:
            diffs = sum((B[v][i]-B[v][j])**2 for i in C for j in C)
            errors += F(diffs, 2 * len(C))
            swaps += F(sum(B[v][i] >= threshold for i in C)
                       *len(miss[v].intersection(C)), len(C))
    # B is in units 1/a. Check T <= 2u/tau + 8e^2/tau^2.
    assert swaps <= F(2*u2, threshold) + 8*errors / threshold**2

    def both(v, w, z):
        return (w != z and adj[v][w] not in miss[z]
                and adj[v][z] not in miss[w])

    for v in D:
        N = [w for w in adj[v] if w in D]
        Q = sum(both(v, w, z) for w in N for z in N)
        q += Q
        m = sum(B[v][adj[v][w]] < threshold for w in N)
        low += m
        assert m*m <= m + Q + 2*a*threshold
        for C in parts:
            # At this step B must be read at the OTHER endpoint.
            L = [w for w in N if adj[v][w] in C and B[w][adj[v][w]] >= threshold]
            b = len(L)
            high += b
            holes = sum(len(miss[w].intersection(C)) for w in L)
            bad = sum(both(v, w, z) for w in L for z in L)
            penalties += F(bad, len(C))
            assert b*b <= b + bad + 2*holes
    assert low + high == sum(w in D for v in D for w in adj[v])
    assert low**2 <= s*(a*s + q + 2*a*threshold*s)
    assert high**2 <= s*a*(s*len(parts)+penalties+2*swaps)
    assert penalties**2 <= s * len(parts) * q
    stats["local"] += 1
    stats["reverse moves"] += high


def walk(adj, miss, a, centered=False):
    # f is a projection off a random subset of the coordinate directions.
    keep = [i for i in range(a) if rng.randrange(3)] or [0]
    D = [v for v in range(len(adj)) if rng.randrange(4)]
    if not D:
        return
    length = rng.choice([4, 6, 8])
    def mv(D0, g):
        return {v: sum(g[w] for w in adj[v] if w in D0) for v in D0}
    def value(v, i):
        return 3*int(i in miss[v])-1 if centered else int(i in miss[v])
    def term(v, z):
        return sum(value(z, i)*value(v, i) for i in keep)
    A = {v: {i: sum(value(w, i) for w in adj[v] if w in D)
             for i in keep} for v in D}
    energy = sum(x*x for v in D for x in A[v].values())
    scale = len(D)*a*(4 if centered else 1)
    signed = 0
    for z in D:
        layers = [{v: term(v, z) for v in D}]
        for i in range(length):
            layers.append(mv(D, layers[-1]))
        start = layers[-1][z]
        signed += start
        if start <= 0:
            continue
        W = {v for v in D if any(2*abs(g[v])*a**(length-i) >= start
                                  for i, g in enumerate(layers))}
        g = {v: layers[0][v] for v in W}
        for _ in range(length):
            g = mv(W, g)
        assert 2*abs(start-g[z]) <= start
        stats["first exits"] += 1
        stats["signed first exits"] += int(centered)
        stats["strict caps"] += int(len(W) < len(D))
    assert signed*scale**(length//2-1) >= energy**(length//2)
    stats["residual moments"] += 1


def check(n, a, entries, paths):
    adj, miss = graph(n, a, entries)
    result = all_pairs(adj, miss, a)
    D = {v for v in range(2*n) if rng.randrange(4)}
    local(adj, miss, a, D)
    if paths:
        walk(adj, miss, a, centered=bool(stats['tables']%3))
    return result


def unequal(b, c, a, edges):
    adj = [{} for _ in range(b+c)]
    for y, z, i in edges:
        assert y < b <= z and i not in adj[y].values() and i not in adj[z].values()
        adj[y][z] = adj[z][y] = i
    miss = [set(range(a))-set(row.values()) for row in adj]
    ordered_u = sum(len(miss[v] & miss[w]) for v in range(b+c) for w in adj[v])
    m = len(edges)
    # Test each orientation with an independent centered weight.
    for Y, Z in [(range(b), range(b,b+c)), (range(b,b+c), range(b))]:
        Q = B = 0
        for z in Z:
            for y, i in adj[z].items():
                for w, j in adj[z].items():
                    if y != w:
                        Q += int(i not in miss[w] and j not in miss[y])
                        B += int(i in miss[w] and j in miss[y])
        mu, nu = F(m,len(Y)), F(m,len(Z))
        variance = (2*sum((len(adj[y])-mu)**2 for y in Y)
                    +sum((len(adj[z])-nu)**2 for z in Z))
        assert Q == variance + (2*mu+nu-2*a-1)*m + ordered_u + B
        raw = [rng.choice([-1, 0, 1]) for _ in range(a)]
        weights = [a*v-sum(raw) for v in raw]
        maximum = max(map(abs, weights))
        def cost(V):
            return sum(sum(weights[i] for i in adj[v].values())**2 for v in V)
        assert cost(Z)+2*cost(Y) <= (ordered_u+B+Q+m)*maximum**2
        stats["unequal orientations"] += 1


def main():
    for k, entries in enumerate(tables(3, 3)):
        check(3, 3, entries, k % 5 == 0)
    # A two-sided tournament with 4 labels and one missing at each state.
    L = [0, 2, 3, 1]
    edges = [(i, 4+j, L[i ^ j] ^ j) for i in range(4) for j in range(4) if i != j]
    adj, miss = graph(4, 4, edges)
    assert all_pairs(adj, miss, 4) == (0, 0)
    for mask in range(1, 256):
        local(adj, miss, 4, {i for i in range(8) if mask >> i & 1})
    for n in range(4, 11):
        for _ in range(40):
            a = rng.randint(2, n)
            entries = [(i, j+n, (i+j) % n) for i, j in product(range(n), repeat=2)
                       if (i+j) % n < a and rng.randrange(6)]
            check(n, a, entries, True)
    for b in range(2, 10):
        for c in range(2, 10):
            if b == c:
                continue
            for _ in range(20):
                a = rng.randint(2, max(b, c))
                n = max(b, c)
                edges = [(i, b+j, (i+j)%n) for i in range(b) for j in range(c)
                         if (i+j)%n < a and rng.randrange(4)]
                unequal(b, c, a, edges)
    print(dict(stats))


if __name__ == "__main__":
    main()
