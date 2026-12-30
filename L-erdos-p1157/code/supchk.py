import itertools
from fractions import Fraction as F
p=1000003
E1=((-1,-1,-1),(-1,-1,-2),(-1,-2,-1),(-1,-2,0))
E2=((-1,-1,1),(-1,-2,1),(2,1,-1),(2,2,-1))
def inv3(M):
    # exact rational inverse
    import copy
    A=[[F(x) for x in row]+[F(int(i==j)) for j in range(3)] for i,row in enumerate(M)]
    for col in range(3):
        piv=next(r for r in range(col,3) if A[r][col]!=0); A[col],A[piv]=A[piv],A[col]
        A[col]=[x/A[col][col] for x in A[col]]
        for r in range(3):
            if r!=col: f=A[r][col]; A[r]=[x-f*y for x,y in zip(A[r],A[col])]
    return [row[3:] for row in A]
def bad_rhos(Q):
    out=set()
    for T in itertools.combinations(range(4),3):
        Ai=inv3([Q[i] for i in T]); r,c,s=Ai[0],Ai[1],Ai[2]
        sub=lambda x,y:[a-b for a,b in zip(x,y)]
        for row,col in [(r,c),(r,sub(s,r)),(sub(s,c),c)]:
            for k in range(3):
                R,C=row[k],col[k]
                assert not(R==0 and C==0)
                if R!=0 and C!=0: out.add(-R/C)
    return out
b1,b2=bad_rhos(E1),bad_rhos(E2)
print("E1 bad rho",sorted(b1)); print("E2 bad rho",sorted(b2))
a=lambda rho: 1/(1-rho) if rho!=1 else None
print("E1 bad slopes a",[a(r) for r in sorted(b1)]); print("E2 bad slopes a",[a(r) for r in sorted(b2)])
allr=sorted((b1|b2)-{F(1)}); diffs={x-y for x in allr for y in allr if x!=y}
print("max numerator/denominator in pairwise differences (p must avoid):",max(max(abs(d.numerator),d.denominator) for d in diffs))
