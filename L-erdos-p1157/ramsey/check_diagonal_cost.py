"""Exact checks for the diagonal average and seven-step coupling."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from random import Random
from check_two_arm_wedge import tables, apply


def check(name,G,rng):
    n=len(G)
    inv=[v.index(0) for v in G]
    def mul(*args):
        x=0
        for y in args:
            x=G[x][y]
        return x
    # Test the encoded pair by forming the two actual paths.
    outs=set()
    for a,b,c in product(range(n),repeat=3):
        x=mul(a,b,c)
        y=mul(inv[a],inv[b],inv[c])
        u,v=G[a][b],G[c][b]
        r,s,t=G[x][u],mul(x,u,inv[x]),mul(u,v,inv[x])
        i,j,k=mul(s,inv[t],inv[s],r),mul(inv[r],s,t),mul(inv[s],r)
        assert mul(i,j,k)==r and mul(inv[i],inv[j],inv[k])==G[y][inv[u]]
        outs.add((i,j,k))
    assert len(outs)==n**3
    # Enumerate just the component of the identity.
    pts=[(0,0)]
    index={(0,0):0}
    A=[]
    for x,y in pts:
        r=[]
        for s in range(n):
            pos=(G[x][s],G[y][inv[s]])
            if pos not in index:
                index[pos]=len(pts)
                pts.append(pos)
            r.append(index[pos])
        A.append(r)
    N=len(pts)
    comm=[x for x,y in pts if y==0]
    D=[[index[G[x][s],G[y][s]] for s in comm] for x,y in pts]
    def project(p,neg):
        vals=[0,1]+[t for i in range(2,isqrt(n)+1) for t in (i,-i)]
        if neg not in vals:return [0]*N
        v=p
        base=1
        for t in vals:
            if t==neg:continue
            u=apply(A,v)
            if not t:
                v=u
                base*=Q(n,neg)
                continue
            v=[n*x-t*y for x,y in zip(v,u)]
            base*=Q(n)*(1-Q(t,neg))
        return [x/base for x in v]
    delta=[1]+[0]*(N-1)
    w=project(delta,-2)
    z=project(delta,-3)
    assert apply(D,w)==[len(comm)*x for x in w]
    assert not any(apply(D,z))
    tests=0
    for level in (1,3,5,7,9):
        p=[int(rng.randrange(16)<level) for _ in pts]
        d=Q(sum(p),N)
        q=Q(sum(x*y for x,y in zip(p,apply(A,p))),n*N)
        assert apply(D,apply(A,p))==apply(A,apply(D,p))
        b=[Q(x,len(comm)) for x in apply(D,p)]
        w=project(p,-2)
        def T(f):
            return [x/n for x in apply(A,f)]
        tb=T(b)
        tt=T(tb)
        ttt=T(tt)
        h=[max(2*x-1,0) for x in ttt]
        assert sum(h)<=N*q
        V=[(r-9*s+26*t-24*u+6*d)/15 for r,s,t,u in zip(b,tb,tt,ttt)]
        assert sum(x*x*v for x,v in zip(w,V))==0
        C=[r-d-x for r,x in zip(b,w)]
        X=[r-d-v for r,v in zip(b,V)]
        total=sum((2*(1-2*d)-v)*c*c+(1-2*r)*c*x+
                  r*(1-r)*(1-3*d+r-2*c-x)
                  for r,c,x,v in zip(b,C,X,V))
        assert total==N*d*(1-d)*(1-2*d)
        if d<=Q(1,2):
            K=4*(Q(81,20)-Q(22,5)*d)
            assert total <= N*(K*(q-d*(3*d-1)/2)+Q(128,5)*q)
        assert 5*q>=Q(4372,10000)*(d-Q(31771,100000))+Q(1,500000)
        tests+=1
    print(name,len(outs),N,len(comm),int(any(w)),int(any(z)),tests)
    return len(outs),tests


if __name__=="__main__":
    rng=Random(11571322)
    print("group triples component derived bottom_last third tests")
    counts=[check(name,G,rng) for name,G in tables()]
    print("totals",len(counts),tuple(map(sum,zip(*counts))))
