"""Finite checks for five-palette.md. Integer checks and illustrative floating output."""
from itertools import combinations, product
from math import comb, log, sqrt
from collections import Counter
from check_cyclic_subsquares import binary
from check_prism_chart import direct


def mask_test(t, m, d):
    n = len(t)
    def mask(x, y):
        return tuple(j for j in range(d) if x//m**j % m != y//m**j % m)
    cells = Counter()
    pasches = Counter()
    for x, y in product(range(n), repeat=2):
        k = len(mask(x, y))
        cells[x, k] += 1
        assert mask(x, y) == mask(y, t[x][y])
        for u in range(n):
            v = t[x][t[u][y]]
            if t[u][v] == t[x][y]:
                assert len({mask(a, b) for a in (x, u) for b in (y, v)}) == 1
                pasches[x, k] += 1
    for x, k in product(range(n), range(d+1)):
        assert cells[x, k] == comb(d, k)*(m-1)**k
        assert pasches[x, k] == cells[x, k]*(m-2)**k
    print(m, d, "mask and rooted multiplicities OK")


def finite_minimax(m, d, r):
    # F and G based on integer shell weights in the monotone middle.
    f = [comb(d, k)*(m-1)**k for k in range(d+1)]
    g = [a*(m-2)**k for k, a in enumerate(f)]
    left, right = (max(range(d+1), key=w.__getitem__) for w in (f, g))
    keys = list(range(left, right+1))
    # Duplicate endpoints in the interval game. The colouring lower bound
    # instead uses a fine real mesh in the limit, or the shifted shells.
    upper = min(max(f[i]*g[j] for i, j in zip((left,)+cuts, cuts+(right,)))
                for cuts in combinations(keys[1:-1], r-1))
    lower = max(min(f[i]*g[j] for i, j in zip(cuts, cuts[1:]))
                for cuts in combinations(keys, r+1))
    assert upper >= lower
    diagonal = max(f[i]*g[i] for i in keys)
    finest = min(max(f[i]*g[j] for i in keys for j in keys if c[i-left]==c[j-left])
                 for c in product(range(r), repeat=len(keys)))
    via_cuts = min(max(f[i]*g[j] for i, j in zip((left,)+tuple(k+1 for k in cuts),
                                                  cuts+(right,)))
                   for cuts in combinations(keys[:-1], r-1))
    assert finest == via_cuts == max(lower, diagonal) <= upper
    print(m, d, r, "exhaustive shell game OK", len(keys))


def parameters(m, r):
    t = m-1
    z = m-2
    a, b = t/(1+t), t*z/(1+t*z)
    def f(x):
        return -x*log(x)-(1-x)*log(1-x)+x*log(t)
    def g(x):
        return f(x)+x*log(z)
    def fp(x):
        return log(t*(1-x)/x)
    def gp(x):
        return fp(x)+log(z)
    def greedy(beta):
        x = [a]
        for _ in range(r):
            target = beta-f(x[-1])
            lo, hi = a, b
            if target >= g(b):
                x.append(b)
                continue
            for _ in range(60):
                mid = (lo+hi)/2
                if g(mid) <= target:
                    lo = mid
                else:
                    hi = mid
            x.append(lo)
        return x
    lo, hi = 2*log(1+t*sqrt(z)), f(a)+g(b)
    for _ in range(60):
        mid = (lo+hi)/2
        if greedy(mid)[-1] == b:
            hi = mid
        else:
            lo = mid
    beta = hi
    x = greedy(beta)
    assert x[-1] == b and all(u < v for u, v in zip(x, x[1:]))
    assert max(abs(f(u)+g(v)-beta) for u, v in zip(x, x[1:])) < 2e-12
    theta = [(int(i>0)+int(i+1<r))/2 for i in range(r)]
    lam = [1.]
    for u in x[1:-1]:
        lam.append(lam[-1]*gp(u)/(-fp(u)))
    gamma = sum(l*w for l, w in zip(lam, theta))/sum(lam)
    shift = [0.]
    for i in range(r-1):
        shift.append((theta[i]-gamma-fp(x[i])*shift[i])/gp(x[i+1]))
    shift.append(0.)
    assert all(abs(fp(x[i])*shift[i]+gp(x[i+1])*shift[i+1]-theta[i]+gamma)
               < 2e-11 for i in range(r))
    print("order", m, "palette", r, "power", 1+beta/log(m), "gamma", gamma,
          "cuts", [round(w, 6) for w in x],
          "shifts", [round(w, 6) for w in shift])


if __name__ == "__main__":
    for m in (7, 15, 31):
        mask_test(binary(m), m, 1)
    mask_test(direct(binary(7), binary(7)), 7, 2)
    for r in range(1, 5):
        finite_minimax(7, 48, r)
    for r in (1, 2, 3, 4, 5, 8):
        parameters(7, r)
    print("limiting exponent", 1+2*log(1+6*sqrt(5))/log(7))
