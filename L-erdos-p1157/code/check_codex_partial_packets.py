"""Exact finite identities for partial-packets.md, including the unordered correction."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157410)
stats = Counter()


def random_board(n):
    X = range(n)
    r, c, s = (rng.sample(X, n) for _ in range(3))
    F = [dict() for _ in X]
    rates = [rng.random() for _ in X]
    for i, j in product(X, repeat=2):
        b = s[(r[i]+c[j]) % n]
        if rng.random() < rates[b]:
            F[b][i] = j
    return F


def trial(n):
    X = range(n)
    M = random_board(n)
    degree = [len(t) for t in M]
    size = sum(degree)
    if not size:
        return
    f, v = ([[rng.choice([-1, 0, 1]) for _ in X] for _ in X] for _ in range(2))
    A = {(i, I): [f[i][j]*f[I][j] for j in X] for i, I in product(X, repeat=2)}
    B = {(l, L): [v[y][l]*v[y][L] for y in X] for l, L in product(X, repeat=2)}
    bound = min(sum(sum(row)**2 for row in a.values()) for a in (A, B))

    for s, H in enumerate(M):
        raw = centred = base = 0
        for i, I in product(H, repeat=2):
            a = A[i, I]
            b = B[H[i], H[I]]
            x = [sum(a[j]*b[y] for y, j in T.items()) for T in M]
            r = [sum(a[j] for j in T.values()) for T in M]
            q = [sum(b[y] for y in T) for T in M]
            av = sum(x)
            base += av**2
            raw += x[s]**2
            centred += (x[s]*size-degree[s]*av)**2
            assert sum(x[t]*size-degree[t]*av for t in X) == 0
            stats['defined first moves'] += 1
            if i == I:
                stats['first repeats'] += 1
            for t, T in enumerate(M):
                both = sum((a[j]+a[J])*(b[y]+b[Y])
                           for y, j in T.items() for Y, J in T.items())
                extra = r[t]*q[t]
                assert both == 2*(degree[t]*x[t]+extra)
                distinct = sum((a[T[y]]+a[T[Y]])*(b[y]+b[Y])
                               for y, Y in product(T, repeat=2) if y < Y)
                assert 2*distinct+4*x[t] == both
                assert (degree[t]*x[t])**2 <= degree[t]**4
                # Centre a_t, b_t before invoking the two contractions.
                R, Q = sum(r), sum(q)
                assert (n*r[t]-R)*(n*q[t]-Q) + R*n*q[t] + Q*n*r[t] - R*Q == n*n*extra
                assert ((n*degree[t]-size)*(n*r[t]-R)
                        + (n*degree[t]-size)*R + size*n*r[t] == n*n*degree[t]*r[t])
                stats['symmetrizations'] += 1
                if extra != degree[t]*x[t]:
                    stats['nonzero corrections'] += 1
        assert base <= n*n*bound
        assert (size**2*raw-centred-degree[s]**2*base)**2 <= 4*centred*degree[s]**2*base
        stats['matching squares'] += 1

    # A product test on the first move and the cost of the degree fluctuation.
    weight = [rng.choice([-1, 1]) for _ in X]
    test = [sum(weight[i]*weight[I]*weight[H[i]]*weight[H[I]]
                for i, I in product(H, repeat=2)) for H in M]
    centred = [n*t-sum(test) for t in test]
    diff = [n*t-size for t in degree]
    assert sum(a*b for a, b in zip(centred, diff))**2 <= (
        sum(x*x for x in centred)*sum(x*x for x in diff))
    stats['boards'] += 1


if __name__ == '__main__':
    for n in range(2, 10):
        for _ in range(20):
            trial(n)
    print(dict(stats))
