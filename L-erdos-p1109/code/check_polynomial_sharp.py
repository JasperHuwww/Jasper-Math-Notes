"""Finite tests of the pair-action and Dickson parts of the local theorem."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product, combinations_with_replacement
from math import gcd, isqrt


def mul(x, y):
    return tuple(x[j] for j in y)


def closure(gens):
    todo = [tuple(range(len(gens[0])))]
    seen = set(todo)
    while todo:
        t = todo.pop()
        for x in gens:
            s = mul(x, t)
            if s not in seen:
                todo.append(s)
                seen.add(s)
    return frozenset(seen)


def check_group(d, group):
    X = range(0, 2*d, 2)
    Y = range(1, 2*d, 2)
    if len({(h[0], h[1]) for h in group}) < d*d:
        return 'more than one orbit'
    H = [h for h in group if h[0] == 0 and h[1] == 1]
    fixed = lambda Z: sum(all(h[i] == i for h in H) for i in Z)
    r = fixed(X)
    assert r == fixed(Y) and d % r == 0
    assert (r == d) == (len(H) == 1)
    counts = lambda h: (sum(h[i] == i for i in X), sum(h[i] == i for i in Y))
    total = F(d * sum(min(counts(h)) for h in group), len(group))
    assert total == sum(F(d, max(counts(h))) for h in H)/len(H)
    if len(H) > 1:
        assert total >= F(144,125)
        return 'half' if r*2 == d else 'small'
    assert d & (d-1) == 0
    for h in group:
        f, k = counts(h)
        if f == 0:
            continue
        if f == d:
            assert mul(h,h) == tuple(range(2*d))
        if f != d:
            assert 2*f <= d
        lengths = set()
        for j in Y:
            n, t = 1, h[j]
            while t != j:
                n += 1
                t = h[t]
            lengths.add(n)
        assert len(lengths) == 1
    return 'regular'


def groups():
    # Build paired actions containing the local group at infinity.
    tested = Counter()
    for d in (2,3,4):
        n = 2*d
        shift = tuple((i+1)%n for i in range(n))
        inv = tuple((i-1)%n for i in range(n))
        base = [mul(shift,shift)]
        base += [tuple((i*u)%n for i in range(n)) for u in range(n) if gcd(n,u)==1]
        distinct = set()
        for x,y in product(permutations(range(0,n,2)),permutations(range(1,n,2))):
            h = tuple(t for xy in zip(x,y) for t in xy)
            G = closure(base+[h,mul(shift,mul(h,inv))])
            if G not in distinct:
                distinct.add(G)
                tested[check_group(d,G)] += 1
    return tested


def half():
    # Pairs of actions built from size-two orbits of (Z/2)^3.
    tests = 0
    low = F(1)
    for size in range(1,5):
        laws = set(tuple(sum(bin(c & h).count("1") & 1 for c in chars)
                         for h in range(8))
                   for chars in combinations_with_replacement(range(1,8),size))
        for a,b in combinations_with_replacement(laws,2):
            reward = sum(F(w,2*size-w) for w in map(min,a,b))/8
            low = min(low,reward)
            assert reward >= F(19,125)
            tests += 1
    return tests,low


def dickson(x,d,a,m):
    v = x%m
    n = 1
    while n < d:
        v = (v*v-2*pow(a,n,m))%m
        n *= 2
    return v


def local():
    tested = 0
    for p in range(3,152,2):
        if any(p%q == 0 for q in range(2,isqrt(p)+1)):
            continue
        for a,d in product([1,2,-1,-3,5],[2,4,8,16,32]):
            if a%p == 0:
                continue
            m = p*p
            field = Counter(dickson(x,d,a,p) for x in range(p))
            lift = Counter(dickson(x,d,a,m) for x in range(m))
            exceptional = {2*pow(a,d//2,p)%p, -2*pow(a,d//2,p)%p}
            reg = sum(min(field[t],field[-t%p]) for t in list(field) if t not in exceptional)
            cost = lift[0] + sum(min(lift[t],lift[-t%m]) for t in range(1,(m+1)//2))
            assert 0 <= 2*cost-p*reg <= 6*d*p
            if p%(2*d) not in (1,2*d-1):
                assert reg == 0
            else:
                assert abs(2*reg-p) <= 8*d
            tested += 1
    return tested


print('distinct generated groups', groups())
print('two-orbit tests and minimum',half())
print('Dickson prime-square tests',local())
