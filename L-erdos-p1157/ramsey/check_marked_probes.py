"""Exact coefficient and finite transfer tests for marked-probes.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


# Density floor, optional norm bound, 1000u,1000v,1000k,1000l,1000e, cost, exponent denominator.
CASES = [
    (".9092",None,432,204,740,852,168,".303030",7000000000),
    (".9095",None,430,200,740,850,167,".302985",280000000),
    (".91",None,430,200,740,850,167,".302910",50000000),
    (".92",None,440,200,730,860,166,".301420",325000),
    (".95",None,450,210,710,880,160,".297850",25000),
    (".975",None,460,210,700,880,150,".296090",10600),
    (".90",".05",450,200,750,840,150,".299805",235000000),
]


def constants(case):
    rho,cap,u,v,k,l,e,c,den = case
    u,v,k,l = (R(i,1000) for i in (u,v,k,l))
    e = R(e,1000)
    rho,c = R(rho),R(c)
    delta = 1-rho
    norm = R(cap) if cap else delta/rho
    j=k-u*u-1
    i=1-l-u*u+2*v*v
    Q=(1-j/(2*u+k))/(2*v+l+i-j*(2*u-2*v)/(2*u+k))
    T=(2*v+l)*Q-1
    P=(1-Q*(2*u-2*v))/(2*u+k)
    assert P>0 and Q>0 and 0<T<1
    assert P*(k+2*u)+Q*(2*u-2*v)==1
    assert Q*(l+2*v)==1+T
    assert P*j+Q*i==-T
    M=P*k*k/2+Q*(1-l+l*l/2+v*v)
    D=max((1+T)*v,((2+T)*u-T)/2)
    J=max((2+T)**2/(2*(P+Q)),(1+T)**2/Q)
    L=J/(4*e)
    B=(L-D)/(1-e)
    A=L*M/(1-e)
    assert A>0 and B>0 and M+T*(1-M)<=R(".66")
    a=(1+norm)**2/2
    b=a-norm**2
    N=R(1,16)+2*delta**2
    d=4*b*(c-N*T)/a
    slack=d*d-b*A-(b*B-2*d)**2/(4*b)
    assert 0<b<1 and d>1 and slack>0
    assert rho/3>c and den*(rho/3-c)**2>R("2.967")**2
    print("density",rho,"cost",c,"1/exponent",den,"slack > 1e-6 times",int(slack*10**6))


def board(n,rng,stats):
    ix=range(n)
    edges={(x,b,(x+b)%n) for x,b in product(ix,repeat=2) if rng.random()<.54}
    T={(b,z):x for x,b,z in edges}
    M={(x,z):b for x,b,z in edges}
    P={(x,b):z for x,b,z in edges}
    f=lambda i,b:2*int((i,b) in P)-1
    g=lambda i,z:2*int((i,z) in M)-1
    A=[rng.randrange(-2,3) for _ in ix]
    B=[rng.randrange(-2,3) for _ in ix]
    means={}
    for i,x in product(ix,repeat=2):
        for h,w in enumerate((A,B)):
            means[i,x,h]=sum(w[s]*f(x,s)*g(x,P[i,s]) for s in ix if (i,s) in P)
    def val(i,z,w,h):
        return -sum(w[b]*f(i,b)*means[i,T[b,z],h] for b in ix if (b,z) in T)
    def expand(i,z,w,h,t):
        raw=val(i,z,w,h)
        constant=sum(w[b]*means[i,T[b,z],h] for b in ix if (b,z) in T)
        arms=[(T[b,z],b) for b in ix if (b,z) in T and (i,b) in P]
        main=correction=0
        for x,b in arms:
            for s in ix:
                if (i,s) not in P:
                    continue
                q=w[b]*t[s]*f(x,s)*g(x,P[i,s])
                correction+=2*q*(2*int((s,z) in T)-1)
                if (s,z) in T:
                    main-=4*q
        assert main==raw-constant-correction
        stats["nonzero arm corrections"]+=int(correction!=0)
        return main
    for i,d,z in edges:
        X=expand(i,z,A,1,B)
        Y=expand(i,z,B,0,A)
        arms=[(T[b,z],b) for b in ix if (b,z) in T and (i,b) in P]
        diff=0
        for (x,b),(y,s) in product(arms,repeat=2):
            c=f(x,s)*g(x,P[i,s])-f(y,b)*g(y,P[i,b])
            diff-=4*A[b]*B[s]*c
            stats["two-arm tests"]+=1
            if c:
                assert f(x,s)==f(y,b) or g(x,P[i,s])==g(y,P[i,b])
                stats["arm errors"]+=1
        assert X-Y==diff
        stats["actual cells"]+=1
    # Finite mean transform with the constant term retained.
    for h,w in enumerate((B,A)):
        total=sum(2*val(i,z,w,h) for i,b,z in edges)
        constant=sum(val(i,z,w,h) for i,z in product(ix,repeat=2))
        inner=sum(means[i,x,h]*means[x,i,1-h] for i,x in product(ix,repeat=2))
        assert total==constant-inner
        stats["mean conversions"]+=1
    stats["boards"]+=1


def covariance(n,rng,stats):
    # Doubly stochastic mixture, W=(1-lambda)1+lambda*n*permutation.
    order=rng.sample(range(n),n)
    inverse=[order.index(i) for i in range(n)]
    lam=R(rng.randint(0,10),10)
    for s in product((-1,1),repeat=2*n):
        b=R(sum(s[:n]),n)
        d=R(sum(s[n:]),n)
        t=[b+lam*(s[inverse[i]]-b) for i in range(n)]
        u=[d+lam*(s[n+order[i]]-d) for i in range(n)]
        r=1-(b*b+d*d)/2
        g=R(sum(s[i]*s[n+order[i]] for i in range(n)),n)*lam+(1-lam)*b*d
        second=(sum(y*y for y in t+u)/n+2*g*g)/4
        var=second-(1-r)**2
        a=(1+lam)**2/2
        c=a-lam*lam
        assert 0<=var<=r*(a-c*r)
        assert (g-b*d)**2<=lam**2*(1-b*b)*(1-d*d)
        stats["cut pairs"]+=1
        stats["nonzero covariance"]+=int(g*g!=b*b*d*d)


if __name__=="__main__":
    for case in CASES:
        constants(case)
    stats=Counter()
    rng=Random(1157425)
    for n in range(4,17):
        for _ in range(10):
            board(n,rng,stats)
    for n in range(2,7):
        for _ in range(2):
            covariance(n,rng,stats)
    print(stats)

