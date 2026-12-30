"""Finite audit of tree-obstruction.md and crossed-partitions.md."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from random import Random


def closure(E, seeds):
    known = set(seeds)
    while True:
        t = len(known)
        for e in E:
            if len(known.intersection(e)) >= 2:
                known.update(e)
        if t == len(known):
            return known


def chart(E):
    P = [set() for _ in range(3)]
    types = {}
    for e in E:
        for i, v in enumerate(e):
            assert types.setdefault(v, i) == i
            pair = e[(i+1) % 3], e[(i+2) % 3]
            assert pair not in P[i]
            P[i].add(pair)
    has_four = has_six = False
    for a, b in combinations(E, 2):
        hit = [((a[(i+1) % 3], b[(i+2) % 3]) in P[i]
                and (b[(i+1) % 3], a[(i+2) % 3]) in P[i]) for i in range(3)]
        has_four |= any(a[i] == b[i] and hit[i] for i in range(3))
        has_six |= all(hit) and set(a).isdisjoint(b)
    return has_four, has_six


def forest(E):
    for drop in range(3):
        part = {}
        for e in sorted(E):
            u, v = e[(drop+1) % 3], e[(drop+2) % 3]
            a, b = part.setdefault(u, u), part.setdefault(v, v)
            assert a != b
            part = {x: (a if k == b else k) for x, k in part.items()}


def emit(E, k, fixed, leaves):
    V = set(fixed).union(*E)
    assert len(V) == k + len(E)
    # Derive the omitted terminal, tracking all path counts.
    coeff = {x: tuple(int(x == y) for y in leaves[1:])
             for x in set(fixed).union(leaves[1:])}
    while len(coeff) < len(V):
        t = len(coeff)
        for e in E:
            if sum(v in coeff for v in e) == 2:
                u, v = [coeff[i] for i in e if i in coeff]
                w, = [i for i in e if i not in coeff]
                coeff[w] = tuple(a+b for a, b in zip(u, v))
        assert len(coeff) > t
    assert coeff[leaves[0]] == (1,)*(len(leaves)-1)
    # Independent closure computation, without finding tree links.
    inputs = set(fixed).union(leaves)
    common = {(a, b): closure(E, inputs - {a, b})
              for a, b in product(leaves, repeat=2) if a != b}
    label = {}
    for i, u in product(leaves, V):
        label[i, u] = u, min(j for j in leaves if i == j or u in common[i, j])
    for (i, j), K in common.items():
        assert {u for u in V if label[i, u] == label[j, u]} == K
    out = set()
    for e in E:
        fibres = {tuple(label[i, v] for v in e) for i in leaves}
        forest(fibres)
        out.update(fibres)
    r = {label[i, v] for i in leaves for v in inputs if i != v}
    W = r.union(*out)
    assert len(W) - len(out) == len(r) == k+1
    assert closure(out, r) == W
    old4, old6 = chart(E)
    new4, new6 = chart(out)
    assert old4 or not new4
    assert old4 or old6 or not new6


def small_trees():
    counts = Counter()

    def generate(parts, E, k):
        if len(E) < 3:
            for a, b in combinations(range(len(parts)), 2):
                if parts[a] == parts[b] or any({a, b}.issubset(e) for e in E):
                    continue
                P = parts + [3-parts[a]-parts[b]]
                e = tuple(sorted((a, b, len(parts)), key=P.__getitem__))
                generate(P, E+[e], k)
            return
        V = set(range(len(parts)))
        for U in combinations(sorted(V), k+1):
            leaf = tuple(x for x in U if closure(E, set(U)-{x}) == V)
            if len(leaf) < 3:
                continue
            # Also freeze some of the positions which could be omitted.
            for s in range(3, len(leaf)+1):
                for L in combinations(leaf, s):
                    emit(E, k, set(U)-set(L), L)
                    counts[k, s] += 1

    for parts in ([0, 1, 2], [0, 0, 1, 2], [0, 1, 2, 0, 1]):
        generate(parts, [], len(parts))
    print("lifts by dimension and number of terminals", dict(counts))
    assert sum(counts.values()) > 1000


def four_cycles(E):
    adj = defaultdict(set)
    for x, y in E:
        adj[x].add(y)
    return sum(len(A & B)**2 for A in adj.values() for B in adj.values())


def words(n, table):
    out = Counter()
    for i, j, s, t in product(range(n), repeat=4):
        corners = ((i, s), (i, t), (j, s), (j, t))
        out.update(product(*(table.get(z, ()) for z in corners)))
    return out


def audit(n, U, V, S):
    a0 = Counter((a, b, c) for a, b, c, d in S)
    b0 = Counter((a, b, d) for a, b, c, d in S)
    K = max([0] + list(a0.values()) + list(b0.values()))
    L = max(len(x) for x in V.values())
    m = words(n, {i: [x] for i, x in U.items()})
    M = words(n, V)
    octa = sum(x*x for x in m.values())
    assert sum(M.values()) <= n**4*L**4
    graph = {}
    grouped = defaultdict(list)
    for (a, b, c, d), colour in S.items():
        assert U[a, b] in V[c, d]
        edge = ((a, c), (b, d))
        graph[edge] = colour
        grouped[colour].append(edge)
    cycles = four_cycles(graph)
    bound = sum(mult*min(M[word], n*K**3) for word, mult in m.items())
    assert cycles <= bound and bound**2 <= octa*n**5*K**3*L**4
    all_A = all_B = max_size = marked = 0
    lhs = Fraction(0)
    for group in grouped.values():
        u, v = map(len, map(set, zip(*group)))
        all_A += u
        all_B += v
        max_size = max(max_size, len(group))
        lhs += Fraction(len(group)**4, u**2*v**2)
        marked += four_cycles(group)
    assert lhs <= marked <= cycles
    assert len(S)**10 <= max_size**2 * all_A**4 * all_B**4 * K**3 * L**4 * octa * n**5
    return cycles, K, L


def small_lists():
    rng = Random(99174)
    count = different = mass = 0
    for n in range(2, 9):
        labels = list(range(n))
        U = {(a, b): (a+b) % n for a, b in product(labels, repeat=2)}
        V = {(c, d): [(d-c) % n] for c, d in U}
        # In this orientation a+b=d-c. The common colour is a+c=d-b.
        S = {(a, b, c, (a+b+c) % n): (a+c) % n
             for a, b, c in product(labels, repeat=3)}
        assert audit(n, U, V, S) == (n**5, 1, 1)
        for _ in range(20):
            J = {w: y for w, y in U.items() if rng.randrange(5)}
            V = {w: rng.sample(labels, rng.randint(1, min(n, 3))) for w in U}
            S = {(a, b, c, d): rng.randrange(n) for (a, b), y in J.items()
                 for (c, d), vals in V.items() if y in vals and rng.randrange(4)}
            c4, K, L = audit(n, J, V, S)
            count += 1
            mass += c4
            different += K > 1 and L > 1
    assert different > 100
    print("random list tests", count, "with both loads > 1", different,
          "ordered cycles", mass, "group equalities", 7)


if __name__ == "__main__":
    small_lists()
    small_trees()
