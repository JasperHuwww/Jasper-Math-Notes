"""Exact coefficient, tail and cut checks for asymmetric-shifts.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random

T,P,Q = R(56,269),R(70,269),R(250,269)
u,v,k,l,e = R(1,2),R(1,5),R(7,10),R(9,10),R(3,20)
A,B = R(22552101,9841096),R(127735,36584)
M = R(767,1345)
D = R(241,538)
J = R(88209,43040)


def constants():
    assert P*(k+2*u)+Q*(2*u-2*v)==1
    assert Q*(l+2*v)==1+T
    assert P*(k-u*u-1)+Q*(1-l-u*u+2*v*v)==-T
    assert P*k*k/2+Q*(1-l+l*l/2+v*v)==M
    assert D==max((1+T)*v,((2+T)*u-T)/2)
    assert J==max((2+T)**2/(2*(P+Q)),(1+T)**2/Q)
    L=J/(4*e)
    assert (L-D)/(1-e)==B and L*M/(1-e)==A
    assert M+T*(1-M)<R(".66")
    assert R(2)*(R(716681,500000)+R(".03")*R("1.65727"))<R("2.967")
    d=4*(R(".2936")-R(".05178")*T)
    margin=2*d*d-A-(B-4*d)**2/4
    assert d>1 and margin>R(".0009")
    gap=R(1,3)-R(".2936")
    assert gap/R("1.66")==R(149,6225)
    for num,den in [(0,5600),(10,16200),(20,200000),(23,3500000)]:
        delta=R(num,1000)
        assert gap>R("1.66")*delta
        assert (gap-R("1.66")*delta)**2*den>(R("2.967")*(1-delta))**2
    print("Joint cut slack",margin)


def probes(values,stats):
    x=sorted(values)
    n=len(x)
    mean=sum(x)/n
    y=[t+T*(1+t) for t in x]
    # The objective has zero slope between the middle breakpoints.
    xi=min(R(1),sorted(x+y)[n-1])
    cost=lambda c:sum((max(0,t-c)+max(0,c-z) for t,z in zip(x,y)),R(0))/n
    W=cost(xi)
    assert isinstance(W,R) and 0<=W<=1
    assert W==min(cost(c) for c in set(x+y+[R(0),R(1),R(-1)]))
    j=max(sum(t>xi for t in x),sum(t<xi for t in y))
    assert 2*j<=n and sum(t>=xi for t in x)>=j and sum(t<=xi for t in y)>=j
    r=R(j,n)
    a=sum(x[n-j:],R(0))/n
    b=-sum(x[:j],R(0))/n
    assert W==a+(1+T)*b-T*r<=a+r
    absdev=sum(abs(t-xi) for t in x)/n
    assert absdev<=W+T*(1+mean-r-a)<=(1-T)*W+T*(1+mean)
    top2=sum((t*t for t in x[n-j:]),R(0))/n
    mid2=sum((t*t for t in x[j:n-j]),R(0))/n
    err=(P+Q)*sum((t-u)**2 for t in x[n-j:])/n+Q*sum((t-v)**2 for t in x[j:n-j])/n
    tangent=P*(k*(r+a)-k*k/2+top2-r)
    tangent+=Q*(l*(1-r+b+mean)-l*l/2+top2+mid2-(1-r))
    assert tangent==W+err-M+Q*(l+2*v)*mean
    aff=(2+T)*u*r+(1+T)*v*(1-2*r)-T*r
    assert aff<=D and (W-aff+(1+T)*mean)**2<=J*err
    assert (1-e)*W**2<=D*W+J*err/(4*e)+W*(1+T)*abs(mean)
    for t in x:
        right=min(max(0,xi-t),T*(1+t))
        assert right<=T*(1+t)
        assert abs(t-xi)-right==max(0,t-xi)+max(0,xi-t-T*(1+t))
        s=1 if t>=xi else -1
        z=(1-s*xi)*(1+s*t)/2
        assert (1-t*t)/2<=z<=1+abs(t)
        assert 2*z==1+abs(t-xi)-xi*t
        stats["branch terms"]+=1
    stats["columns"]+=1
    stats["nonzero mean"]+=int(mean!=0)
    stats["endpoint shifts"]+=int(abs(xi)==1)
    stats["middle with both tails"]+=int(0<2*j<n)


def cut(n,m,rng,stats):
    w=[[R(rng.randrange(9),10) for _ in range(m)] for _ in range(n)]
    avg=sum(map(sum,w))/(n*m)
    h=sum(x*x for row in w for x in row)/(n*m)
    for s in product((-1,1),repeat=n+m):
        b=R(sum(s[:n]),n)
        d=R(sum(s[n:]),m)
        r=1-(b*b+d*d)/2
        cost=sum(w[i][j]*(2-b*s[i]-d*s[j+n]) for i in range(n) for j in range(m))/(4*n*m)
        assert (2*cost-avg*r)**2<=(h-avg*avg)*r*(1-r)/2
        assert max(0,4*cost-avg)**2<=(avg*avg+h)/2
        if h+B*avg<=A:
            assert cost+R(".05178")*T<R(".2936")
            stats["admissible cuts"]+=1
        stats["cuts"]+=1


if __name__=="__main__":
    constants()
    rng=Random(1157424)
    stats=Counter()
    for c in product(range(-1,2),repeat=5):
        probes(list(map(R,c)),stats)
    for _ in range(125):
        probes([R(rng.randint(-10,10),10) for i in range(rng.randint(3,19))],stats)
    for _ in range(18):
        cut(rng.randint(2,5),rng.randint(2,5),rng,stats)
    print(stats)

