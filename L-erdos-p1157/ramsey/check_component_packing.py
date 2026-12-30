"""Finite accounting for component packing and one-way reverse masks."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157263)
count = Counter()


def injections(n):
    for p in product(range(-1, n), repeat=n):
        if len(set(p) - {-1}) == n-p.count(-1):
            yield p


def check_pair(n, p, q):
    # p and q are matchings of distinct labels. Keep all flip defects.
    R = range(n)
    A = {x for x in R if p[x] >= 0}
    C = {x for x in R if q[x] >= 0}
    B = {p[x] for x in A}
    D = {q[x] for x in C}
    pi = {p[x]: x for x in A}
    qi = {q[x]: x for x in C}
    row = {x for x in A & C if (p[x] in D) == (q[x] in B)}
    sym = {z for z in B & D if (pi[z] in C) == (qi[z] in A)}
    u = {x: 1 if (x in C) == (p[x] in D) else -1 for x in A}
    v = {x: 1 if (x in A) == (q[x] in B) else -1 for x in C}
    for values in product((-1, 1), repeat=len(A)):
        c = dict(zip(sorted(A), values))
        N = {x for x in A if c[x] < 0}
        T = {p[x] for x in N}
        P = A - N
        L = B - T
        e = {x for x in A if u[x] != c[x]}
        er = {x for x in A & C if (q[x] in B) != (x in N)}
        ez = {z for z in B & D if (qi[z] in A) != (z in T)}
        assert er == ((e & C) ^ row)
        assert ez == (({p[x] for x in e} & D) ^ sym)
        bad = {x for x in C if (x in N) != (q[x] in T)}
        assert bad <= (er | {qi[z] for z in ez})
        assert len(bad) <= 2*len(e)+len(row)+len(sym)
        count['reverse_masks'] += 1
        if not (e or row or sym):
            assert all((x not in P or q[x] not in B) and
                       (q[x] not in L or x not in A) and
                       (q[x] in T) == (x in N) and
                       (v[x] == 1) == (x not in P and q[x] not in L)
                       for x in C)
            count['exact_masks'] += 1
            if N and P and (N & C):
                count['mixed_exact_masks'] += 1
    # Finite identity on arbitrary fixed row sets. Keep the two marginal errors.
    for mask in range(1 << n):
        U = {x for x in R if mask >> x & 1}
        w = sum(u[x] == 1 for x in A & U)
        t = sum(v[x] == 1 for x in C & U)
        j = len(A & C & U)
        a = len(A & U)-j-sum(p[x] in D for x in A & U)
        b = len(C & U)-j-sum(q[x] in B for x in C & U)
        assert abs(w+t-2*j-a-b) <= 2*len(row & U)
        for s in (-1, 1):
            fwd = sum(u[x] != -s for x in A & U)
            rev = sum(v[x] != s for x in C & U)
            assert 2*abs(fwd-rev) <= (abs(2*(w+t)-len(U))
                +abs(2*len(A & U)-len(U))+abs(2*len(C & U)-len(U)))
        count['restricted_reversals'] += 1


def check_masks(n):
    P = list(injections(n))
    if n <= 3:
        pairs = product(P, repeat=2)
    else:
        pairs = ((rng.choice(P), rng.choice(P)) for _ in range(4000))
    for p, q in pairs:
        if all(a != b or a < 0 for a,b in zip(p,q)):
            check_pair(n, p, q)


def check_balance():
    # Entrywise active-to-inactive completion with arbitrary reference signs.
    for n in range(1, 9):
        for f,b in product(product((-1,1), repeat=n), repeat=2):
            active = sum(x == 1 and y < 0 for x,y in zip(f,b))
            bad = sum(x != y for x,y in zip(f,b))
            assert 2*bad == 4*active+sum(b)-sum(f)
            assert 2*bad <= 4*active+abs(sum(b))+abs(sum(f))
            count['balance_tests'] += 1


def check_growth():
    # Arbitrary nonnegative step kernels from a thinned cyclic Latin table.
    for n in range(3,10):
        R = range(n)
        for _ in range(50):
            p, q = (list(rng.randrange(9) for x in R) for _ in range(2))
            L = [[(z-x) % n if rng.randrange(3) else -1 for z in R] for x in R]
            def gram(w):
                J = [[w[i] if i >= 0 else 0 for i in row] for row in L]
                return [[sum(a*b for a,b in zip(s,t)) for t in J] for s in J]
            T, T1 = gram(p), gram(q)
            assert sum(abs(a-b) for X,Y in zip(T,T1) for a,b in zip(X,Y)) <= (
                16*n*n*sum(abs(a-b) for a,b in zip(p,q)))
            count['two_step_bounds'] += 1
            for mask in range(1, 2**n-1):
                X = [x for x in R if mask >> x & 1]
                Y = [y for y in R if y not in X]
                rec = [sum(T[x][y] for x in X) for y in Y]
                tot = sum(rec)
                if tot > 0:
                    gain = sum(2*n*v >= tot for v in rec)
                    # T has denominator 64*n. Crossing has denominator 64*n^3.
                    assert 128*n*n*gain >= tot
                    count['gains'] += 1


if __name__ == '__main__':
    for n in range(1,5):
        check_masks(n)
    check_balance()
    check_growth()
    print(dict(count))
