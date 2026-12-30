"""Exact finite checks for cell-signs.md and gini-signs.md."""
from collections import Counter
from fractions import Fraction as R
from random import Random

C=R(".2432")
B=(1+C)/6
q=R(".6525")

def local(stats):
    a,b,u,v,t=map(R,[".325",".24",".75521",".5653",".13"])
    d=2*(1-a)
    assert u*u>d*d/3-2*d*b/15+b*b*R(11,105)
    assert (u*u+2*(a*a+b*b/10)*(1+u/v)+u*v)/36<R(".04218")
    assert (1+u/v)/18<t and R(".04218")/(1-t)<R(".0485")
    assert q==R(3,4)*(1-t)
    k=1-2*t/3
    assert k*C*C-(1+C)/48-2*R(".04218")/3==R(109,468750000)
    print("local slack",k*C*C-(1+C)/48-2*R(".04218")/3)
    assert (2*k*C-R(1,48))*8/13>=R(".26") and k*8/13>=R(".56")
    assert (1+1/(6*R(".26")))*(1-R(25,64))==1
    for i in range(-3000,3001):
        d=R(i,3000)
        x=abs(d)
        tail=max(R(0),x-R(1,3))
        phi=x*x-tail**2
        diff=(1-d)*d*d-x/8-2*phi/3+7*d/72
        assert diff<=R(19,18)*(1-d)*tail
        if d>=0:
            assert diff==-x*(x-R(1,6))**2+2*tail**2/3
        else:
            assert diff==x*(x-R(1,3))*(x+R(2,3))+2*tail**2/3
            if tail:
                assert R(19,18)*(1-d)*tail-diff==tail*(1-x)*(x+R(23,18))
        stats["tilted"]+=1
    for i in range(1001):
        L=R(i,1000)
        loss=1-max(0,1-2*L)**2/(1-L) if L!=1 else R(1)
        if L<=R(1,2):
            assert loss>=2*L and 5*loss/(31+5*loss)>=5*L/18
        else:
            assert 31*(1-L)/18<=1-5*L/18
        stats["erasure prices"]+=1

def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))/R(len(a))

def kernels(stats,rng):
    for _ in range(220):
        n=rng.randrange(2,13)
        m=rng.randrange(2,11)
        # Sorted finite sample with ties. Integrate quantile coordinates exactly.
        f=sorted(R(rng.randrange(-6,7),18) for j in range(n))
        D=[[abs(x-y) for y in f] for x in f]
        r=[sum(row)/n for row in D]
        L=sum(r)/n
        x2=dot(f,f)
        def poly(k,j):
            return n*(R(2*j+2-n,n)**(k+1)-R(2*j-n,n)**(k+1))/(2*(k+1))
        assert L==2*dot(f,[poly(1,j) for j in range(n)])
        H=dot(f,[2*poly(3,j)-poly(1,j) for j in range(n)])
        assert H==dot(r,[(3*poly(2,j)-1)/2 for j in range(n)])
        K=[[D[i][j]-r[i]-r[j]+L for j in range(n)] for i in range(n)]
        k2=sum(dot(row,row) for row in K)/n
        assert k2+L*L+10*H*H<=2*x2
        assert ((1-R(".325"))*L-R(".24")*H)**2<=R(".75521")**2*x2
        U=[[rng.choice((-1,1)) for j in range(n)] for i in range(m)]
        P=[[dot(x,y) for x in zip(*U)] for y in zip(*U)]
        c2=sum(dot(row,row) for row in P)/n
        response=sum(dot(a,b) for a,b in zip(P,K))/n
        assert response**2<=c2*k2
        # The second term must use the centered distance for arbitrary U.
        t=R(".325")*L+R(".24")*H-response
        assert t*t<=2*(c2+R(".325")**2+R(".24")**2/10)*x2
        gram=[[dot(x,y) for x in U] for y in U]
        assert c2==sum(dot(row,row) for row in gram)/m
        abar=sum(abs(x) for row in gram for x in row)/(m*m)
        signs=[rng.choice((-1,1)) for _ in range(n)]
        mask=[R(rng.randrange(6),5) for _ in range(n)]
        l=sum(mask)/n
        raw=[(1-x)*s for x,s in zip(mask,signs)]
        values=[]
        for row in U:
            z=dot(raw,row)
            a=max(-1,min(1,-z/l)) if l else 0
            test=[v+a*x*w for v,x,w in zip(raw,mask,row)]
            assert abs(dot(test,row))==max(0,abs(z)-l)
            values.append(abs(dot(test,row)))
            stats["cell tests"]+=1
        factor=max(0,1-2*l)**2/(1-l) if l<1 else 0
        assert (sum(values)/m)**2<=factor*abar
        stats["quantiles"]+=1

def j(y):
    return 32/(4+y)**2-1

def h(y):
    return 8*y*y/(4+y)**2

def price(alpha,lam,t,rho,gain,stats,*,reserve=R(0)):
    b=R(".60")-alpha
    W=b+R(".20")
    k=1-3*t/2
    ell=2*q*lam*C
    a=q*lam
    d=ell*ell/(4*a)
    Z=lambda w:k-lam-w
    K=lambda w:(w-t)/6-ell-R(".26")*Z(w)
    assert 0<=2*rho<=alpha<=R(".1") and 0<=t and k>0 and lam>0
    assert Z(W)>=-R(".1") and K(b)<=0 and ell<=(b-t)/6 and 2*(t+d/B)<b
    hp=25*max(0,K(W))**2/(4*a+R("2.24")*max(0,Z(W)))+R(50,3)*max(0,-Z(W))
    hm=max(d/(b-t)**2,(B*t+d)/b**2)
    eta=B-2*max(hp/4,hm*b*b/(R(".36")-2*alpha))
    assert eta>=reserve>=0
    if gain:
        assert eta>0 and 0<gain<=min(R("1.2")*rho-2*rho*rho/eta,
                                     eta*(R(".36")-2*alpha)/2)
    for i in range(501):
        w=W*i/500
        assert R(2,3)*max(0,-Z(w))<=R(50,3)*max(0,-Z(W))*max(w-b,0)**2
        assert max(0,K(w))<=5*max(0,K(W))*max(w-b,0)
        if w<t:
            assert (t-w)*B+d<=hm*(b-w)**2
        else:
            assert max(0,ell-(w-t)/6)**2/(4*a)<=hm*max(0,b-w)**2
        v=R(i,500)
        u=max(0,v-alpha)
        G=(v-R(".60"))**2-2*max(0,alpha-v)
        assert hp*max(u-b,0)**2/4+hm*max(b-u,0)**2 <= (B-eta)*G/2
        stats["prices"]+=1
    return (1-t)/3-B*(b-t)+a*(C*C-R(".0485")),k

def tables(stats):
    A,k=price(R(0),R(".20"),R(0),R(0),R(0),stats)
    assert k==1 and A>R(".2104") and 186*A*A>R("2.867")**2
    print("A",A,"gap",186*A*A-R("2.867")**2)
    for root,params,goal in [
        (100000,(51017,75477,4030,19589,443,472),13905),
        (1000,(51827,75902,0,25854,475,509),13729),
        (200,(54315,77161,0,25280,454,486),13025),
        (100,(57386,78665,0,24673,422,449),12138),
        (100000,(44278,72145,0,27958,0,0),16514),
        (1000,(44976,72489,0,28063,0,0),16309),
        (200,(46574,73274,0,28295,0,0),15476),
        (100,(49435,74725,0,27474,0,0),14419)
    ]:
        z,y,t,lam,rho,g=(R(x,100000) for x in params)
        alpha=(j(y)-g)*(1-z)**2/2
        beta=j(y)-alpha
        A,k=price(alpha,lam,t,rho,g,stats)
        M=beta-alpha-g
        assert 0<z<1 and 0<y<1 and j(y)<1 and M>0 and 2*g<=z*(beta-alpha)
        assert M/alpha==2*z*(2-z)/(1-z)**2
        u=R(1) if g else R(7,9)
        cost=R("2.867")/root+12*rho*rho/k
        divisor=k*u+t/2+M/(2-z)+h(y)-cost
        assert divisor>0
        value=(A-alpha/2-cost)/divisor
        print("unscored",root,u,float(value))
        assert value>R(goal,100000)
        stats["unscored"]+=1
    for k,i,jj,r,d1,d2 in [
        (R(1,100),7760,4340,62375,8601,11091),
        (R(1,20),7490,4250,69453,7303,9534),
        (R(1,10),7490,4250,69453,5507,7313),
        (R(4,35),7490,4250,69453,4957,6617),
        (R(3,20),7490,4250,69453,3499,4738),
        (R(9,50),7430,4340,74189,2174,2982),
        (R(49,250),7230,4430,83811,1406,1943),
        (R(1,5),7200,4470,86018,1205,1669),
        (R(21,100),7150,4590,91259,689,960),
        (R(11,50),7050,4670,97042,151,212),
        (R(221,1000),7030,4670,97725,96,135),
        (R(222,1000),7010,4670,98406,41,57),
        (R(".2227"),7016,4685,98644,2,3)
    ]:
        x,y,s=R(i,10000),R(jj,10000),R(r,10**6)
        a,b=j(x),j(y)-j(x)
        assert a>=R(25,64) and 0<=b<=a and a+b<1
        assert (a-b)*(1-s)**2<=4*(a+b)*s
        vals=[]
        for e in [R(0),(1-B)/2,1-B,R(1)]:
            p=1-e
            cap=min(B,p)*h(x)+min(e,max(0,p-B))*h(y)
            vals.append(R(1,3)-a/2+(a-b)*(1-s)*e/2-cap-R(".002867")*p-k*e)
            stats["endpoints"]+=1
        val=min(vals)
        assert val>(1-k)*R(d1,10**5) and val>(R(7,9)-k)*R(d2,10**5)
        stats["scored"]+=2


if __name__=="__main__":
    stats=Counter()
    local(stats)
    tables(stats)
    kernels(stats,Random(1157510))
    print(dict(stats))

