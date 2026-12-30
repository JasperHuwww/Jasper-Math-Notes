"""Finite integer tests of private-prime isolation and character identities.
No asymptotic or GRH estimate is inferred from sampled primes.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import prod, isqrt
from random import Random


def factors(n):
    v = Counter()
    d = 2
    while d*d <= n:
        while n % d == 0:
            v[d] += 1
            n //= d
        d += 1
    if n > 1:
        v[n] += 1
    return v


def sf(n):
    return not any(v > 1 for v in factors(n).values())


def lawful(rng):
    # Keep one dyadic interval.
    U = list(range(129, 256, 4))
    rng.shuffle(U)
    S = []
    for x in U:
        if sf(2*x) and all(sf(x+y) for y in S):
            S.append(x)
    return sorted(S)


def product_check(S):
    m = len(S)
    plus, minus = Counter(), Counter()
    A = B = 1
    for x, y in combinations(S, 2):
        plus.update(factors(x+y).keys())
        minus.update(factors(y-x).keys())
        A *= x+y
        B *= y-x
    assert A >= B*3**(m*(m-1)//2)
    assert prod(p**n for p, n in plus.items()) == A
    assert B % prod(p**n for p, n in minus.items()) == 0
    for p in set(plus) | set(minus):
        z = Counter(x % p for x in S)
        lhs = 2*(plus[p]-minus[p])
        if p == 2:
            assert lhs == 0
        else:
            assert lhs == sum(z[r]+z[p-r]-(z[r]-z[p-r])**2 for r in range(1, (p+1)//2))
            assert lhs <= m
            assert plus[p] <= minus[p]+m/2
            assert sum(x*x for x in z.values()) == 2*minus[p]+m


def graph(U):
    forbidden = set()
    for x in U:
        forbidden.update(factors(2*x))
    for x, y in combinations(U, 2):
        forbidden.update(factors(abs(x-y)))
    counts = Counter()
    for x, y in combinations(U, 2):
        counts.update(factors(x+y).keys())
    E = {}
    for x, y in combinations(U, 2):
        eligible = {p for p in factors(x+y) if p not in forbidden and counts[p] == 1}
        if eligible:
            p = min(eligible)
            E[x,y] = E[y,x] = p
    return E


def test_graph(U, E):
    rects = stars = 0
    for x, y in E:
        p = E[x,y]
        assert p > 2 and (x+y) % p == 0 and (x+y) % (p*p) != 0
        assert all((u+v) % p for u, v in combinations_with_replacement(U, 2) if {u, v} != {x, y})
        assert all((u-v) % p for u, v in combinations(U, 2))
    for c, d in combinations(U, 2):
        V = [x for x in U if (x,c) in E and (x,d) in E]
        for x, y in combinations(V, 2):
            rects += 1
            w = (x+c)*(x+d)*(y+c)*(y+d)
            assert isqrt(w)**2 != w
            for mask in (1, 2, 3):
                base = ((x+c)*(y+c) if mask & 1 else 1)*((x+d)*(y+d) if mask & 2 else 1)
                for z in (1, x*y, (x-c)*(y-c), (x-c)*(y-c)*(x-d)*(y-d)):
                    n = abs(base*z)
                    assert isqrt(n)**2 != n
                    stars += 1
    return rects, stars


def words(rng):
    for b in range(1, 5):
        Z = tuple(product((-1, 1), repeat=b))
        K = len(Z)
        for _ in range(20):
            q = {s: [rng.randint(0, 5) for z in Z] for s in (-1, 1)}
            for s in q:
                q[s][0] += 1
            for sym in (-1, 1):
                # Exact numerator after clearing the two conditional denominators.
                num = 0
                for s in q:
                    num += sum(p*r for p in q[s] for r in q[s*sym])*sum(q[-s])*sum(q[-s*sym])
                assert num == 2*(sum(q[-1])*sum(q[1]))**2
                assert K == 2**b


if __name__ == "__main__":
    rng = Random(1109285)
    edges = rects = stars = 0
    for _ in range(200):
        S = lawful(rng)
        product_check(S)
        U = rng.sample(S, min(7, len(S)))
        E = graph(U)
        edges += len(E)//2
        a, b = test_graph(U, E)
        rects += a
        stars += b
    words(rng)
    assert min(edges, rects, stars) > 0
    print("200 sets, private edges", edges, "rectangles", rects, "mixed nonsquare tests", stars)
    print("160 abstract opposite-word identities passed")

