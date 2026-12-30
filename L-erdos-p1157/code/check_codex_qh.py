"""Exact finite checks of the skew Latin example, including the central lift."""
from itertools import product
from random import Random
from collections import Counter

def checks(p,m):
    V=list(product(range(p),repeat=2))
    def add(x,y):
        return ((x[0]+y[0])%p,(x[1]+y[1])%p)
    def sub(x,y):
        return ((x[0]-y[0])%p,(x[1]-y[1])%p)
    def dot(x,y):
        return (x[0]*y[0]+x[1]*y[1])%p
    def skew(u,a,inv=False):
        z=u+1
        if inv:
            z=-pow(z,-1,p)
        return (-z*a[1]%p,z*a[0]%p)
    def L(row,col):
        x,a=row
        y,b=col
        u=(x+y)%m
        return u,sub(b,skew(u,a))
    N=m*len(V)
    cells=list(product(range(m),V))
    assert all(len({L(row,c) for c in cells})==N for row in cells)
    assert all(len({L(r,col) for r in cells})==N for col in cells)
    # For every distinct pair of projections, their joint coordinates are uniform.
    for u,v in product(range(m),repeat=2):
        if u!=v:
            assert len({(add(b,skew(u,a)),add(b,skew(v,a))) for a,b in product(V,repeat=2)})==len(V)**2
    count=0
    for u in range(m):
        for a,b,h in product(V,repeat=3):
            c,d=add(a,h),sub(b,skew(u,h))
            assert (dot(a,b)+dot(c,d)-dot(a,d)-dot(c,b))%p==0
            count+=1
    # The nontrivial Fourier mode squared has zero off-diagonal by uniformity.
    for u in range(m):
        for g in V:
            if g!=(0,0):
                assert set(Counter(dot(g,skew(u,h)) for h in V).values())=={p}
    print("Latin order",N,"flat equations",count,"projection and cancellation tests passed")
    if p!=7:
        return
    D=[0,1,3]
    rng=Random(1701)
    for _ in range(500):
        u=rng.randrange(m)
        a,b=rng.sample(V,2)
        r,i=rng.randrange(p),rng.randrange(p)
        for t in D:
            surviving=0
            reverse=0
            for s in V:
                y=add(s,skew(u,a))
                z=add(s,skew(u,b))
                j=(t+r-dot(a,y))%p
                k=(t+i-dot(b,z))%p
                t1=(k-r+dot(a,z))%p
                t2=(j-i+dot(b,y))%p
                assert (t1+t2-2*t)%p==0
                surviving+=int(t1 in D and t2 in D)
                x=skew(u,sub(a,s),True)
                w=skew(u,sub(b,s),True)
                j=(r+dot(x,a)-t)%p
                k=(i+dot(w,b)-t)%p
                t3=(i-j+dot(x,b))%p
                t4=(r-k+dot(w,a))%p
                assert (t3+t4-2*t)%p==0
                reverse+=int(t3 in D and t4 in D)
            assert surviving==reverse==p
    print("Central labels: 1500 fixed row pairs and 1500 fixed column pairs, cross fraction 1/7")
if __name__=="__main__":
    checks(3,2)
    checks(5,3)
    checks(7,4)
