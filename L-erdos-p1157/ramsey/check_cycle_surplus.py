"""Integer checks for the directed cycles and marked-list constants."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def check(A,b,stats):
    n=len(A)
    m=sum(map(sum,A))
    excess=max(0,2*m-b*n*n)
    W=list(zip(*A))
    paths=[[sum(x*y for x,y in zip(row,col)) for col in W] for row in A]
    t=sum(paths[i][j]*A[j][i] for i,j in product(range(n),repeat=2))
    assert n*t>=b*excess**2
    assert t>=3*b*b*m*n-2*b**3*n**3
    for i,j in product(range(n),repeat=2):
        assert paths[i][j]>=b*(sum(A[i])+sum(W[j])-n*b)
    stats["quadratic_equal"]+=int(n*t==b*excess**2 and excess>0)
    stats["linear_equal"]+=int(t==3*b*b*m*n-2*b**3*n**3 and t>0)
    return t


def main():
    stats=Counter()
    for n,b in ((1,1),(2,1),(3,1),(4,1),(2,2),(3,2)):
        for v in product(range(b+1),repeat=n*n):
            A=[v[i*n:i*n+n] for i in range(n)]
            check(A,b,stats)
            stats["all"]+=1
    rng=Random(1157418)
    for n in range(3,14):
        for _ in range(60):
            b=12
            check([[rng.randrange(b+1) for j in range(n)] for i in range(n)],b,stats)
            stats["random"]+=1
    for k in range(1,11):
        n=2*k
        A=[[int(i//2<=j//2) for j in range(n)] for i in range(n)]
        assert check(A,1,stats)*k*k==n**3
        stats["ordered_equal"]+=1
    for n in range(2,17):
        for _ in range(100):
            A=[[int(i>=n//2 or j<n//2 or rng.randrange(2)) for j in range(n)] for i in range(n)]
            assert check(A,1,stats)==3*sum(map(sum,A))*n-2*n**3
            stats["bipartite_equal"]+=1
    for n in range(2,38):
        for _ in range(35):
            d=[rng.randrange(n+1) for i in range(n)]
            s=sum(d)
            if s==0:
                continue
            e=[rng.randrange(a*a+1) for a in d]
            R=max(0,2*sum(e)-sum(a*a for a in d))
            raw=sum(Fraction(max(0,2*x-a*a)**2,a) for x,a in zip(e,d) if a)
            assert raw*s>=R*R
            assert sum(a*a for a in d)*n>=s*s
            stats["degrees"]+=1
    for a in range(501,1001):
        p=Fraction(a,1000)
        phi=max((2*p-1)**2,3*p-2)
        assert Fraction(282,100)**2*(phi/p)**2*9/72<(phi/p)**2
        if a>=750:
            assert phi/p>=Fraction(1,3)
        stats["rates"]+=1
    print(stats)


if __name__=="__main__":
    main()
