"""Test the alternating obstruction for one loop letter at the right end."""
from check_double_loop import *


def residual(a,b,c,d,B,v,s,t):
    n=len(a)-1
    C=[x*y-z for x,y,z in zip(b,c,B)]
    A=solve(d,b,c,a,B)[0][s]
    E=solve(d,c,b,a,C)[0][s]
    la,lb,ld=sums(a),sums(b),sums(d)
    if s<v:
        A[v]=sum((ld[i]-d[s]-d[v])*(B[i+1]-B[i])+
                 (d[v]-d[i+(i-v)%2])*lb[i]*(c[i+1]-c[i]) for i in range(v))
        E[v]=sum((ld[i]-d[s]-d[v])*(C[i+1]-C[i])+
                 (d[v]-d[i+(i-v)%2])*(c[i+1]+c[i])*(b[i+1]-b[i]) for i in range(v))
    if all(x==i%2 for i,x in enumerate(c)) and not any(B):
        assert all(A[i] == -(-1)**s*((i-s)%2)*sum(b[j]*(d[j+1]-d[j-1])
                   for j in range(1,i) if (s-j)%2==0) for i in range(v+1))
        S=prefix(x*y for x,y in zip(lb,diff(c)))
        Gdbc=prefix((d[v]-d[i+(i-v)%2])*(S[i+1]-S[i]) for i in range(n))
        Y=J(d,S,v)
        assert all(Gdbc[i] == A[i]+(-1)**v*((i-v)%2)*sum(b[j]*(d[j+1]-d[j-1])
                   for j in range(1,i) if (v-j)%2==0)-Y[i] for i in range(v+1))
        stats['alternating formulas']+=1
    D=J(d,c,s)
    Xbd=[(di-d[s])*bi-j for di,bi,j in zip(d,b,J(d,b,s))]
    Xbdc=[b[i]*D[i]-A[i]-E[i] for i in range(v+1)]
    if b==c and not any(B):
        assert all(Xbdc[i]==b[i]*D[i]-2*A[i]-D[i] for i in range(v+1))
        stats["repeated letters"]+=1
    Ua=[x-a[v]-a[t] for x in la]
    Uab=[(a[t]-a[i+(i-t)%2])*lb[i] for i in range(n)]
    Z=prefix((a[i+(i-v)%2]-a[v])*(d[i+1]-d[i]) for i in range(n))
    Z=[x-Z[v] for x in Z]
    G=prefix(x*y for x,y in zip(Ua,diff(d)))
    G=[x-G[v] for x in G]
    Uad=[Z[i]+Z[i+1]-G[i]-Ua[i]*(d[i+1]-d[s]) for i in range(n)]
    def f(X,Y):
        # The summation by parts formula works for all c after subtracting
        # the inner motion sum K^c X(u) from G(u c).
        return [Y[i+1]-Y[i]+c[i]*X[i+1]-c[i+1]*X[i] for i in range(v)]
    return (dot(Ua,f(Xbd,Xbdc))+dot(Uab,f([x-d[s] for x in d],D)),
            dot(Ua,f(J(d,b,s),A))+dot(Uad,f(b,B)))



def run():
    rng.seed(11571039)
    for n in (3,6,9,13,16):
        for _ in range(2):
            a,d,c,B=[[0]+rng.choices(range(-5,6),k=n) for _ in range(4)]
            b=[0]+rng.choices((0,1),k=n)
            for v in range(1,n):
                for s in (v-1,v+1):
                    for t in (v-1,v+1):
                        z=[0]*(n+1)
                        alt=[i%2 for i in range(n+1)]
                        assert residual(a,b,alt,d,z,v,s,t)==(0,0)
                        assert residual(a,b,c,d,B,v,s,t)==residual(a,b,c,d,z,v,s,t)
                        basis=[residual(a,b,[int(i==j) for i in range(n+1)],d,z,v,s,t)
                               for j in range(1,v+1)]
                        if v-1 in (s,t):
                            assert basis[-1]==(0,0)
                        m=[0]*(v+2)
                        for target in zip(*basis):
                            for j in range(v-1,-1,-1):
                                m[j]=m[j+2]-target[j]
                            assert m[0]==0
                            assert all(not m[k] for k in (s,t) if k<=v)
                            stats["prefix motions"]+=1
                        assert tuple(dot(z,c[1:]) for z in zip(*basis))==residual(a,b,c,d,z,v,s,t)
                        assert tuple(dot(z,b[1:]) for z in zip(*basis))==residual(a,b,b,d,z,v,s,t)
    print(dict(stats))


if __name__=="__main__":
    run()
