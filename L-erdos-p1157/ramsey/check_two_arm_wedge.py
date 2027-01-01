"""Exact tests of the two-point cubic and the product identity."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, gcd
from random import Random
from check_crossed_name_trace import groups


def quaternions():
    # Normal form i^a j^b, with j^2=i^2.
    v=list(product(range(4),range(2)))
    return [[v.index(((a+(-1)**b*c+2*b*d)%4,(b+d)%2))
             for c,d in v] for a,b in v]


def sl23():
    I=(1,0,0,1)
    v=[I]+[r for r in product(range(3),repeat=4)
           if r!=I and (r[0]*r[3]-r[1]*r[2])%3==1]
    return [[v.index(((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3))
             for e,f,g,h in v] for a,b,c,d in v]


def direct(A,B):
    return [[len(B)*A[i][j]+B[x][y] for j,y in product(range(len(A)),range(len(B)))]
            for i,x in product(range(len(A)),range(len(B)))]


def tables():
    old=dict(groups())
    yield from old.items()
    yield 'Q8',quaternions()
    yield 'SL2(3)',sl23()
    yield 'S3 x S3',direct(old['S3'],old['S3'])
    yield 'C3 x Q8',direct(old['C3'],quaternions())


def apply(A,x):
    return [sum(x[j] for j in rr) for rr in A]


def bottom(A,n):
    # Apply each remaining linear factor of the unnormalised projection.
    v=[1]+[0]*(len(A)-1)
    for t in (0,1,*[j for i in range(2,isqrt(n)+1) for j in [i,-i] if j!=-2]):
        u=apply(A,v)
        v=u if t==0 else [t*b-n*a for a,b in zip(v,u)]
        d=0
        for a in v:d=gcd(d,a)
        if not d:return v
        v=[a//d for a in v]
    assert all(n*a==-2*b for a,b in zip(v,apply(A,v)))
    return v


def eliminate(A,v,n):
    for d in (1,2,3,4):
        v=[n*x-d*y for x,y in zip(v,apply(A,v))]
    assert not any(v)


def check(name,G,rng):
    n=len(G)
    inv=[v.index(0) for v in G]
    assert all(G[G[x][y]][z]==G[x][G[y][z]] for x,y,z in product(range(n),repeat=3))
    step=[(a,inv[a]) for a in range(n)]
    seen={(0,0):0}
    vertices=[(0,0)]
    A=[]
    for x,y in vertices:
        r=[]
        for a,b in step:
            v=(G[x][a],G[y][b])
            if v not in seen:
                seen[v]=len(vertices)
                vertices.append(v)
            r.append(seen[v])
        A.append(r)
    W=bottom(A,n)
    pairs=0
    if any(W):
        # Left translations carry the column at the identity to all columns.
        assert sum(x**3 for x in W)==0
        for a,b in vertices:
            u=[w*W[seen[G[inv[a]][x],G[inv[b]][y]]] for w,(x,y) in zip(W,vertices)]
            eliminate(A,u,n)
            pairs+=1
    N=len(A)
    for rep in range(12):
        p=[rng.randrange(12)<rep for i in vertices]
        d=Q(sum(p),N)
        q=Q(sum(x*y for x,y in zip(p,apply(A,p))),N*n)
        assert q>=line(d)
        if d<=Q(1,2):assert q>=spectral(d)
    print(name,"order",n,"component",N,"product tests",pairs)
    return pairs


r=Q(3253,10000)
a=Q(13,27)
def line(d):
    return Q(465,1000)*(d-r)+Q(1,100000)

def cost(d):
    return Q(21,5)-Q(22,5)*d+a

def spectral(d):
    return d*(3*d-1)/2+d*(1-d)*(1-2*d)/(6*cost(d))

def scalar():
    def poly(t):
        return (spectral(t+r)-line(t+r))*6*cost(t+r)
    c,h,u,v=Q(187895443,3750000000000),-Q(641771,1125000000),Q(1046831,37500),-Q(188,5)
    assert all(c+h*t+u*t*t+v*t**3==poly(t) for t in (-1,0,1,2))
    assert u+v*(Q(1,2)-r)>21 and 84*c>h*h
    assert line(Q(1,2))<Q(1,8) and Q(465,1000)<1
    assert 2+a/2+1/(2*a)<Q(3,2)*(2+a)
    def J(t):
        return (1-2*t)*(1-3*t)*(1-4*t)/Q(15)+Q(2,5)*(t==1)
    assert J(Q(-1,2))==1 and J(Q(-1,3))==1-a
    assert J(1)==J(Q(1,2))==J(Q(1,3))==J(Q(1,4))==0
    assert 0<J(Q(-1,4))<1
    assert 3*Q(25,36)/(1-Q(8,9))==Q(75,4)
    print("line at 1/3",line(Q(1,3)),"threshold",r)


if __name__=="__main__":
    rng=Random(11571317)
    scalar()
    pairs=sum(check(name,G,rng) for name,G in tables())
    print("total translated pairs",pairs)
