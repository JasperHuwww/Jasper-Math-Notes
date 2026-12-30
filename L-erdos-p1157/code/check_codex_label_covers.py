"""Exact projection test in label-covers and local orthogonal updates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng=Random(1157306)
stats=Counter()


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def sub(x,h):
    return [a-h0 for a,h0 in zip(x,h)]


def subtract_projection(x,y):
    a=Q(dot(x,y),dot(y,y))
    return [t-a*b for t,b in zip(x,y)]


def gram_schmidt(columns):
    ans=[]
    for v in columns:
        for u in ans:
            v=subtract_projection(v,u)
        if any(v):
            ans.append(v)
    return ans


def mult(A,B):
    right=list(zip(*B))
    return [[dot(a,b) for b in right] for a in A]


def packing(cols,n):
    r=len(cols)
    served=[[] for _ in cols]
    tol=Q(1,9)
    steps=0
    while True:
        V=[]
        for basis,v in zip(served,cols):
            for u in basis:
                v=subtract_projection(v,u)
            V.append(v)
        active=[i for i in range(r) if dot(V[i],V[i])>=n*tol]
        if not active:
            break
        j=rng.choice(active)
        t=V[j]
        assert dot(t,t)<=n
        for i,v in enumerate(V):
            if abs(dot(v,t))<n*tol:
                continue
            w=t
            for u in served[i]:
                w=subtract_projection(w,u)
            u=subtract_projection(v,w)
            assert dot(w,w)>=n*tol**2
            assert dot(v,v)-dot(u,u)>=n*tol**2
            served[i].append(w)
            assert len(served[i])<=tol**-2
            assert all(dot(w,y)==0 for y in served[i][:-1])
            stats['updates']+=1
            stats['other centre']+=int(i!=j)
        steps+=1
        assert steps<=r
    return V


def trial(n,m):
    S=range(m)
    Y=range(n)
    bit=lambda:rng.choice([-1,1])
    A=[[bit() for _ in S] for _ in Y]
    raw=[[bit() for _ in S] for _ in range(rng.randint(1,m))]
    B=[rng.choice(raw) for _ in Y]
    V=[[bit() for _ in S] for _ in Y]
    P=gram_schmidt(B)
    proj=[[sum(Q(x[i]*x[j],dot(x,x)) for x in P) for j in S] for i in S]
    assert mult(B,proj)==B
    assert mult(proj,proj)==proj
    assert sum(dot(x,x) for x in proj)==len(P)
    edges={(y,z):(y+z)%n for y,z in product(Y,repeat=2) if rng.random()<.84}
    C={e:bit() for e in edges}
    numerator=sum(C[y,z]*sum(V[k][j]*A[y][j]*B[z][j] for j in S)
                  for (y,z),k in edges.items())
    G=[[sum(A[t][i]*A[t][j] for t in Y) for j in S] for i in S]
    R=[[sum(V[t][i]*V[t][j] for t in Y) for j in S] for i in S]
    H=sum(proj[i][j]*G[i][j]*R[i][j] for i,j in product(S,repeat=2))
    H0=0
    for v in V:
        D=[[a*b for a,b in zip(row,v)] for row in A]
        H0+=sum(dot(x,x) for x in mult(D,proj))
    assert H==H0
    assert numerator**2<=H*n*sum(dot(x,x) for x in B)
    stats['projections']+=1
    stats['proper projections']+=int(len(P)<m)
    for cutoff in range(n+1):
        small=[(i,j) for i,j in product(S,repeat=2) if abs(R[i][j])<=cutoff]
        big=[(i,j) for i,j in product(S,repeat=2) if abs(R[i][j])>cutoff]
        a=sum(proj[i][j]*G[i][j]*R[i][j] for i,j in small)
        assert a*a<=cutoff**2*len(P)*sum(dot(x,x) for x in G)
        assert (H-a)**2<=n**4*len(P)*len(big)
        stats['splits']+=1
    packing(list(zip(*V)),n)


for n,m in ((3,5),(5,5),(6,3),(8,7),(9,8)):
    for _ in range(20):
        trial(n,m)
print(dict(stats))
