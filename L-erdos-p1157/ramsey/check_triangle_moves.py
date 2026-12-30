"""Exact path, overlap, and single-helper checks for triangle-threshold and triangle-marks."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random


def groups(n, dihedral=False):
    if not dihedral:
        return [[a ^ x for x in range(n)] for a in range(n)]
    r = n//2

    def mul(i, j):
        return r*((i//r+j//r) % 2)+(i % r+(-1)**(i//r)*(j % r)) % r
    return [[mul(x, a) for x in range(n)] for a in range(n)]


def check(matrix, holes, graph, stats):
    n = len(matrix)
    L = range(n)
    P = [[-1]*(2*n+1) for _ in L]
    lab = {}
    for i, row in enumerate(matrix):
        for x, v in enumerate(row):
            if (x, v) not in holes:
                P[i][x] = n+v
                P[i][n+v] = x
                lab[x, n+v] = lab[n+v, x] = i
    assert len(lab) == 2*(n*n-len(holes))
    good = set()
    for i, j, x in product(L, L, range(2*n)):
        if i != j and P[i][P[j][x]] >= 0 and P[i][P[j][x]] == P[j][P[i][x]]:
            good.add((i, j, x))
    E = {(i, j): n-sum((i, j, x) in good for x in L) for i in L for j in L if i != j}
    if graph is None:
        graph = [{j for j in L if j != i and not E[i, j]} for i in L]
    err = max((E[i, j] for i in L for j in graph[i]), default=0)
    assert 2*err < n
    for i, j in E:
        assert E[i, j] == n-sum((i, j, x+n) in good for x in L)

    def form(x, seq):
        for j in seq:
            x = P[j][x]
        return x

    def translate(b, start, seq):
        x = start
        for j in seq:
            if (j, b, x) not in good:
                return False
            x = P[j][x]
        return True

    def kernel(S):
        sets = [{P[i][x] for i in S if P[i][x] >= 0} for x in L]
        return [[len(Sx & Sy) for Sy in sets] for Sx in sets]

    marks = {(x, v) for x, v in lab if x < n and (x + 3*v + x*v) % 7 in {0, 1, 2, 4}}
    M = Counter(lab[z] for z in marks)
    mass = weight = 0
    layers = defaultdict(dict)
    for b in L:
        D = graph[b]
        T = kernel(D)
        inv = Q()
        marked_inv = Q()
        first = {(x, P[i][x]) for i in D for x in L if (i, b, x) in good and
                 (P[b][P[i][x]], P[b][x]) in marks}
        for i in D:
            assert sum((x, P[i][x]) in first for x in L) >= M[i]-err
        second = {(x, P[i][x]) for i in D for x in L if P[i][x] >= 0}
        K = [[sum((x, v) in first and (u, v) in second for v in range(n, 2*n))
              for u in L] for x in L]
        link = {i: D & graph[i] for i in D}
        weight += sum(M[i]*len(link[i]) for i in D)
        for i, k in product(D, repeat=2):
            A = link[i] & link[k]
            U = [P[k][P[i][x]] for x in L]
            cost = sum(T[x][u] for x, u in enumerate(U) if u >= 0)
            assert cost > 0
            inv += Q((n-2*err)**2, cost)
            active = [x for x in L if U[x] >= 0 and (x, P[i][x]) in first]
            assert len(active) >= M[i]-2*err
            mc = sum(K[x][U[x]] for x in active)
            if active:
                assert mc > 0
                marked_inv += Q(len(active)**2, mc)
            mass += len(A)*len(active)**2
            if not A:
                continue
            R = kernel(A)
            expected = sum(R[x][y]*T[y][u] for x, u in enumerate(U)
                           if u >= 0 for y in L)
            assert expected*n*n >= len(A)**2*max(0, cost-err*n)**2
            me = sum(R[x][y]*K[y][u] for x, u in enumerate(U) if u >= 0 for y in L)
            assert me*n*n >= len(A)**2*max(0, mc-err*n)**2
            root_count = accepted = marked_count = marked_accepted = 0
            for x, a1, a in product(L, sorted(A), sorted(A)):
                u = U[x]
                y = P[a][P[a1][x]]
                if u < 0 or y < 0:
                    continue
                seq = (a, a1, i, k)
                rev = (i, k, a, a1)
                assert form(y, seq) == u
                for h in D:
                    v = P[h][u]
                    s = lab.get((y, v))
                    if s not in D:
                        continue
                    root_count += 1
                    marked_count += (y, v) in first
                    # Interchange the two pairs in four adjacent moves.
                    order = list(seq)
                    for j in (1, 0, 2, 1):
                        z = form(y, order[:j])
                        if (order[j], order[j+1], z) not in good:
                            break
                        order[j], order[j+1] = order[j+1], order[j]
                    else:
                        assert tuple(order) == rev and form(y, rev) == u
                        if not all(translate(b, y, w) for w in (seq, rev, (s, h))):
                            continue
                        accepted += 1
                        t = P[b][y]
                        z = form(t, seq)
                        assert t >= n and z >= n and z == form(t, rev) == form(t, (s, h))
                        assert lab[y, t] == b and lab[y, P[h][u]] == s
                        # Both roots lie in the same original symbol class.
                        assert lab[P[h][z], t] == s
                        assert ((P[h][z], t) in marks) == ((y, v) in first)
                        marked_accepted += (y, v) in first
                        data = layers[y, h, a1, i]
                        assert (a, k, t) not in data
                        data[a, k, t] = s
            assert root_count == expected
            assert marked_count == me
            assert marked_count-marked_accepted <= 14*err*n*len(A)**2
            stats["marked raw"] += marked_count
            stats["marked transported"] += marked_accepted
            assert root_count-accepted <= 14*err*n*len(A)**2
            stats["slices"] += 1
            stats["raw"] += root_count
            stats["translated"] += accepted
        assert inv <= n*n and marked_inv <= n*n
        stats["reciprocals"] += 1
        for cut in range(1, n+1):
            lhs = sum(Q(len(link[i] & link[k]), len(link[i]))
                      for i, k in product(D, repeat=2) if len(link[i]) >= cut)
            assert lhs >= sum(map(len, link.values()))-2*cut*n
            stats["link bounds"] += 1

    assert mass*n*n >= max(0, weight-2*err*n**3)**2
    for (y, h, a1, i), data in layers.items():
        seen = [set() for _ in range(4)]
        symbols = {}
        for (a, k, t), s in data.items():
            assert symbols.setdefault((a, k), s) == s
            p, d = form(t, (a, a1)), form(t, (i, k))
            z1, z2 = form(p, (i, k)), form(d, (a, a1))
            assert z1 == z2 and lab[P[h][z1], t] == s
            word = (a, k, p, d)
            for j in range(4):
                face = word[:j]+word[j+1:]
                assert face not in seen[j]
                seen[j].add(face)
        stats["layers"] += 1

    if layers:
        y, h, a1, i = max(layers, key=lambda a: len(layers[a]))
        symbols = {(a, k): s for (a, k, _), s in layers[y, h, a1, i].items()}
        preimages = Counter()
        for (a, k), p, d in product(symbols, range(n, 2*n), range(n, 2*n)):
            t1, t2 = form(p, (a1, a)), form(d, (k, i))
            z1, z2 = form(p, (i, k)), form(d, (a, a1))
            v1, v2 = P[h][z1], P[h][z2]
            if not all((v, t) in lab for v in (v1, v2) for t in (t1, t2)):
                continue
            if lab[v1, t1] != symbols[a, k] or lab[v2, t2] != symbols[a, k]:
                continue
            if t1 != t2:
                assert v1 != v2
                preimages[t1, t2, v1, v2] += 1
                stats["proper"] += 1
                stats["proper marked"] += all((v, t) in marks
                                              for v in (v1, v2) for t in (t1, t2))
        assert max(preimages.values(), default=0) <= n
    stats["boards"] += 1


def main():
    stats = Counter()
    rng = Random(1157953)
    for n, dihedral in ((4, False), (8, True), (8, False)):
        matrix = groups(n, dihedral)
        check(matrix, set(), None, stats)
        if dihedral:
            exact = [{j for j in range(n) if i != j and all(
                matrix[j].index(matrix[i][x]) == matrix[i].index(matrix[j][x])
                for x in range(n))} for i in range(n)]
        else:
            exact = [set(range(n))-{i} for i in range(n)]
        for _ in range(3):
            graph = [set() for i in range(n)]
            for i, j in combinations(range(n), 2):
                if j in exact[i] and rng.random() < 0.8:
                    graph[i].add(j)
                    graph[j].add(i)
            holes = set() if n == 4 else {(rng.randrange(n), rng.randrange(n))}
            check(matrix, holes, graph, stats)
    print(stats)


if __name__ == "__main__":
    main()
