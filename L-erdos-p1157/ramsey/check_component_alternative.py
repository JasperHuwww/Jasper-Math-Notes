"""Exact controls for component-alternative. No input tables or solvers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement,product

stats=Counter()


def colour_cost():
    # A two-half colouring versus any comparison map on the same labels.
    for n in (2,4,6,8):
        for h0,h1 in product(range(2),repeat=2):
            x=[h0]*(n//2)+[h1]*(n//2)
            for y in product(range(3),repeat=n):
                error=sum(i!=j for i,j in zip(x,y))
                for i in set(x):
                    assert sum(i!=j for j in y)<=n//2+error
                    stats['colour costs']+=1
    # Without the common-half partition the 1/2 bound can fail.
    assert sum(i!=0 for i in range(3))>Q(3,2)


def rank_one_rows():
    # Symmetric weighted graphs with loops. Include repeated types.
    n=4
    ij=list(combinations_with_replacement(range(n),2))
    triples=list(product(range(n),repeat=3))
    for labels in product(range(3),repeat=len(ij)):
        A=[[0]*n for _ in range(n)]
        for (i,j),h in zip(ij,labels):
            A[i][j]=A[j][i]=h
        stats['symmetric tables']+=1
        if not all(A[i][j]*A[i][k]==A[i][j]*A[j][k]==A[i][k]*A[j][k]
                   for i,j,k in triples):
            continue
        stats['product laws']+=1
        for i,j in ij:
            if A[i][j]:
                assert A[i]==A[j]
        degrees=set(map(sum,A))-{0}
        if len(degrees)!=1 or min(degrees)<=n:
            continue
        stats['above half']+=1
        Y={i for i in range(n) if any(A[i])}
        assert len(Y)*2>n
        assert {A[i][j] for i,j in product(Y,repeat=2)}=={2}


def support_arithmetic():
    # Ordered edge price of nonfull retained components.
    for m in range(2,6):
        for angles in range(m-1,min(9,m*(m-1)//2)+1):
            assert 2*angles+m>=Q(23,9)*angles
            stats['defect rates']+=1
    for v in range(2,200):
        for u in range(1,v):
            d=Q(u,v)
            if Q(1,8)<d<=Q(4,25):
                assert 4*d>Q(1,2) and 0<1-6*d<2*d
                stats['interval points']+=1
    # A quarter square and a scaled tripartite block meet degree and codegree at 1/7.
    H=[[Q(1,4) if max(i,j)<4 else Q(1,2) if min(i,j)>=4 and i!=j else Q(0)
        for i in range(7)] for j in range(7)]
    for i in range(7):
        assert sum(H[i])==1
        for j in range(7):
            if H[i][j]:
                assert sum(x*y for x,y in zip(H[i],H[j]))==Q(1,4)
                stats['quarter boundary entries']+=1
    # Two quarter squares persist at the level of the anchor equations at 1/8.
    assert 2*4*Q(1,8)==1


if __name__=='__main__':
    assert __debug__
    colour_cost()
    rank_one_rows()
    support_arithmetic()
    print(dict(stats))
