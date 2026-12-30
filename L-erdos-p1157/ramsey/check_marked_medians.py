"""Finite accounting for marked-medians.md. No claim about asymptotic errors."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


def constants():
    cases=[(91,0,52000000),(92,0,425000),(95,0,33000),
           (95,5,140000),(99,10,42000)]
    for i,j,den in cases:
        r=R(i,100)
        t=R(j,1000)
        gap=r/3-R(3,10)*(1+((1-r)/r)**2)-R(8,5)*t
        assert gap>0 and gap**2*den>R(2867,1000)**2*(1-t)**2
    return cases


def latin(n,rng,stats):
    N=range(n)
    E={(x,b,(x+b)%n) for x,b in product(N,repeat=2) if rng.random()<.58}
    S=set(rng.sample(N,rng.randint(1,n)))
    k=len(S)
    P={(a,b):z for a,b,z in E}
    T={(b,z):a for a,b,z in E}
    M={(a,z):b for a,b,z in E}
    f=lambda i,b:2*int((i,b) in P)-1
    g=lambda i,z:2*int((i,z) in M)-1
    h=lambda b,z:2*int((b,z) in T)-1
    X=[[sum(f(p,s)*g(p,P[a,s]) for s in S if (a,s) in P) for p in N] for a in N]
    Z=[[sum(h(b,t)*g(T[b,z],t) for b in S if (b,z) in T) for t in N] for z in N]
    for a,z in product(N,repeat=2):
        full=first=second=signed=constant=tail=linear=0
        correct1=correct2=0
        for b in S:
            if (b,z) not in T:
                continue
            p=T[b,z]
            signed-=f(a,b)*X[a][p]
            constant+=X[a][p]
            for s in S:
                if (a,s) not in P:
                    continue
                t=P[a,s]
                Fb=int((a,b) not in P)
                H=int((b,t) in T)
                u=f(p,s)
                v=h(s,z)
                w=g(p,t)
                full+=2*Fb*H*(u if w>0 else v)
                linear+=Fb*H*(u+v)
                first+=Fb*H*w*u
                second-=Fb*H*w*v
                correct1+=Fb*(2*H-1)*w*u
                correct2-=(2*Fb-1)*H*w*v
                tail-=v*w
        dual=-sum(h(M[a,t],z)*Z[z][t] for t in N if M.get((a,t)) in S)
        assert full==linear+first+second
        assert 4*first==signed+constant+2*correct1
        assert 4*second==dual+tail+2*correct2
        cross=sum(X[a][p] for p in N if M.get((p,z)) in S)
        assert constant==cross
        C=R(2,k*k)*(sum(abs(X[a][p]) for p in N if M.get((p,z)) in S)
                     +sum(abs(Z[z][t]) for t in N if M.get((a,t)) in S))
        assert abs(R(2,k*k)*(signed+dual))<=C
        stats["grid"]+=1
        stats["nonzero_constant"]+=int(constant!=0)
    stats["boards"]+=1


def cuts(n,rng,stats):
    N=range(n)
    # W/n is a mixture of the constant kernel and permutations, with
    # a certified centred norm at most a/10. Use integer scaling.
    a=rng.randint(0,10)
    perms=[rng.sample(N,n) for _ in range(3)]
    W=[[3*(10-a)+a*n*sum(q[i]==j for q in perms) for j in N] for i in N]
    V=[[rng.randint(0,10) for j in N] for i in N]
    assert all(sum(x)==30*n for x in W+list(zip(*W)))
    m=R(sum(map(sum,V)),10*n*n)
    h=R(sum(x*x for row in V for x in row),100*n*n)
    bound=1+R(a,10)**2
    for U,T in [(V,W),(list(zip(*V)),list(zip(*W)))]:
        for rest in product([-1,1],repeat=n-1):
            alpha=(1,)+rest
            b=R(sum(alpha),n)
            r=1-b*b
            t=[sum(x*y for x,y in zip(alpha,col)) for col in zip(*T)]
            assert sum(t)==30*n*n*b
            assert R(sum(x*x for x in t),900*n**3)-b*b<=(bound-1)*r
            val=R(sum(U[i][j]*(30*n-alpha[i]*t[j]) for i,j in product(N,repeat=2)),
                  600*n**3)
            assert 2*val-m*r<=0 or (2*val-m*r)**2<=(h-m*m)*r*(bound-r)
            assert 4*val/bound-m<=0 or (4*val/bound-m)**2<=h
            if h+(1+m)**2/4<=1:
                assert val<=R(3,10)*bound
                stats["feasible"]+=1
            stats["cuts"]+=1


if __name__=="__main__":
    rng=Random(1157422)
    stats=Counter()
    print(constants())
    for n in range(3,14):
        for rep in range(9):
            latin(n,rng,stats)
    for n in range(2,10):
        for rep in range(8):
            cuts(n,rng,stats)
    print(stats)
