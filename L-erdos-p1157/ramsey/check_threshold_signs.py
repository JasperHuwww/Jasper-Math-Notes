"""Rational identities for threshold-signs.md, with no asymptotic host generator."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


def F(c):
    return (16+36*c+27*c**2-7*c**3)/(216*(2+c))


def j(x):
    return 32/(4+x)**2-1


def h(x):
    return 8*x**2/(4+x)**2


C=R(".2546")
B=(1+C)/6
L=lambda c:R(".15")*(c*c-c/12-R(1,27))
l=R(".15")*(2*C-R(1,12))
A=R(1,3)-R(".6")*B+L(C)


def thresholds(stats):
    for a,b in product([-1,0,1],repeat=2):
        assert abs(a+b)==abs(a)+abs(b)-abs(a*b)+a*b
        stats["three-value cases"]+=1
    for i in range(-3000,3001):
        d=R(i,3000)
        u=abs(d)
        tail=max(0,u-R(1,3))
        phi=u*u-tail*tail
        assert phi==min(u,R(1,3))**2+R(2,3)*tail
        gap=R(10,9)*(1-d)*tail-((1-d)*d*d-R(2,9)*u-phi/3+d/9)
        assert gap>=0
        if tail:
            assert gap==tail*((R(10,9)*(1-u)+tail**2) if d>0 else (1-u)*(u+R(11,9)))
        stats["tilted values"]+=1
    for i in range(1001):
        c=R(i,1000)
        p0=3*c/(2+c)
        assert c<=p0<=1
        assert (2*p0-p0*p0+c*(3*p0-p0*p0)/2)/6==p0/3
        assert 2+3*c/2-(2+c)*p0==2-3*c/2
        assert F(c)==p0/9+((2-3*c/2)**3-(c/2)**3)/(108*(2+c))
        assert F(c)==(-7*c*c+41*c-46+108/(c+2))/216
        assert F(c)<=R(1,27)+c/12
        stats["integrals"]+=1
    assert R(216,14)>R(51,21)**3
    assert C*C>(1+C)/27+F(C)/3
    assert R(9,14)*(2*C-R(1,27)-R(1,36))>R(".285")
    assert R(9,14)>R(".64") and 1+1/(6*R(".285"))<R("1.59")
    assert R("1.59")*R(".61")<1
    assert l==R(".06388") and l*l<R(".028")*R(".60")/4
    assert R(".6")/6-l-R(".285")*R(".2")<0
    assert R(".8")/6-l<R(".348")*R(".20")
    assert R(".348")**2<R(".21")*R(".6")
    assert 2*(R(".21")/4+R(".028")*R(25,16))<B
    assert A>R(".208858") and 189*A*A>R("2.867")**2
    print("A",A,"gap",189*A*A-R("2.867")**2)


def gram(stats,rng):
    for _ in range(360):
        n=rng.randrange(2,13)
        T=[rng.randrange(-1,2) for _ in range(n)]
        p=R(sum(map(abs,T)),n)
        r=R(sum(T),n)
        D=[abs(t)-p for t in T]
        K=[[x*y+a*b for x,a in zip(T,D)] for y,b in zip(T,D)]
        norm=sum(z*z for row in K for z in row)/(n*n)
        assert norm==p*p*(1+(1-p)**2)+2*r*r*(1-p)**2
        U=[[rng.choice([-1,1]) for _ in T] for _ in T]
        P=[[R(sum(v[i]*v[jj] for v in U),n) for i in range(n)] for jj in range(n)]
        c2=sum(z*z for row in P for z in row)/(n*n)
        response=sum(x*y for row,col in zip(K,P) for x,y in zip(row,col))/(n*n)
        assert response**2<=norm*c2
        if p*p>=c2:
            assert response-r*r<=p*(3-p)/2 and (response<=r*r or
                (response-r*r)**2<=c2*(p*(3-p)/2)**2)
            stats["large masks"]+=1
        stats["joint Gram"]+=1
    for _ in range(2500):
        c,w,v,a=[R(rng.randrange(n+1),1000) for n in (1000,800,1000,100)]
        excess=max(0,c-C)
        eps=R(".285")*excess+R(".64")*excess**2
        D=(1+c)/6+eps
        assert w*D-R(".8")*eps-L(c)<=w*B-L(C)+R(".21")*max(0,w-R(".6"))**2+R(".028")*max(0,R(".5")-w)**2
        t=max(0,v-a)
        g=(v-R(".60"))**2-2*max(0,a-v)
        assert max(0,t-R(".60"))**2<=g and max(0,R(".50")-t)**2<=R(25,16)*g
        stats["price tests"]+=1


def margins(stats):
    for u,n,iz,iy,d in [
        (R(1),100000,527,764,13749),(R(1),1000,533,767,13577),
        (R(1),200,557,779,12877),(R(1),100,588,794,11994),
        (R(7,9),100000,438,719,16344),(R(7,9),1000,445,723,16138),
        (R(7,9),200,474,737,15303),(R(7,9),100,510,755,14251),
    ]:
        z,y=R(iz,1000),R(iy,1000)
        a=j(y)*(1-z)**2/2
        b=j(y)-a
        assert 0<a<=R(".10") and a+b<1 and a<b
        assert b==a*(1+2*z*(2-z)/(1-z)**2)
        charge=R("2.867")/n
        intercept=A+B*a-a/2-charge
        divisor=u+(b-a)/(2-z)+h(y)-charge
        assert divisor>0 and intercept>R(d,100000)*divisor
        print("unscored",u,n,float(intercept/divisor))
        stats["unscored margins"]+=1
    for k,i,jj,r,d1,d2 in [
        (R(1,100),776,434,62375,8561,11039),
        (R(1,20),746,424,70227,7266,9485),
        (R(1,10),746,424,70227,5473,7268),
        (R(4,35),746,424,70227,4924,6573),
        (R(3,20),746,424,70227,3469,4697),
        (R(9,50),737,429,74850,2146,2944),
        (R(49,250),723,443,83811,1380,1908),
        (R(1,5),720,447,86018,1180,1635),
        (R(21,100),709,454,91855,666,927),
        (R(11,50),699,462,97616,129,180),
        (R(221,1000),703,467,97725,74,103),
        (R(222,1000),701,467,98406,18,26)
    ]:
        x,y,s=R(i,1000),R(jj,1000),R(r,10**6)
        a,b=j(x),j(y)-j(x)
        assert a>=R(".39") and 0<=b<=a and a+b<1
        assert (a-b)*(1-s)**2<=4*(a+b)*s
        vals=[]
        for e in [0,(1-B)/2,1-B,R(1)]:
            p=1-e
            cap=min(B,p)*h(x)+min(e,max(0,p-B))*h(y)
            vals.append(R(1,3)-a/2+(a-b)*(1-s)*e/2-cap-R(".002867")*p-k*e)
            stats["endpoints"]+=1
        val=min(vals)
        assert val>(1-k)*R(d1,10**5) and val>(R(7,9)-k)*R(d2,10**5)
        print("score",k,float(val/(1-k)),float(val/(R(7,9)-k)))
        stats["scored margins"]+=2


if __name__=="__main__":
    stats=Counter()
    thresholds(stats)
    gram(stats,Random(1157489))
    margins(stats)
    print(dict(stats))
