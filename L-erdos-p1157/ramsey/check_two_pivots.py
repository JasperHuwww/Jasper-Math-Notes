"""Checks for two-pivots.md. Ordering, signs, and the final two conditional tests."""
from itertools import product, permutations, combinations
from functools import reduce
from operator import mul
from fractions import Fraction as Q
from check_heavy_transversals import line, reduced_coordinates


def direction(a,b):
    T = line(a,b)
    return 10*(T.index(a)+1)+T.index(b)+1


def suffix():
    comparisons = spokes = 0
    for n in range(4,21):
        p = 1
        L = [(1<<n)-(1<<j) for j in range(1,n)]
        for a,b in permutations(L,2):
            B,D = line(p,a),line(p,b)
            assert B[0]==D[0]==p
            pos = reduced_coordinates([p,a,b])
            h,k = D[1:]
            directions = tuple((direction(x,h),direction(x,k)) for x in B[1:])
            if pos == [1,6,4]:
                assert directions==((32,21),(32,31))
            else:
                assert pos==[1,4,6] and directions==((23,23),(12,13))
            comparisons += 1
        for a in L:
            for x in (a,a^1):
                all_lines = [line(x,b^bit) for b in L if b!=a for bit in (0,1)]
                assert len(set(all_lines))==len(all_lines)
                spokes += len(all_lines)
    print("suffix comparisons",comparisons,"distinct spokes",spokes)


def vector(i):
    return tuple(1 if j in (0,i) else -1 for j in range(4))


def multiply(*vectors):
    return tuple(reduce(mul,row,1) for row in zip(*vectors))


def signed(indices):
    return [tuple(s*x for x in vector(i)) for s in (-1,1) for i in indices]


def signs():
    cases = 0
    families = [set(s) for j in (1,2) for s in combinations((1,2,3),j)]
    palette = {1,2,3}
    for r13,r31,r21,r23 in product(families,repeat=4):
        if r13&r31 or r13&r21 or r23&r31:
            continue
        if len(r13)>1:
            assert r21 == r31 and len(r31)==1
            for y0,y1,z0,z1 in product(signed(r31),signed(r21),signed(r31),signed(r31)):
                assert len(set(multiply(y0,y1)))==len(set(multiply(z0,z1)))==1
                cases += 1
        else:
            for y0,y1,y2 in product(signed(r23),repeat=3):
                y=multiply(y0,y1,y2)
                for z0,z1,z2 in product(signed(r31),signed(r13),signed(r13)):
                    z=multiply(z0,z1,z2)
                    assert sum(multiply(y,z))==0
                    cases += 1
    # Without a common direction on the two external Y tests this fails.
    Y = multiply(vector(1),vector(1),vector(2))
    Z = multiply(vector(2),vector(3),vector(3))
    assert sum(multiply(Y,Z))==4
    print("supported sign products",cases,"wrong-role control",sum(multiply(Y,Z)))


def clause():
    # Test the implication from normalized flags to product disagreement.
    # H is an arbitrary indicator matrix on the already restricted inputs.
    n=0
    for a,b in [(2,2),(2,3),(3,3)]:
        for H in product([0,1],repeat=a*b):
            for A in product([0,1],repeat=a):
                for B in product([0,1],repeat=b):
                    h,x,y=Q(sum(H),a*b),Q(sum(A),a),Q(sum(B),b)
                    e=Q(sum(int(H[i*b+j]!=A[i])+int(H[i*b+j]!=B[j])
                            for i in range(a) for j in range(b)),a*b)
                    assert x+y-2*x*y<=e
                    assert 2*h*(1-h)<=2*e
                    n+=1
    print("conditional indicator matrices",n)


if __name__=="__main__":
    suffix()
    signs()
    clause()
