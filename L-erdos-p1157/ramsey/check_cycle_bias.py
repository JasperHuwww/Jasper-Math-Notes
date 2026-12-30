"""Exact finite bookkeeping tests for cycle-bias.md. No asymptotic host generator."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from math import isqrt
from random import Random


def scalars():
    a=R(".31687")
    f=R(1,4)+R(3,8)*(3-a)*a*a-R(".60")*a
    slope=R(9,8)*(2*a-a*a)-R(".60")
    assert f-abs(slope)>R(".1609")
    assert R(3,4)-R(1,2)*R(".60")+R(3,4)*R(".60")**2==R(".72")
    assert R(".45")+R(".45")**2<R(".72")
    assert R(".1609")/R("1.60")==R(".1005625")
    for d,den in [("0",318),(".05",1140),(".10",8300000)]:
        d=R(d)
        assert R(".1609")-R("1.60")*d>0
        assert den*(R(".1609")-R("1.60")*d)**2>(R("2.867")*(1-d))**2
    print("tangent lower bound",f-abs(slope))
    a=R(".30143")
    f=R(".202")-R(".096")*a+(3-a)*a*a/16
    slope=-R(".096")+(6*a-3*a*a)/16
    assert f-abs(slope)>R(".18838")
    assert 4*R(5,6)*R(".048")==R(".40")**2
    assert R(".18838")/R("1.60")==R(".1177375")
    for d,den in [("0",232),(".05",640),(".10",8300),
                  (".115",340000),(".1175",45000000)]:
        d=R(d)
        assert R(".18838")-R("1.60")*d>0
        assert den*(R(".18838")-R("1.60")*d)**2>(R("2.867")*(1-d))**2
    print("weighted tangent lower bound",f-abs(slope))


def upper_root(v):
    p=10**14
    k=isqrt(v.numerator*p*p//v.denominator)
    if k*k*v.denominator==v.numerator*p*p:
        return R(k,p)
    return R(k+1,p)


def weighted(n,rng,stats):
    I=range(n)
    pairs=list(product(I,repeat=2))
    s={(i,j):R(rng.randrange(-4,5),4) for i,j in pairs if i<j}
    d={(i,j):s[i,j] if i<j else (-s[j,i] if i>j else R(0))
       for i,j in pairs}
    D=[sum(abs(d[i,j]) for j in I)/n for i in I]
    a2=sum(t*t for t in D)/n
    mean=sum(D)/n
    V=a2-mean**2
    T={(i,j):((d[i,j]>0)-(d[i,j]<0))*(D[i]+D[j])/2 for i,j in pairs}
    assert sum((1-d[k])*d[k]*T[k] for k in pairs)==n*n*a2
    assert sum((1-d[k])*T[k]**2 for k in pairs)<=n*n*(a2-V/2)
    C=[]
    moment=R(0)
    for i in I:
        u=[[rng.choice((-1,1)) for j in I] for _ in I]
        c2=R(sum(sum(x*y for x,y in zip(row,col))**2
                 for row,col in product(u,repeat=2)),n**4)
        C.append(upper_root(c2))
        r=sum(T[i,j] for j in I)/n
        b2=R(0)
        for w in u:
            b=sum(T[i,j]*w[j] for j in I)/n
            outgoing=sum(T[i,j]*(1-w[j]) for j in I)/n
            incoming=sum(T[j,i]*(1+w[j]) for j in I)/n
            assert outgoing*incoming==b*b-r*r
            b2+=b*b/n
            stats["signed incoming products"]+=1
            stats["nonzero sign means"]+=int(r!=0)
        t2=sum(T[i,j]**2 for j in I)/n
        assert b2**2<=c2*t2**2
        moment+=2*C[i]*t2/n
    x=upper_root(sum(t*t for t in C)/n)
    bound=sum(C[i]*(D[i]**2+2*D[i]*mean+a2) for i in I)/(2*n)
    assert moment<=bound<=V/2+2*x*a2
    stats["signed arc laws"]+=1


def projection(n,rng,stats):
    # The limiting three independent vertex indices, including all diagonals.
    V=range(n)
    pairs=list(product(V,repeat=2))
    triples=list(product(V,repeat=3))
    sign={t:rng.choice((-1,1)) for t in triples}
    M={}
    for i,j,k in triples:
        u,v,w=sign[i,j,k],sign[j,k,i],sign[k,i,j]
        M[i,j,k]=u+v+w
        assert 4*((u==v)+(v==w)+(w==u))==3+M[i,j,k]**2
        stats["rotation tests"]+=1
    # Integer scale 3 n^3 for all means and the observable.
    mu=sum(M.values())
    A={(i,j):n*n*sum(M[i,j,k] for k in V) for i,j in pairs}
    B={i:sum(A[i,j] for j in V)//n for i in V}
    for i in V:
        assert sum(A[j,i] for j in V)==n*B[i]
    e=n*sum(a*a for a in A.values())
    b2=n*n*sum(h*h for h in B.values())
    z2=n**3*mu**2
    mm=sum((v*n**3)**2 for v in M.values())
    residual=n*sum((A[i,j]-B[i]-B[j]+mu)**2 for i,j in pairs)
    assert residual==e+z2-2*b2>=0
    q=0
    for i,j,k in triples:
        q+=(2*n**3*M[i,j,k]-(A[i,j]+A[j,k]+A[k,i]-mu))**2
    assert q==4*mm-9*e-z2+6*b2
    assert 4*mm-6*e+2*z2==q+3*residual>=0
    stats["projections"]+=1
    stats["nonconstant vertices"]+=int(len(set(B.values()))>1)


def latin(n,rng,stats):
    V=range(n)
    # Restrict a group table. There is no assumption of a good angle.
    E={(i,b,(i+b)%n) for i,b in product(V,repeat=2) if rng.random()<.66}
    M={(i,t):b for i,b,t in E}
    P={(i,b):t for i,b,t in E}
    T={(b,t):i for i,b,t in E}
    f=lambda i,b:2*int((i,b) in P)-1
    g=lambda i,t:2*int((i,t) in M)-1
    h=lambda b,t:2*int((b,t) in T)-1
    alpha=[rng.randint(-3,3) for _ in V]
    # Signed Gram conversion in the common full denominator, before cuts.
    lhs=rhs=norms=first=second=0
    for i in V:
        row=[(b,t) for b in V if (t:=P.get((i,b))) is not None]
        u={t:[f(j,b)*g(j,t) for j in V] for b,t in row}
        m=[sum(v[j] for v in u.values()) for j in V]
        v=[sum(alpha[t]*x[j] for t,x in u.items()) for j in V]
        lhs+=sum(alpha[t]*sum(a*b for a,b in zip(w,m)) for t,w in u.items())
        rhs+=sum(a*b for a,b in zip(m,v))
        norms+=sum(a*a for a in v)
        first+=sum(sum(a*b for a,b in zip(x,y))**2 for x,y in product(u.values(),repeat=2))
        second+=sum(alpha[t]**2 for t in u)**2
    assert lhs==rhs and norms**2<=first*second
    stats["marked Gram conversions"]+=1
    for i,b,t in E:
        for j in V:
            if (j,t) not in M or i==j:
                continue
            s=M[j,t]
            if (i,s) not in P or (j,b) in P:
                continue
            c=P[i,s]
            if g(j,c)==1 or h(b,c)==1:
                continue
            stats["arcs"]+=1
            gram=sum(f(k,b)*g(k,t)*f(k,s)*g(k,c) for k in V)
            star=rest=0
            raw=baseline=extra=charge=linear=signed=0
            for k in V:
                G,F,B,U=g(k,t),f(k,b),f(k,s),g(k,c)
                star+=(1+G)*(1+F)*(1-B)*U
                rest+=(1+G+F-B+G*F-G*B-F*B)*U
                if F<0:
                    continue
                z=P[k,b]
                L=g(j,z)
                X=B if G==1 else h(s,z)
                W=L*U
                raw+=W
                baseline+=X
                charge+=L*X
                linear+=U
                if X<0:
                    extra+=1+W
                    signed+=L+U
                    assert L*(W-X)==L+U
                else:
                    extra+=W-1
                    signed+=L*(W-1)
                    stats["negative baseline errors"]+=int(W<0)
                if G==g(i,z):
                    stats["angle errors"]+=1
                    continue
                if G==1 and k!=i and k!=j:
                    if B==1:
                        stats["transitive tests"]+=1
                        stats["transitive disagreements"]+=int(U!=L)
                    elif f(j,M[k,t])==1:
                        third=g(i,P[j,M[k,t]])
                        assert X==-1 and W==U*L
                        assert 4*((U==L)+(L==third)+(third==U))==3+(U+L+third)**2
                        stats["ordered cycles"]+=1
                if G==-1 and X==-1:
                    # In the transpose, the new first sign is L and the
                    # second U. The position has centre (z,i).
                    assert g(i,z)==1 and (b,z) in T and (s,z) not in T
                    stats["transposed tests"]+=1
            assert star==rest-gram
            assert raw==baseline+extra and charge==linear-signed
            stats["nonzero lower terms"]+=int(rest!=0)


def profiles(n,rng,stats):
    rows=[[R(rng.randrange(101),100) for _ in range(n)] for _ in range(n)]
    d=[R(rng.randrange(101),100) for _ in range(n)]
    r=[R(rng.randrange(101),100) for _ in range(n)]
    if sum(t*t for t in d)<sum(t*t for t in r):
        d,r=r,d
    a=b=l1=l2=R(0)
    for i,w in enumerate(rows):
        m=sum(w)/n
        h=sum(t*t for t in w)/n
        if m>R(".6") or h>1-(1+m)**2/4:
            w=[R(".6")]*n
            m,h=R(".6"),R(".36")
        assert h+m*m<=R(".72")
        a+=m*m
        b+=h
        l1+=m*d[i]
        l2+=sum(x*y for x,y in zip(w,r))/n
    assert a<=n*R(".36") and a+b<=n*R(".72")
    assert l1*l1<=a*sum(t*t for t in d)
    assert l2*l2<=b*sum(t*t for t in r)
    assert 4*a*b<=(n*R("1.44")-a-b)**2
    stats["profile comparisons"]+=1


if __name__=="__main__":
    scalars()
    stats=Counter()
    rng=Random(1157427)
    for n in range(2,12):
        for _ in range(25):
            projection(n,rng,stats)
            profiles(n,rng,stats)
    for n in range(5,19):
        for _ in range(10):
            latin(n,rng,stats)
    for n in range(2,12):
        for _ in range(20):
            weighted(n,rng,stats)
    print(stats)

