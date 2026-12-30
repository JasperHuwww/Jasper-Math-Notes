"""Integer and rational checks of isotropic-steps.md. Tiny spaces only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations

p = 3
stats = Counter()


def points(m):
    return list(product(range(p), repeat=m))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % p


def combo(coefficients, vectors):
    return tuple(dot(coefficients, t) for t in zip(*vectors))


def span(vectors):
    return frozenset(combo(c, vectors) for c in points(len(vectors)))


def wedge(x, y):
    return tuple((x[i]*y[j]-x[j]*y[i]) % p for i, j in combinations(range(len(x)), 2))


def subspaces(m, r):
    # Unique row-reduced representation by pivots and free entries.
    for pivots in combinations(range(m), r):
        free = [(i, j) for i in range(r) for j in range(pivots[i]+1, m) if j not in pivots]
        for values in product(range(p), repeat=len(free)):
            a = [[int(j == pivots[i]) for j in range(m)] for i in range(r)]
            for (i, j), v in zip(free, values):
                a[i][j] = v
            yield tuple(map(tuple, a))


def variance_test(m, t):
    V = points(m)
    first = (1,)+(0,)*(m-1)
    spaces = [(span(z), [wedge(x, y) for x, y in combinations(z, 2)])
              for z in subspaces(m, t)]
    k = 1
    rho = Q(1, p**(t*(t-1)//2))
    forms = points(m*(m-1)//2)
    for d in (0, 1):
        chosen = [(s, w) for s, w in spaces if d == 0 or first in s]
        size = len(chosen)
        cnt = Counter()
        for s, w in chosen:
            for a, b in chosen:
                j = {p**i:i for i in range(m+1)}[len(s & a)]
                cnt[j] += 1
        exact = sum(Q(num, size**2)*(p**(k*j*(j-1)//2)-1) for j, num in cnt.items())
        sums = 0
        for form in forms:
            hits = sum(all(dot(z, form) == 0 for z in w) for _, w in chosen)
            sums += (Q(hits, size)/rho-1)**2
            stats['fraction_tests'] += 1
        assert sums/len(forms) == exact
        for j in range(max(d, 1), t+1):
            # For p=3, C_p ≤ 2 by the product lower bound 1-sum p^{-i}.
            frac = Q(sum(num for i, num in cnt.items() if i >= j), size**2)
            assert frac <= 4*Q(p)**(-(j-d)*(m-2*t+j))
        stats['ordered_pairs'] += size**2
    # Compare mass on points from subspaces to weighted first-vector counts.
    for form in forms[::7]:
        chosen = [s for s, w in spaces if all(dot(z, form) == 0 for z in w)]
        if not chosen:
            continue
        occ = Counter(x for s in chosen for x in s)
        denom = sum(first in s for s, w in spaces)
        probs = [Q(occ[x], denom) for x in V[1:]]
        err = sum(abs(a/rho-1) for a in probs)/(len(V)-1)
        tv = sum(abs(Q(occ[x], len(chosen)*p**t)-Q(1, p**m)) for x in V)/2
        if err < 1:
            assert tv <= Q(1, p**t)-Q(1, p**m)+err/(1-err)
        stats['point_laws'] += 1


def greedy(m, rank):
    # One symplectic form on the first rank coordinates and zero on the rest.
    V = points(m)
    def row(x):
        return tuple(((-x[i+1] if i % 2 == 0 else x[i-1]) % p if i < rank else 0)
                     for i in range(m))
    rows = {x:row(x) for x in V}
    zero = V[0]
    sigma = Q(p-1, p**rank)
    bad1 = sum(rows[x] == zero for x in V)
    good = []
    for x in V:
        if rows[x] == zero:
            continue
        line = span([rows[x]])
        w = [y for y in V if not dot(rows[x], y)]
        assert len(w) == p**(m-1)
        admissible = [y for y in w if rows[y] not in line]
        assert Q(len(w)-len(admissible), len(w)) <= sigma*p**2
        good.extend((x, y) for y in admissible)
        stats['prefixes'] += 1
    failure = 1-Q(len(good), len(V)*p**(m-1))
    assert Q(bad1, len(V)) <= sigma
    assert failure <= sigma*(1+p**2)
    if not good:
        return
    hist = Counter(x for x, y in good)
    for c in points(2)[1:]:
        assert Counter(combo(c, (x, y)) for x, y in good) == hist
        stats['coefficient_tests'] += 1
    first_tv = sum(abs(Q(hist[x], len(good))-Q(1, len(V))) for x in V)/2
    assert first_tv <= failure
    stats['admissible'] += len(good)


if __name__ == '__main__':
    for m in (3, 4):
        for t in range(2, m):
            variance_test(m, t)
    for m, r in [(3, 2), (4, 4), (5, 4), (6, 6)]:
        greedy(m, r)
    for k in range(6, 310):
        m = k*k
        for d in (0, 1):
            t = 2*k-3-d
            exponents = [-(j-d)*(m-2*t+j)+k*j*(j-1)//2 for j in range(2, t+1)]
            assert exponents[-1] == (-4*(t-1) if d else -3*t)
            assert max(exponents) == max(exponents[0], exponents[-1]) < 0
            stats['exponents'] += len(exponents)
    print(dict(stats))
