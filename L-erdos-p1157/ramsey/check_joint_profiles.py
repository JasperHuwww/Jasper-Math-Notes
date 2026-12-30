"""Exact price and deletion certificates for joint-profiles.md."""
from collections import Counter
from fractions import Fraction as R
from random import Random


def h(x):
    return 8*x*x/(4+x)**2


def j(x):
    return 32/(4+x)**2-1


B = R(".210852")
C = R(".265")
assert (36*C-1)**2<73 and (36*(6*B-1)-1)**2>73
assert (1+7/(72*C))/(1-1/(36*C))<R("1.53")
assert R("1.53")*R(".65")<1


def price(p,g,v,a,b):
    return min(g,p)*max(0,v-a)+min(1-p,max(0,p-g))*max(0,v-a-b)


def cases(stats,rng):
    for _ in range(5000):
        p,g,x,y,v,a,b=[R(rng.randrange(101),100) for _ in range(7)]
        x,y=x*p,y*(1-p)
        b*=1-a
        H=price(p,g,v,a,b)
        assert v*min(x,g+y)-a*x-b*y<=H
        assert H<=g*max(0,v-a)+(1-p)*max(0,v-a-b)
        assert H<=price(p,B,v,a,b)+(1-a)*max(0,g-B)
        stats["price tests"]+=1
    for i in range(19):
        for l in range(501):
            a=R(i,100)
            v=R(l,500)
            assert max(0,v-a-R(".6"))**2 + 2*max(0,a-v)<=(v-R(".6"))**2
            stats["profile shifts"]+=1


def unscored(stats):
    for u,n,iz,iy,d in [
        (R(1),100000,531,765,13612),
        (R(1),1000,535,769,13439),
        (R(1),200,559,779,12739),
        (R(1),100,590,794,11855),
        (R(7,9),100000,441,722,16178),
        (R(7,9),1000,448,725,15972),
        (R(7,9),200,478,738,15136),
        (R(7,9),100,514,756,14083),
    ]:
        z,y=R(iz,1000),R(iy,1000)
        a=j(y)*(1-z)**2/2
        b=j(y)-a
        assert b==a*(1+2*z*(2-z)/(1-z)**2)
        assert 0<a<=R(".18") and a+b<1 and a<b
        J=h(y)
        charge=R("2.867")/n
        intercept=R(1,3)-B*(R(".60")-a)-a/2-charge
        divisor=u+(b-a)/(2-z)+J-charge
        print("unscored",u,n,iz,iy,float(intercept/divisor))
        assert divisor>0 and intercept>R(d,100000)*divisor
        stats["unscored margins"]+=1


def scored(stats):
    for k,i,l,r,d1,d2 in [
        (R(1,100),776,434,62375,8523,10991),
        (R(1,20),746,424,70227,7232,9441),
        (R(1,10),746,424,70227,5442,7226),
        (R(4,35),746,424,70227,4893,6532),
        (R(3,20),746,424,70227,3441,4659),
        (R(9,50),737,429,74850,2121,2910),
        (R(49,250),723,443,83811,1357,1875),
        (R(1,5),720,447,86018,1157,1603),
        (R(21,100),709,454,91855,644,896),
        (R(11,50),699,462,97616,108,151),
        (R(221,1000),703,467,97725,53,75)
    ]:
        x,y,s=R(i,1000),R(l,1000),R(r,10**6)
        a,b=j(x),j(y)-j(x)
        assert a>=R(".35") and 0<=b<=a and a+b<1
        assert (a-b)*(1-s)**2<=4*(a+b)*s
        lower=[]
        for e in [0,(1-B)/2,1-B,R(1)]:
            p=1-e
            F=min(p*h(x),B*h(x)+min(e,p-B)*h(y))
            assert F==min(B,p)*h(x)+min(e,max(0,p-B))*h(y)
            lower.append(R(1,3)-a/2+(a-b)*(1-s)*e/2-F-R(".002867")*p-k*e)
            stats["linear endpoints"]+=1
        J=min(lower)
        print("score",k,"at",lower.index(J),float(J/(1-k)),float(J/(R(7,9)-k)))
        assert J>(1-k)*R(d1,10**5) and J>(R(7,9)-k)*R(d2,10**5)
        stats["scored margins"]+=2


if __name__=="__main__":
    stats=Counter()
    cases(stats,Random(1157487))
    unscored(stats)
    scored(stats)
    print(dict(stats))
