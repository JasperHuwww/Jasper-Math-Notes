"""Integer verification for a common colouring law on three four-edge shapes."""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod
from fractions import Fraction as Q

basis = [(x,y,x*y) for x,y in product((-1,1), repeat=2)]


def score(a,b,c):
    letters = [basis[i] for i in (a,b,c)]
    low = sum(x*u+y*v-z*w for (x,y,z),(u,v,w) in combinations(letters,2))
    high = 2*sum(x[0]*y[1]*z[2] for x,y,z in permutations(letters))
    return low+high


def mat(i,j,k):
    # The i-th row permutation is left multiplication by the i-th basis quaternion.
    cols = ((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))[i]
    col = next(t for t,x in enumerate(cols) if abs(x)==j+1)
    return (1 if cols[col]>0 else -1)*(-1)**bin(col & k).count("1")


def check():
    T = {p:score(*p) for p in product(range(4),repeat=3)}
    assert Counter(T.values()) == {-1:24,3:24,-9:12,15:4}
    for i,j in product(range(4),repeat=2):
        value=sum(mat(i,y,z)*mat(i,v,w)*mat(j,y,w)*mat(j,v,z)
                  for y,z,v,w in product(range(4),repeat=4))
        assert value==(64 if i==j else -64)
        x,y,z=basis[i]
        a,b,c=basis[j]
        assert sum(T[i,j,k] for k in range(4))==4*(x*a+y*b-z*c)
        assert not sum(T[i,k,l] for k,l in product(range(4),repeat=2))
    cases = {
        "pasch":([(0,1,2),(0,3,4),(1,3,5),(2,4,5)],57),
        "split":([(0,1,2),(0,3,4),(1,3,5),(2,4,6)],-5),
        "sail":([(0,1,2),(0,3,4),(0,5,6),(1,3,5)],-12)
    }
    for name,(pattern,target) in cases.items():
        n=max(max(e) for e in pattern)+1
        even=[]
        for mask in range(1,16):
            if all(sum((mask>>i)&1 for i,e in enumerate(pattern) if v in e)%2==0
                   for v in range(n)):
                even.append(mask)
        assert even==([15] if name=="pasch" else [])
        signed=residual=0
        for labels in product(range(4),repeat=n):
            scores=[T[tuple(labels[i] for i in e)] for e in pattern]
            signed+=prod(scores)
            residual+=prod(20-abs(s) for s in scores)
        assert signed==target*4**n
        adjusted=Q(signed,4**n)
        if name=="pasch":
            assert residual==257912640
            proper = sum(all(len({types[i] for i in e})==3 for e in pattern)
                         for types in product(range(3),repeat=n))
            assert proper==6
            adjusted-=Q(residual,4**n)*Q(proper,3**n)*Q(1,8)
        assert adjusted<=-5
        print(name,n,4**n,signed,residual,adjusted,adjusted/20**4)


if __name__=="__main__":
    check()
