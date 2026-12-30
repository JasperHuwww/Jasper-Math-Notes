"""Finite calculations for sparse-pencils.md and the augmented affine flags."""
from collections import Counter
from itertools import product, combinations
from functools import reduce
from operator import xor
from random import Random
from check_heavy_transversals import reduced_coordinates


def walsh():
    n = 0
    for degree,poly in [(1,3),(2,7),(3,11),(4,19)]:
        q = 1 << degree
        def mul(x,y):
            z = 0
            while y:
                if y&1:
                    z ^= x
                x <<= 1
                if x >= q:
                    x ^= poly
                y >>= 1
            return z
        S = [u + v*q + mul(u,v)*q*q for u,v in product(range(q),repeat=2)]
        for t in range(1,q**3):
            s = sum((-1)**bin(t&x).count("1") for x in S)
            assert abs(s) == (0 if t < q*q else q)
            n += 1
    print("nontrivial binary characters",n)


def shifted(x, L):
    return reduce(xor,(l for j,l in enumerate(L) if x>>j & 1),0)


def tables():
    n = m = 0
    V = range(1,8)
    F = list(product(range(8),range(8),range(8),range(2),range(2)))
    noise = lambda u,v: u+2*v+4*u*v
    def read(x,a):
        return shifted(x,a[:3]) ^ noise(*a[3:])
    def recode(x,a):
        pivot = (x & -x).bit_length()-1
        return (read(x,a),)+a[:pivot]+a[pivot+1:]
    tables = {}
    for x in V:
        inv = {recode(x,a):a for a in F}
        assert len(inv)==len(F)
        tables[x]=inv
    for x,y in combinations(V,2):
        law = Counter((read(x,a),read(y,a),read(x^y,a)) for a in F)
        assert len(law)==8*8*4 and set(law.values())=={8}
        for A,B,C in law:
            assert A^B^C in [0,1,2,7]
            n += 1
    rng = Random(11571095)
    def finish(i,j,k,a,b):
        return tables[k][tuple(x^y for x,y in zip(recode(i,a),recode(j,b)))]
    for i,j,k in product(V,repeat=3):
        for _ in range(12):
            a,b = rng.choices(F,k=2)
            c = finish(i,j,k,a,b)
            assert read(i,a)^read(j,b)^read(k,c)==0
            assert finish(j,k,i,b,c)==a and finish(i,k,j,a,c)==b
            m += 1
    print("pencil atoms",n,"Latin recoveries",m)


def affine(n=11):
    # The first bit tags the affine coset. Reduce only the other bits.
    count = 0
    for p in (1,2,3):
        h = [2 if p==1 else 1]+[1+(1<<j) for j in range(2,n)]
        for k in range(1,len(h)+1):
            flags = set()
            for u in combinations(h,k):
                pts=[p]+list(u)
                a,*vs = [2*y+(x&1) for x,y in zip(pts,reduced_coordinates(pts))]
                flags.add((a,tuple(sorted(tuple(sorted((v,a^v))) for v in vs))))
                count += 1
            assert len(flags)==1
    print("augmented affine flags",count)


if __name__=="__main__":
    walsh()
    tables()
    affine()
