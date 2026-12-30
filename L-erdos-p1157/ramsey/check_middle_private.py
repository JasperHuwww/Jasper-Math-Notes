"""Integral checks for middle-private.md and its finite geometry."""
from itertools import product, permutations, combinations, combinations_with_replacement
from fractions import Fraction as F
from collections import Counter
from random import Random
from ternary_masks import line, T, view, finish, bounds

rng = Random(11571083)


def roles():
    n = 0
    for h in (1,7):
        U = (2,4,6)
        for i,j,k in permutations(U):
            S = line(h,i)
            assert S == ((h,i,i^h) if h==1 else (i^h,i,h))
            B = line(j^h,k^h)
            assert B[1] == i
            for u in range(3):
                y = (1-2*u)%3
                p = T.index((u,y,u))
                for x in B:
                    assert finish(x,h,view(B,p,x),u)==p
                n += 1
    assert all(bounds(1<<T.index((u,(1-2*u)%3,u)))[0]==1 for u in range(3))
    print("compatible ternary sail and angle roles",n)


def scalar():
    assert F(4,81) < F(1,20) and F(8,81) < F(1,10)
    # At l colours, a contradiction at m >= 1/sqrt(l) follows if the
    # decreasing branch is already below 1/l there. Clear radicals.
    for r,l in ((3,6),(4,5),(5,4)):
        assert r*r*(l+1)**2 < l*(2*r+3)**2
    assert F(5,12)**2 / 12 < F(1,64)
    print("rational threshold checks passed")


def cyclic(q):
    sets = [set(j for j in range(q) if (s>>j)&1)
            for s in range(1,1<<q) if s&1]
    # The forbidden offset is varied so normalizing all A sets to contain
    # zero is harmless. No assumption of identical A sets is used.
    n = count = 0
    for size in range(1,q//2+1):
        pool = [s for s in sets if len(s)==size]
        for A in combinations_with_replacement(pool,3):
            N = Counter((x+y+z)%q for x,y,z in product(*A))
            best = [0]*q
            for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
                forbidden = {(-v-w)%q for v,w in product(A[j],A[k])}
                if len(forbidden)==q:
                    break
                for z in range(q):
                    d = sum((x+z)%q not in forbidden for x in A[i])
                    assert size*d <= size*size-N[-z%q]
                    best[z] = max(best[z],d)
                    count += 1
            else:
                assert sum(best)<=size*(q-size)
                n += 1
    return n,count


def perturbed(q):
    n = 0
    for _ in range(100):
        A = [rng.sample(range(q),rng.randint(1,q)) for _ in range(3)]
        N = Counter((x+y+z)%q for x,y,z in product(*A))
        for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
            B = set(rng.sample(range(q),rng.randint(1,q)))
            beta = rng.randrange(q)
            H = Counter((v+w)%q for v,w in product(A[j],A[k]))
            S = 0
            for z in range(q):
                X = [x for x in A[i] if (z+x+beta)%q in B]
                L = sum(H[(-z-x)%q] for x in X)
                S += L
                assert N[-z%q] <= L+min(len(A[j]),len(A[k]))*(len(A[i])-len(X))
                n += 1
            assert S==len(A[i])*sum(H[(beta-v)%q] for v in B)
    return n


def subgroup(q,xor):
    op = (lambda a,b:a^b) if xor else (lambda a,b:(a-b)%q)
    n = 0
    for k in range(1,q//2+1):
        if k*12<=5*q:
            continue
        subsets = [(0,*s) for s in combinations(range(1,q),k-1)]
        for Y,Z in combinations_with_replacement(subsets,2):
            # All possible missing-X sets are bounded by the complement.
            if q-len({op(y,z) for y,z in product(Y,Z)}) + k <= 5*q/6:
                continue
            H = {op(y,y1) for y,y1 in product(Y,repeat=2)}
            assert H=={op(z,z1) for z,z1 in product(Z,repeat=2)}
            assert 2*len(H)==q
            n+=1
    return n


def planted():
    n = 0
    for q in range(14,101,2):
        for k in range(5*q//12+1,q//2+1):
            for _ in range(12):
                Y,Z = (rng.sample(range(0,q,2),k) for j in range(2))
                H = {(y-v)%q for y,v in product(Y,repeat=2)}
                assert H == {(z-w)%q for z,w in product(Z,repeat=2)}
                assert 2*len(H)==q
                for d in H:
                    assert 2*len(set(Z) & {(z+d)%q for z in Z})>k
                n += 1
    return n


if __name__=="__main__":
    roles()
    scalar()
    print("exact cyclic packings and pointwise bounds",tuple(map(sum,zip(*(cyclic(q) for q in range(4,10))))))
    print("perturbed convolution entries",sum(perturbed(q) for q in range(2,18)))
    print("planted overlap checks",planted())
    print("small-index coset pairs",sum(subgroup(q,False) for q in range(5,13))+subgroup(8,True))
