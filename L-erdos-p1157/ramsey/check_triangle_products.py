"""Integer checks for triangle-products.md, independent of graph removal."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random

AXES = list(permutations(range(3)))
rng = Random(1157784)
stats = Counter()


def spans(edges):
    return [len(set(p)) for p in zip(*edges)]


def template(t):
    return [(0, 0, 0)] + [v for i in range(1, t+1)
                          for v in ((0, i, i), (i, 0, i))]


def pair(a, b):
    return tuple(zip(a, b))


def private(F, f):
    j, = [j for j in range(3) if sum(g[j] == f[j] for g in F) == 1]
    return j


def check_trim(t):
    F, D = template(t), template(1)
    common = {pair(f, d) for f in F for d in D if private(F, f) != private(D, d)}
    omit = [pair(f, d) for f in F for d in D if private(F, f) == private(D, d)]
    assert len(omit) == 1+2*t
    for i in range(len(omit)+1):
        for chosen in combinations(omit, i):
            K = common.union(chosen)
            assert sum(spans(K)) == 3+len(K)
            assert {tuple(a for a, b in k) for k in K} == set(F)
            assert {tuple(b for a, b in k) for k in K} == set(D)
            stats["trims"] += 1
    if t == 1:
        left = [pair(F[i], D[(i+1) % 3]) for i in range(3)]
        assert set(left) <= common and len(common) == 6
        for a, b in combinations(common, 2):
            assert sum(i == j for i, j in zip(a, b)) == int((a in left) != (b in left))
            stats["grid pairs"] += 1


def direct(A, B):
    return {pair(a, b) for a in A for b in B}


def laws(A):
    a = len(A)
    out = []
    for i, j, k in AXES:
        f = {(e[i], e[j]): e[k] for e in A}
        left = {(x, z): y for (x, y), z in f.items()}
        assert len(f) == len(left) == a
        D, C, H = 0, 0, 0
        for x, u in product({e[i] for e in A}, repeat=2):
            for y in {e[j] for e in A}:
                if (x, y) not in f or (u, y) not in f:
                    continue
                v = left.get((x, f[u, y]))
                if v is None or (u, v) not in f:
                    continue
                D += 1
                C += f[u, v] == f[x, y]
                H += (x, f[u, v]) in left
        assert min(D, H) >= C >= a
        out.append((a, D, C, H))
    return out


def brute(A, counts):
    deg = [Counter(e[i] for e in A) for i in range(3)]
    I = N4 = N5 = extras = 0
    for Q in combinations(A, 4):
        stats["four sets"] += 1
        p = spans(Q)
        if sum(p) <= 7:
            N4 += 1
        if p == [2]*3:
            I += 1
            extras += sum(deg[j][u]-2 for j in range(3) for u in set(e[j] for e in Q))
    for Q in combinations(A, 5):
        stats["five sets"] += 1
        N5 += sum(spans(Q)) <= 8
    for a, D, C, H in counts:
        assert C == a+4*I
        assert D-a <= 24*N4 and H-C <= 120*N5
    assert 4*N4+20*I == sum(D-a for a, D, C, H in counts)
    assert 2*(N5-extras) == sum(H-C for a, D, C, H in counts)
    stats["hosts"] += 1
    stats["intercalates"] += I
    stats["path sets"] += N5-extras
    stats["leaf sets"] += extras


def random_table(n, p):
    return {(x, y, (x+y) % n) for x, y in product(range(n), repeat=2) if rng.random() < p}


def products():
    for m in (2, 3, 4, 5):
        for p in (.45, .73, 1):
            for _ in range(5):
                A = random_table(m, p)
                a = laws(A)
                brute(A, a)
                for l in (2, 3, 4):
                    B = random_table(l, rng.choice((.2, .5, .8, 1)))
                    b = laws(B)
                    P = direct(A, B)
                    c = laws(P)
                    if len(P) <= 24:
                        brute(P, c)
                    for x, y, z in zip(a, b, c):
                        assert tuple(u*v for u, v in zip(x, y)) == z
                        stats["axis products"] += 1
                    stats["products"] += 1


def random_fibres():
    # A book in the order-five first factor and a triangle in the second.
    A, B = random_table(5, 1), random_table(4, 1)

    def books(S, t):
        ans = set()
        for r in S:
            pairs = [(f, g) for f in S for g in S if f[0] == r[0] and g[1] == r[1]
                     and f[2] == g[2] != r[2]]
            for choices in permutations(pairs, t):
                ans.add((r,)+tuple(v for choice in choices for v in choice))
        return ans

    for t in (1, 2, 3):
        F, D = books(A, t), books(B, 1)
        for p in (.59, .87):
            E = {(a, b) for a, b in product(A, B) if rng.random() < p}
            inc = Counter()
            for b in B:
                inc.update(books({a for a in A if (a, b) in E}, t))
            expected = 0
            for f in F:
                Bs = {b for b in B if all((a, b) in E for a in f)}
                assert inc[f] == len(Bs)
                expected += len(books(Bs, 1))
            actual = sum(all((a, b) in E for a, b in product(f, d)) for f, d in product(F, D))
            assert actual == expected
            stats["book-triangle pairs"] += actual
            stats["book fibres"] += len(F)


if __name__ == "__main__":
    for t in range(1, 7):
        check_trim(t)
    products()
    random_fibres()
    print(dict(stats))
