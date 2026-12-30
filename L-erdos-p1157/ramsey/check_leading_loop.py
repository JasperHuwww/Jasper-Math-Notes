"""Prefix identities for a single loop input. Independent integer calculation."""
from random import Random
from collections import Counter
from check_double_loop import J, sums, diff, prefix, dot
from check_parity_circuit import tile, vec
from check_long_circuit import det

rng = Random(11571042)
stats = Counter()


def basic():
    V = [vec(m, 3) for m in tile]
    assert abs(det([[x+y for x, y in zip(V[i], V[i+1])] for i in range(1,4)])) == 1
    assert (V[3][2]-V[1][2])*(V[4][0]-V[2][0]) == -1


def trial(n,v,t,s,r,h):
    a,b,c,d=[[0]+rng.choices(range(-5,6),k=n) for _ in range(4)]
    la,lb,lc,ld = [sums(x) for x in (a,b,c,d)]
    da,db,dc,dd = [diff(x) for x in (a,b,c,d)]
    A,B,C,D = [[x-w[z] for x in w] for w,z in ((a,v),(b,r),(d,s),(d,s))]
    Ua,Ub = [x-a[v]-a[t] for x in la],[x-b[r]-b[h] for x in lb]
    L = a[v]+a[s]
    Z=rng.choices(range(-9,10),k=n+1)
    Z[v]=0
    Gab=prefix(x*y for x,y in zip(Ua,db))
    Gab=[x-Gab[t]+Z[t] for x in Gab]
    H=[Z[i]+Z[i+1]-Gab[i]-Ua[i]*B[i+1] for i in range(n)]
    Bc=J(b,c,r)
    Gbc=prefix(x*y for x,y in zip(Ub,dc))
    Gabc=prefix(x*y+z*w for x,y,z,w in zip(Ua,diff(Bc),H,dc))
    Ubc=[Bc[i]+Bc[i+1]-Gbc[i]-Ub[i]*c[i+1] for i in range(n)]
    Cd=[x*y-z for x,y,z in zip(D,c,J(d,c,s))]
    Gbcd=prefix(x*y+z*w for x,y,z,w in zip(Ub,diff(Cd),Ubc,dd))
    pure=[]
    for i in range(n+1):
        xa,xb,xc=A[i],B[i],c[i]
        ya,yb,yc=a[t]-a[i],b[h]-b[i],-c[i]
        xbc,ybc=Bc[i],Gbc[i]-Bc[i]
        xba,yba=xa*xb-Z[i],ya*yb-Gab[i]+Z[i]
        pure.append(xa*xbc-xc*xba if (i-v)%2==0 else Gabc[i]-ya*ybc+yc*yba)
    assert pure[v]==0 and pure[t]==Gabc[t]
    pureW=[D[i]*Bc[i]-(Gbcd[i] if (i-s)%2 else 0) for i in range(n+1)]
    assert not pureW[s]
    Ja=J(d,c,v)
    R=sum((la[i]-L)*(ld[i]-d[v]-d[s])*(Bc[i+1]-Bc[i])+
          (H[i]+(L-a[v]-a[t])*Ub[i])*(Ja[i+1]-Ja[i]) for i in range(v))
    Kd=[0]+diff(ld)
    Ka=[0]+diff(la)
    assert dot(Kd[:v],pure[:v])+dot(Ka[:s],pureW[:s])+R==0
    # Compare arbitrary lower choices to projected defects.
    W=pureW[:]
    X=pure[:]
    for i in range(1,n+1):
        if i not in (v,t):
            X[i]+=rng.randrange(-5,6)
        if i not in (s,v):
            W[i]+=rng.randrange(-5,6)
    bcd=[D[i]*Bc[i]-W[i] for i in range(n+1)]
    G=sum(Ua[i]*(bcd[i+1]-bcd[i])+H[i]*(Cd[i+1]-Cd[i])+
          (X[i]+X[i+1]-Gabc[i]-Ua[i]*Bc[i+1]-H[i]*c[i+1])*dd[i]
          for i in range(v))
    assert G==dot(Kd[:v],[x-y for x,y in zip(X,pure)])+dot(Ka[:s],[x-y for x,y in zip(W,pureW)])
    stats["prefix identities"]+=1


if __name__=="__main__":
    basic()
    for n in range(2,12):
        for v in range(1,n):
            for t in (v-1,v+1):
                for s in (v-1,v+1):
                    for r in range(n):
                        trial(n,v,t,s,r,r+1)
                        trial(n,v,t,s,r+1,r)
    print(dict(stats))
