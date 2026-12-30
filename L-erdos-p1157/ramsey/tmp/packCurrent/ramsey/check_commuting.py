"""Finite sanity checks for additive labels, not a check of density Hales-Jewett."""
from itertools import product, combinations
from math import isqrt
from random import Random
from collections import Counter


def check_group(moduli, rng, stats):
    X = list(product(*(range(n) for n in moduli)))
    zero = X[0]

    def add(x, y):
        return tuple((a+b) % m for a,b,m in zip(x,y,moduli))

    def summed(A):
        return {add(x,y) for x in A for y in A}

    def small(t, directions):
        A = [zero]
        while len(A) < t:
            assert summed(A) == set(A)
            e = next(v for v in directions if v not in A)
            Z = A.copy()
            shift = zero
            while len(Z) < t:
                shift = add(shift,e)
                T = [add(x,shift) for x in A]
                if set(T).intersection(Z):
                    assert len(Z) >= 2*len(A) and set(T) == set(A)
                    assert shift in A
                    stats['nonzero wrap' if shift!=zero else 'zero wrap'] += 1
                    break
                Z.extend(T)
            A = Z[:t]
        assert len(set(A)) == t and A[:2] == [zero,directions[0]]
        for j in range(1,t+1):
            assert len(summed(A[:j])) <= 2*j-1
            stats['prefix'] += 1

    for t in range(2,min(len(X),18)):
        for _ in range(7):
            small(t,rng.sample(X[1:],t))
    if moduli == (8,):
        small(7,[(4,),(2,),(1,),(3,),(5,),(6,),(7,)])

    for x,y in combinations(X,2):
        cells = {(x,x),(x,y),(y,x),(y,y)}
        u = tuple((2*b-a)%m for a,b,m in zip(x,y,moduli))
        if x == u:
            u = next(v for v in X if v not in (x,y))
            stats['intercalate'] += 1
        else:
            assert add(u,x) == add(y,y)
            stats['ordinary'] += 1
        cells.add((u,x))
        span = sum(len(set(p)) for p in zip(*cells)) + len({add(*p) for p in cells})
        assert len(cells)==5 and span<=8


def main():
    stats = Counter()
    rng = Random(115712132)
    for mods in [(n,) for n in range(3,43)] + [(2,)*j for j in range(2,7)] + [
            (3,3),(3,3,3),(4,2),(4,3),(4,4),(2,3,5),(2,4,8),(3,9)]:
        check_group(mods,rng,stats)
    assert min(stats[k] for k in ('nonzero wrap','zero wrap','intercalate','ordinary'))>0
    for k in range(4,501):
        q = (k+6)//4
        if k != 5:
            b = 1 if k==4 else 3 if k<=9 else k//2
            a = k-2*b
            assert 0<=a<=q and 2*q+b+a<=k+3
            if q>=3:
                assert q<=b<=q*(q-1)//2
            else:
                assert b==1
            stats['patterns'] += 1
        l = (k+4-4*(1+isqrt(k-1)))//3
        if l>=0:
            h = k-l
            assert h>=2 and 4*(1+isqrt(h-1))-1+3*l<=k+3
            stats['padding'] += 1
    print(dict(stats))


if __name__ == '__main__':
    main()
