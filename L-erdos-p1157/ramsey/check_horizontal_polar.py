"""Exact checks for horizontal-polar.md. Standard library only."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as Q
from random import Random

stats = Counter()
rng = Random(1138)


def rank(A,p):
    A = [list(row) for row in A]
    k = 0
    for j in range(len(A[0])):
        i = next((i for i in range(k,len(A)) if A[i][j]%p),None)
        if i is None:
            continue
        A[i],A[k] = A[k],A[i]
        inv = pow(A[k][j],-1,p)
        for t in range(k+1,len(A)):
            c = A[t][j]*inv%p
            A[t] = [(x-c*y)%p for x,y in zip(A[t],A[k])]
        k += 1
    return k


def points(p,m):
    V = list(product(range(p),repeat=m))
    pairs = list(combinations(range(m),2))
    Z = list(product(range(p),repeat=len(pairs)))
    def skew(z):
        A = [[0]*m for _ in range(m)]
        for a,(i,j) in zip(z,pairs):
            A[i][j],A[j][i]=a,-a
        return A
    def chart(r,z):
        A = skew(z)
        return [[(A[i][j]+r[i]*r[j])%p for j in range(m)] for i in range(m)]+[list(r)]
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))%p
    def wedge(x,y):
        return tuple((x[i]*y[j]-x[j]*y[i])%p for i,j in pairs)
    def sub(x,y):
        return tuple((a-b)%p for a,b in zip(x,y))
    def diff(X,Y):
        return [sub(x,y) for x,y in zip(X,Y)]
    G = list(product(V,Z))
    C = [chart(r,z) for r,z in G]
    for A in C:
        for x in V:
            y = [dot(a,x) for a in A]
            assert (dot(y[:-1],x)-y[-1]**2)%p==0
    n=p**m
    d = Q(n//p+1,n-1)
    K = {}
    for r,z in G:
        A = skew(z)
        k = rank(A,p)
        inside = rank(A+[r],p)==k
        F = Q(1,p**k) if inside else -Q(1,p**(k+1))
        assert F==Q(-1,p)**rank(chart(r,z),p)
        D = Q((p+1)*n-p if not any(r) else -p,n*n)
        K[r,z] = (F-D)*n*n/((n-1)*(n-p))
        assert K[r,z]>=-d
        if any(r) and not any(z):
            assert K[r,z]==-d
    assert sum(K.values())==0 and K[G[0]]==1
    assert d/(1+d)==Q(n+p,n*(p+1))
    # Sum the primitive roots as formal coefficients modulo 1+x+...+x^(p-1).
    surjections = [(u,v,wedge(u,v)) for u,v in product(V,repeat=2) if any(wedge(u,v))]
    assert len(surjections)==(n-1)*(n-p)
    for r,z in G:
        coeff = [0]*p
        for u,v,W in surjections:
            coeff[dot(z,W)]+=p-1 if dot(u,r)==dot(v,r)==0 else -1
        assert all(t==coeff[1] for t in coeff[1:])
        assert Q(coeff[0]-coeff[1],(p-1)*len(surjections))==K[r,z]
        stats["surjection evaluations"] += len(surjections)
    indices = range(len(G))
    inputs = (product(indices,repeat=2) if m==2 else
              ((i,j) for i in indices for j in rng.sample(indices,30)))
    for i,j in inputs:
        r,z=G[i]
        s,w=G[j]
        edge=r!=s and sub(w,z)==wedge(r,s)
        assert edge==(rank(diff(C[j],C[i]),p)==1)
        stats["chart pairs"]+=1


def full_two(p):
    # Enumerate the quadric in projective dimension four and all its lines.
    def singular(t):
        a,b,c,d,e=t
        return (a*c+b*d-e*e)%p==0
    pts=[t for t in product(range(p),repeat=5) if singular(t) and next((x for x in t if x),0)==1]
    assert len(pts)==(p+1)*(p*p+1)
    lines=set()
    for x,y in combinations(pts,2):
        if singular(tuple((a+b)%p for a,b in zip(x,y))):
            line = frozenset(i for i,t in enumerate(pts) if rank([x,y,t],p)==2)
            assert len(line)==p+1
            lines.add(line)
    assert len(lines)==len(pts)
    blocks = [[u for u in lines if i in u] for i in range(len(pts))]
    def P(x,y):
        return p*p if x==y else -p if x&y else 1
    for x in lines:
        for b in blocks:
            assert len(b)==p+1 and sum(P(x,y) for y in b)==0
            stats["full line sums"]+=1
    # The unnormalized matrix is a scalar times a projection.
    x=next(iter(lines))
    c=sum(P(x,y)**2 for y in lines)
    assert all(p*p*sum(P(x,z)*P(z,y) for z in lines)==c*P(x,y) for y in lines)


if __name__=="__main__":
    for p,m in ((3,2),(5,2),(3,3)):
        points(p,m)
    for p in (3,5):
        full_two(p)
    print(dict(stats))

