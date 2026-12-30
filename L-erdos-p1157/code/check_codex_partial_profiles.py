"""Integer checks for partial profiles, common pruning and actions.

These check accounting only, not the discrepancy hypotheses.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(54687)
count = Counter()


def rnd():
    return rng.choice((-1, 1))


def prod(seq):
    res = 1
    for v in seq:
        res *= v
    return res


def inverse(perm):
    return [perm.index(x) for x in range(len(perm))]


def partial(m):
    I = range(m)
    P = [rng.sample(I, m) for _ in range(3)]
    H = []
    for s in I:
        full = [P[0][(P[1][s]+P[2][i]) % m] for i in I]
        domain = rng.sample(I, rng.randrange(m+1))
        H.append({i: full[i] for i in domain})
    return H


def zero_tests():
    for m in (3, 4, 5):
        I = range(m)
        for rep in range(12):
            H = partial(m)
            occupied = {(i, j) for row in H for i, j in row.items()}
            assert len(occupied) == sum(map(len, H))
            for k in (1, 2, 4):
                inputs = list(product(I, repeat=k))
                f, g = ({z: rnd() for z in inputs} for _ in range(2))
                mu = sum(f.values())*sum(g.values())
                for h in H:
                    maps = [h if 2*j < k else {v: u for u, v in h.items()}
                            for j in range(k)]
                    d = len(h)
                    active = {z: f[z]*g[tuple(maps[j][a] for j, a in enumerate(z))]
                              for z in product(*maps)}
                    assert len(active) == d**k
                    direct = d**(8-2*k)*(sum(active.values())*m**(2*k)-d**k*mu)**2
                    double = sum((x*m**(2*k)-mu)*(y*m**(2*k)-mu)
                                 for x, y in product(active.values(), repeat=2))
                    assert direct == d**(8-2*k)*double
                    count["dummy terms"] += len(active)**2
                    count["empty matching"] += int(d == 0)
                    if k != 4:
                        continue
                    for slot in range(k):
                        def splice(z, t):
                            return z[:slot]+(t[slot],)+z[slot+1:]
                        u, v = rng.choice(inputs), rng.choice(inputs)
                        corner = all(z in active for z in (u, v, splice(u, v), splice(v, u)))
                        assert corner == (u in active and v in active)
                        count["partial boxes"] += 1
            r = 4
            A = range(r)
            P = {(i, j): rng.sample(A, r) for i, j in occupied}
            W = {(i, x, j, y): rng.randrange(3)
                 for i, j in occupied for x, y in product(A, repeat=2)}
            total = sum(W[i, x, j, P[i, j][(t-x) % r]] for row in H
                        for i, j in row.items() for t in A for x in A)
            assert total == sum(W.values())
            count["W mass"] += 1


def actions():
    for r in (3, 4, 5):
        A = range(r)
        for _ in range(12):
            # Two unrelated column permutations available at each base letter.
            P = [rng.sample(A, r) for _ in range(2)]
            freq = [rng.randint(1, 4) for _ in P]
            mix = [[sum(f for p, f in zip(P, freq) if p[x] == y) for y in A] for x in A]
            for t in A:
                K = [(x+t) % r for x in A]
                J = inverse(K)
                T = [[p[K[x]] for x in A] for p in P]
                row = [[mix[K[x]][y] for y in A] for x in A]
                for x in A:
                    assert sum(row[x]) == sum(a[x] for a in row) == sum(freq)
                for _ in range(4):
                    src = tuple(rng.choice(A) for _ in range(4))
                    law = Counter()
                    for d in product(range(2), repeat=4):
                        dest = tuple(T[d[i]][src[i]] if i < 2 else inverse(T[d[i]])[src[i]]
                                     for i in range(4))
                        changed = tuple(P[d[i]][K[src[i]]] if i < 2
                                        else J[inverse(P[d[i]])[src[i]]] for i in range(4))
                        assert dest == changed
                        law[dest] += prod(freq[x] for x in d)
                        count["column identifications"] += 1
                    for dest in product(A, repeat=4):
                        expect = prod(row[src[i]][dest[i]] if i < 2 else row[dest[i]][src[i]]
                                      for i in range(4))
                        assert law[dest] == expect
                        count["independent transitions"] += 1
            m = 5
            v = [[rnd() for _ in A] for i in range(m)]
            u = [rnd() for _ in range(m)]
            d = [rng.randrange(2) for _ in u]
            for h in partial(m):
                for x in A:
                    left = sum(sum(u[i]*v[j][P[d[i]][(x+t) % r]] for i, j in h.items())**2
                               for t in A)
                    right = sum(sum(u[i]*v[j][P[d[i]][w]] for i, j in h.items())**2 for w in A)
                    assert left == right
                    count["action row"] += 1


def pruning():
    # A substochastic law with unequal small atoms and trapped mass.
    for _ in range(24):
        D = 10**6
        weights = rng.sample(range(3, 60), 3)
        w = sum(weights)
        weights += [(D-w)//2, D-w-(D-w)//2]
        n = len(weights)
        left = right = (1 << n)-1
        sets = [[j for j in range(n) if (i >> j) & 1] for i in range(1 << n)]
        mu = [Q(sum(weights[j] for j in S), D) for S in sets]
        law = [[Q(weights[i], D) * ((i == j) if i < 3 else
                  (Q(weights[j], D) if j >= 3 else 0)) for j in range(n)] for i in range(n)]
        cost = {(a, b): sum(law[i][j] for i in S for j in T)
                for a, S in enumerate(sets) for b, T in enumerate(sets)}
        eps = max(v-mu[a]*mu[b] for (a, b), v in cost.items())
        t = Q(1, 3)
        while True:
            bad = [(a, b) for (a, b), v in cost.items()
                   if left & a == a and right & b == b and min(mu[a],mu[b]) <= t*t/8
                   and v*v > t*t*mu[a]*mu[b]]
            if not bad:
                break
            a, b = rng.choice(bad)
            left ^= a
            right ^= b
            s = 2-mu[left]-mu[right]
            assert t*t*s/2 <= s*s/4+eps
            assert s <= 4*eps/(t*t)
            count["pruning unions"] += 1
        for (a, b), v in cost.items():
            if left & a == a and right & b == b and min(mu[a], mu[b]) <= t*t/8:
                assert v*v <= t*t*mu[a]*mu[b]
                count["pruned rectangles"] += 1


def rates():
    a, b = Q(1, 36), Q(1, 360)
    assert a/4-2*b == b/2 == 4*Q(1, 2880)
    assert 4*b == Q(1, 90)
    assert Q(1, 40)-Q(1, 200) > 4*b+4*Q(1, 2880)


if __name__ == "__main__":
    zero_tests()
    actions()
    pruning()
    rates()
    print(dict(count))
