"""Exact finite bookkeeping for rotated-arms.md, including failures."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157680)
counts = Counter()


def board(n, P):
    M = {(i, t): b for (i, b), t in P.items()}
    assert len(M) == len(P) == len(set((b, t) for (i, b), t in P.items()))

    def g(i, t):
        return 2 * int((i, t) in M) - 1

    def f(i, y):
        return 2 * int((i, y) in P) - 1

    for t in range(n):
        b = {i: M[i, t] for i in range(n) if (i, t) in M}
        E = {(i, j): P[i, b[j]] for i, j in product(b, repeat=2)
             if (i, b[j]) in P}
        test = {(j, i): rng.randrange(-8, 9) for i, j in E}
        for j, k in E:
            v = w = full = flip = trans = linear = proj = 0
            cnt = 0
            for i in b:
                if (i, j) not in E:
                    continue
                a = g(k, E[i, j])
                c = g(i, E[j, k])
                u = test[j, i]
                cyc, tr = int((k, i) in E), int((i, k) in E)
                full += u * (a + c)
                flip += u * (a + c) * (cyc + tr - 1)
                trans += u * (a - c) * tr
                linear += u * c
                proj += u * f(i, b[k]) * c
                v += u * (a + c) * cyc
                w += int(a == c) * cyc
                if cyc:
                    d = g(j, E[k, i])
                    assert (a == c) + (a == d) + (c == d) == 1 + 2 * (a == c == d)
                    cnt += 1
            assert v == full + flip - trans - linear - proj
            assert abs(v) <= 16 * w
            counts['arcs'] += 1
            counts['cycles'] += cnt
            counts['nonzero transitive errors'] += int(trans != 0)
            counts['nonzero flip errors'] += int(flip != 0)
    counts['oriented boards'] += 1


def model(n):
    # v_y(i)=a(i XOR y)/scale with column density 1-a(y)/scale.
    # The lift has k=b XOR y. Allow asymmetric laws.
    scale = 12
    a = [0] * n
    for _ in range(3*n):
        i, j = rng.sample(range(n), 2)
        r = rng.randrange(1 + min(scale-a[i], scale+a[j]))
        a[i] += r
        a[j] -= r
    wt = [scale - x for x in a]
    S = scale * sum(map(abs, a))
    H = [sum(wt[y]*abs(a[i ^ y]) for y in range(n)) for i in range(n)]
    d = [sum(wt[y]*a[i ^ y] for y in range(n)) for i in range(n)]
    units = n*scale**2
    assert sum(H) == n*S and sum(d) == 0
    assert 4*sum(x*x for x in H) <= 5*n*S*S
    assert sum(abs(x)*(units-x) for x in d) <= sum(x*x for x in H)
    for i in range(n):
        assert S <= 2*H[i] <= 3*S
        assert abs(S-H[i]) + abs(d[i]) <= S
        assert sum(wt[b]*wt[i ^ b] for b in range(n)) == units-d[i]
    for b, y in product(range(n), repeat=2):
        k = b ^ y
        assert d[k] == -sum(a[x ^ b]*a[x ^ y] for x in range(n))
        assert H[k] == S-sum(a[x ^ b]*abs(a[x ^ y]) for x in range(n))
        assert 2*S-H[k] == sum((scale+a[x ^ b])*abs(a[x ^ y]) for x in range(n))
        counts['lifted identities'] += 1
    counts['models'] += 1
    counts['varying H'] += int(min(H) != max(H))


if __name__ == '__main__':
    for n in range(4, 17):
        for _ in range(6):
            perm = rng.sample(range(n), n)
            P = {(i, b): perm[(i+b) % n] for i, b in product(range(n), repeat=2)
                 if rng.randrange(10) < 6}
            board(n, P)
            board(n, {(t, b): i for (i, b), t in P.items()})
    for n in (2, 4, 8, 16, 32):
        for _ in range(100):
            model(n)
    for _ in range(20000):
        s, t, u, v = (rng.randrange(101) for _ in range(4))
        d = rng.randrange(-100, 101)
        p = max(0, 2*s-u+v+abs(d)-100)
        q = max(0, 2*t-v+u+abs(d)-100)
        assert 2*(100-abs(d))*max(0, s+t+abs(d)-100) <= (100-d)*p+(100+d)*q
        counts['opposite tilt sums'] += 1
    print(counts)

