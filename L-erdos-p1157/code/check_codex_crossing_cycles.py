"""Exact local checks for the four roles, packing, and composition."""
from collections import Counter
from itertools import permutations, product, combinations
from fractions import Fraction
from random import Random

stats = Counter()
rng = Random(197463)


def full(n):
    return {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)}


def cycle(k):
    return tuple((i, (i+1) % k) for i in range(k))


def copies(n, k, J):
    M = [[(s-x) % n for x in range(n)] for s in range(n)]
    for s, m in enumerate(M):
        for X in permutations(range(n), k):
            Y = [m[x] for x in X]
            e = tuple((0, x, y) for x, y in zip(X, Y))
            e += tuple((1, X[i], Y[j]) for i, j in J)
            e += tuple((2, X[j], Y[i]) for i, j in J)
            yield e


def pair_bounds(n, k, J):
    d = k + 2*len(J)
    joint = Counter()
    loads = Counter()
    for e in copies(n, k, J):
        assert len({(x,y) for _,x,y in e}) == d
        loads.update(e)
        joint.update(tuple(sorted((e[i], e[j]))) for i,j in combinations(range(d), 2))
        stats["oriented stars"] += 1
    assert max(joint.values()) <= d*(d-1)*n**(k-2)
    stats["joint loads"] += len(joint)
    if k == 3 and J == cycle(3):
        assert len(loads) == 3*n*n
        assert set(loads.values()) == {3*(n-1)*(n-2)}
        stats["unit fractional loads"] += len(loads)


def four_roles(n):
    paired = Counter()
    for e in copies(n, 2, ((0,1),)):
        arm, other, source, target = e
        t = [source[1:], arm[1:], other[1:], target[1:]]
        for i,j in combinations(range(4), 2):
            paired[i,j,t[i],t[j]] += 1
        stats["four-role records"] += 1
    assert max(paired.values()) == 1


def price():
    # Use integer units of 1/100 for b,c and price bins of width .04.
    for _ in range(50000):
        a,b,c,q,b1,c1,b2,c2 = [rng.randrange(101) for _ in range(8)]
        if (b1//4,c1//4) != (b2//4,c2//4):
            continue
        if b//4+c//4 < b1//4+c1//4:
            continue
        assert max(0, 100-a-b1-c2-q) >= max(0, 100-a-b-c)-8-q
        stats["arm price inequalities"] += 1
    assert stats["arm price inequalities"]


def relabel(E, walks, holes):
    A, B, old = {}, {}, {}
    for s, X in walks:
        M = {x:y for (x,y),t in E.items() if t == s}
        for i,x in enumerate(X):
            u = X[(i+1) % 3]
            y, v = M[x], M[u]
            assert (x, v) in E and (x,v) not in A and (u,y) not in B
            assert not holes or (u,y) not in E
            assert (x,y) not in old
            old[x,y] = s
            A[x,v] = B[u,y] = s
    def slots(T):
        a = {(s,x):y for (x,y),s in T.items()}
        b = {(s,y):x for (x,y),s in T.items()}
        assert len(a) == len(b) == len(T)
        return a,b
    ao, bo = slots(old)
    a, ia = slots(A)
    b, ib = slots(B)
    assert a.keys() == b.keys() == ao.keys()
    assert ia.keys() == ib.keys() == bo.keys()
    for (s,x),y in ao.items():
        assert a[s,ib[s,a[s,x]]] == b[s,ia[s,b[s,x]]] == y
        assert a[s,x] != b[s,x] and b[s,x] != y and a[s,x] != y
        stats["recovered triples"] += 1


def survival():
    # Compare local survival probabilities by exact enumeration.
    # Include two distinct hyperedges sharing more than one vertex.
    E = [(0,1,2), (0,1,3), (0,4,5), (2,3,4), (0,3,4)]
    p = [Fraction(i+1, 200) for i in range(len(E))]
    q = Fraction(9,10)
    coins = {}
    for v in range(6):
        a = q
        for e,t in zip(E,p):
            if v in e:
                a /= 1-t
        assert a <= 1
        coins[v] = a
    for bits in range(64):
        S = {v for v in range(6) if bits >> v & 1}
        exact = 0
        for z in product((False,True),repeat=len(E)):
            if any(on and S.intersection(e) for on,e in zip(z,E)):
                continue
            mass = Fraction(1)
            for on,t in zip(z,p):
                mass *= t if on else 1-t
            exact += mass
        for v in S:
            exact *= coins[v]
        test = q**len(S)
        for e,t in zip(E,p):
            test *= (1-t)**min(0,1-len(S.intersection(e)))
        assert exact == test
        stats["joint survival laws"] += 1


def binary(d):
    n = 1 << d
    def sign(x,y):
        return (-1)**bin(x & y).count("1")
    assert sum(sign(x,y) for x,y in product(range(n),repeat=2)) == n
    assert sum(sum(sign(x,y)*sign(u,y) for y in range(n))**2
               for x,u in product(range(n),repeat=2)) == n**3
    for x,y,s in product(range(n),repeat=3):
        assert sign(x,y)*sign(s^y,s^x) == sign(x,s)*sign(y,s)*sign(s,s)
        stats["binary phase tests"] += 1


if __name__ == "__main__":
    for n in range(3,9):
        four_roles(n)
        pair_bounds(n,3,cycle(3))
        if n >= 4:
            pair_bounds(n,4,tuple(combinations(range(4), 2)))
            pair_bounds(n,4,cycle(4))
    for n in (3,6,9,12):
        relabel(full(n), [(s,(x,x+n//3,x+2*n//3))
                          for s in range(n) for x in range(n//3)], False)
    for m in (1,2,3,4):
        E = {(3*i+x,3*j+y): 4*((i+j)%m)+(0 if x == y else x+1)
             for i,j in product(range(m), repeat=2)
             for x in range(3) for y in (x, (x+1) % 3)}
        relabel(E, [(4*s, (3*i, 3*i+1, 3*i+2))
                    for s,i in product(range(m),repeat=2)], True)
    price()
    survival()
    for d in range(1,6):
        binary(d)
    print(dict(stats))
