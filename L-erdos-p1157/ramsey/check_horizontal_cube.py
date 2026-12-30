"""Independent exact tests for horizontal-cube. No third-party dependencies."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

def constants():
    a,b,c,d=Q(58,100), Q(3,2), Q(77,100), Q(52,100)
    for s in [Q(-1),Q(-1,3),Q(0),Q(1,3)]:
        q=s
        v=(1+s)/2
        q1=s*v
        cost = a*(1+q+q*q)+(b-a)*(q*q+q*q1+q1*q1)
        if v:
            cost += v*v*(1+s+s*s)*(s*s*(c+9*d-b)+18*d*s**4/(1-3*s*s))
        assert cost <= b
        if s==Q(1,3):
            assert cost==Q(52729,36450)
        if s==-1:
            assert cost==b
        print("multiplier",s,cost)
    t=Q(1,50)
    assert Q(3,8)-Q(41,2)*t+92*t**2==Q(9,5000)
    assert Q(41,2)>184*t
    for p in (5,7,11,101,1009):
        x=Q(1,p+1)
        C=Q(p,2*(p-1))
        assert (Q(1,p-1)+(p-1)*x)/2 <= C
        assert 1-x+p*(p-1)*x/2 <= Q(p+1,2)
        assert Q(p-1,p**2)/(1-Q(1,p))==Q(1,p)


def model():
    V=list(product(range(3),repeat=4))
    Z=list(product(range(3),repeat=6))
    idx={v:i for i,v in enumerate(Z)}
    k=len(Z)
    n=len(V)*k
    def wedge(x,y):
        return tuple((x[i]*y[j]-x[j]*y[i])%3 for i,j in combinations(range(4),2))
    adds={z:[idx[tuple((a+b)%3 for a,b in zip(z,t))] for t in Z]
          for z in {wedge(x,y) for x,y in product(V,repeat=2)}}
    positions=[list(range(k*i,k*i+k)) for i in range(len(V))]
    # Each domain row has the same 81 projected neighbours.
    edges=[]
    for x in V:
        shifts=[adds[wedge(x,y)] for y in V]
        edges.extend([[pos[shift[t]] for pos,shift in zip(positions,shifts)] for t in range(k)])
    rng=Random(1140)
    order=list(range(n))
    rng.shuffle(order)
    f=[0]*n
    for i in order:
        if not any(f[j] for j in edges[i]):
            f[i]=1
    d=sum(f)
    g=[x*n-d for x in f]
    # The unnormalized signed walk below is 27T, as T=-3A.
    def walk(v):
        return [-sum(v[j] for j in row) for row in edges]
    e=walk(f)
    assert all(-t<=40 and (not f[i] or t==-1) for i,t in enumerate(e))
    v1=walk(g)
    v2=walk(v1)
    v3=walk(v2)
    v4=walk(v3)
    # P = T(1+T)(9T²-1)/16 selects +1 on the mean-zero spectrum.
    den=16*27**4
    F=[9*d4+9*27*d3-27**2*d2-27**3*d1 for d1,d2,d3,d4 in zip(v1,v2,v3,v4)]
    assert walk(F)==[27*t for t in F]
    assert sum(F)==sum(t**3 for t in F)==0
    R=[den*t-u for t,u in zip(g,F)]
    assert sum(u*v for u,v in zip(R,F))==0
    x=Q(d,n)
    w=Q(sum(t*t for t in R),n**3*den**2)
    assert w==Q(sum(t for t,v in zip(R,f) if v),n*n*den)
    cube=Q(sum(t**3 for t in R),n**4*den**3)
    assert x*(1-x)*(1-2*x)<=3*(1-x)*w-3*w*w/x+cube
    assert Q(sum(t*(27*t-v) for t,v in zip(g,v1)),27*n**3)==x*(1-4*x+Q(1,27))
    assert Q(2,3)*w<=x*(1-4*x+Q(1,27))
    # Verify both smaller nonzero spectral magnitudes really occur.
    for s in (-27,-9,0,9,27):
        row=[1]
        for other in (-27,-9,0,9,27):
            if s!=other:
                row=[v-other*u for u,v in zip(row+[0],[0]+row)]
        assert any(sum(x*y for x,y in zip(row,vec)) for vec in zip(g,v1,v2,v3,v4))
    print("order",n,"directed walk positions",len(V)*n,"independent size",d,
          "projection cube",0,"residual mass",float(w))

if __name__=="__main__":
    constants()
    model()

