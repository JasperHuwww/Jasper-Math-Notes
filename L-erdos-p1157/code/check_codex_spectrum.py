"""Direct small real matrix checks for mixed-spectrum.md. No third-party modules."""
from math import atan2, cos, sin, sqrt
from random import Random
from collections import Counter


def tr(a):
    return [list(row) for row in zip(*a)]


def mul(a,b):
    b=tr(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in b] for row in a]


def scal(a,s):
    return [[s*x for x in row] for row in a]


def diag(d):
    return [[x if i==j else 0. for j in range(len(d))] for i,x in enumerate(d)]


def eig(a):
    # Jacobi rotation on a symmetric input.
    n=len(a)
    out=diag([1.]*n)
    for _ in range(50*n*n):
        i,j=max(((i,j) for i in range(n) for j in range(i)),key=lambda ij:abs(a[ij[0]][ij[1]]))
        if abs(a[i][j])<1e-12:
            return [a[i][i] for i in range(n)],out
        th=atan2(2*a[i][j],a[i][i]-a[j][j])/2
        q=diag([1.]*n)
        q[i][i]=q[j][j]=cos(th)
        q[i][j]=-sin(th)
        q[j][i]=sin(th)
        out=mul(out,q)
        a=mul(tr(q),mul(a,q))
    raise ArithmeticError('Jacobi iteration failed')


def sym(vals,q):
    return mul(mul(q,diag(vals)),tr(q))


def check(n,rng,cnt):
    g=[[rng.choice((-1,1)) for _ in range(n)] for _ in range(n)]
    G=scal(g,1/n)
    lam,q=eig(scal(mul(g,tr(g)),1/n))
    for L in (0.,0.9,1.3):
        keep=[x>L*L+1.e-10 for x in lam]
        S=sym([sqrt(max(0,x)) if ok else 0 for x,ok in zip(lam,keep)],q)
        Ghi=mul(sym(keep,q),G)
        for row in S:
            assert sum(x*x for x in row)<=1+1e-8
            if L>0:
                assert max(abs(x) for x in row)<=1/L+1e-8
            else:
                assert abs(sum(x*x for x in row)-1)<1e-8
            cnt['squared row sums']+=1
        for _ in range(3):
            d=[rng.uniform(-1,1) for _ in range(n)]
            lhs=mul(tr(Ghi),mul(diag(d),Ghi))
            l1=sum(abs(x) for x in eig(lhs)[0])
            eq=sum(abs(x) for x in eig(mul(S,mul(diag(d),S)))[0])/n
            assert abs(l1-eq)<1e-8
            rhs=sum(S[i][j]**2*d[i]*d[j] for i in range(n) for j in range(n))/n
            assert l1**2<=rhs+1e-8
            cnt['trace norm bounds']+=1
            pi=rng.sample(range(n),n)
            full=mul(tr(G),mul(diag(d),G))
            error=abs(sum(full[i][j]-lhs[i][j] for i,j in enumerate(pi)))
            assert error<=2*L+1e-8
            cnt['cutoff bounds']+=1
    # Conditional laws of labels with arbitrary duplicate entries.
    f=[[rng.choice((-1,1)) for _ in range(n)] for _ in range(n)]
    S=[rng.sample(range(n),rng.randint(1,n)) for _ in range(n)]
    A=[[rng.randrange(n) for s in range(n)] for _ in range(n)]
    B=[[[0.]*n for _ in range(n)] for _ in range(n)]
    total=0.
    for a,items in enumerate(S):
        prob=1/(n*len(items)**2)
        for s in items:
            for sp in items:
                c,cp=A[a][s],A[a][sp]
                B[s][c][cp]+=n*n*prob
                total+=prob*sum(row[s]*z[c]*z[cp] for row,z in zip(f,g))/n
    dot=0.
    for s,col in enumerate(tr(f)):
        m=mul(tr(G),mul(diag(col),G))
        dot+=sum(B[s][i][j]*m[i][j] for i in range(n) for j in range(n))/n
    assert abs(total-dot)<1e-8
    cnt['coupling normalizations']+=1


if __name__=='__main__':
    cnt=Counter()
    rng=Random(1157)
    for n in range(2,9):
        for _ in range(6):
            check(n,rng,cnt)
    print(dict(cnt))
