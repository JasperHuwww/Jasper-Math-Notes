"""Exact endpoint and dual tests for nested-hinges.md."""
from collections import Counter
from fractions import Fraction as R
from random import Random
from check_cell_gini import B,j,h,price

# k0, r,s,m,n, pair parameter, two strict fractions.
SCORED=[
    (".01",621089,397015,518862,999999,5491779,8780,11321),
    (".05",607092,391935,521532,999999,6106585,7486,9771),
    (".10",607092,391937,521524,999999,6106632,5699,7568),
    ("4/35",607108,391927,521504,999999,6105490,5152,6877),
    (".15",606484,392535,521753,999999,6155452,3703,5014),
    (".18",586110,414136,534455,988301,7874197,2347,3219),
    (".196",577873,424020,551385,960524,8728317,1552,2145),
    (".20",576175,427548,552973,956047,8939325,1345,1862),
    (".21",570560,432946,565332,940055,9480477,813,1131),
    (".22",567946,438176,582999,911755,9977268,259,362),
    (".221",566077,439886,580024,920169,10052591,202,283),
    (".222",565429,440655,579120,919106,10109495,145,204),
    (".2227",565089,441029,580455,918091,10146615,106,148),
    (".223",564308,441094,578693,919210,10172959,88,124),
    (".224",564848,441378,583740,913106,10209750,31,44),
    (".2245",566605,440906,590467,902453,10206330,2,3),
    (".22453",564581,441178,585998,910908,10237617,1,1),
]
# root of reciprocal exponent, z,y,t,lambda,rho,gain,reserve and strict fraction.
PLAIN=[
    (100000,50991,75255,4456,18792,458,492,7283,13907),
    (1000,51825,75744,434,25172,474,508,5306,13730),
    (200,54293,76937,0,25316,451,482,5830,13026),
    (100000,43735,71448,0,27857,0,0,10988,16518),
    (1000,44156,71731,0,27925,0,0,9295,16312),
]

def tests(stats):
    U=(1-B)/2
    P=[R(0),B,1-U,R(1)]
    for key,i1,i2,i3,i4,i5,v1,v2 in SCORED:
        k=R(key)
        r,s,m,n=(R(x,10**6) for x in (i1,i2,i3,i4))
        l=R(i5,10**8)
        d=2*m+r
        f=2*n+s
        a=(1-r+m*m)/d
        J=r*r/d
        b=(1-s+n*n)/f-a-B*(n-m)**2/(B*f+U*d)
        H=s*s/f
        assert R(25,64)<=a and 0<=b<=a and a+b<1
        assert 0<H<=J and min(r,s,m,n)>0
        assert 0<=l<=1 and (a-b)*(1-l)**2<=4*(a+b)*l
        values=[]
        slopes=[]
        for p in P:
            X=min(p,B)
            Y=min(1-p,max(R(0),p-B))
            assert Y*B<=U*X
            cap=X*J+Y*H
            if values:
                slopes.append((cap-oldcap)/(p-oldp))
            oldcap=cap
            oldp=p
            e=1-p
            values.append(R(1,3)-a/2+(a-b)*(1-l)*e/2-cap-R(".002867")*p-k*e)
            stats["endpoints"]+=1
        assert slopes==[J,H,-H]
        val=min(values)
        assert val>(1-k)*R(v1,10**5) and val>(R(7,9)-k)*R(v2,10**5)
        stats["scored"]+=2
        print("score",k,"lower bounds",float(val/(1-k)),float(val/(R(7,9)-k)))
        for i in range(251):
            p=R(i,250)
            X=min(p,B)
            Y=min(1-p,max(R(0),p-B))
            assert B*Y<=U*X
            for v in [R(0),a,a+b,R(1),R(1,2),p]:
                assert d*(v-a)==v*v+r*(1+v)-1-(v-m)**2
                t=b+a
                gap=(1-s+n*n)/f-t
                assert f*(v-t)==v*v+s*(1+v)-1-(v-n)**2+f*gap
                assert X/d*(v-m)**2+Y/f*(v-n)**2>=Y*gap
                stats["square comparisons"]+=1

def unscored(stats):
    for root,*params,target in PLAIN:
        z,y,t,lam,rho,g,reserve=(R(x,100000) for x in params)
        m=(4-y)/(4+y)
        delta=reserve*(m-R(".60"))**2/(2*(1+reserve))
        alpha=(j(y)-delta-g)*(1-z)**2/2
        beta=j(y)-delta-alpha
        M=beta-alpha-g
        assert M>0 and 2*g<=z*(beta-alpha) and alpha+beta<1
        assert 0<z<1 and 0<y<1 and M/alpha==2*z*(2-z)/(1-z)**2
        A,k=price(alpha,lam,t,rho,g,stats,reserve=reserve)
        cap=R(1) if g else R(7,9)
        b0=R("2.867")/root+12*rho*rho/k
        divisor=k*cap+t/2+M/(2-z)+h(y)-b0
        assert divisor>0
        val=(A-alpha/2-b0)/divisor
        assert val>R(target,100000)
        print("unscored",root,cap,float(val))
        r=1-m*m+2*m*m-2*m*j(y)
        r/=1+j(y)
        assert 2*m+r==2 and r*r/2==h(y)
        for i in range(301):
            v=R(i,300)
            assert reserve*max(0,v-R(".60"))**2/2+(v-m)**2/2>=delta
            stats["reserves"]+=1
        stats["unscored"]+=1

def events(stats):
    rng=Random(1157514)
    for _ in range(250):
        V=[R(rng.randrange(101),100) for _ in range(rng.randrange(2,17))]
        r=R(rng.randrange(1,100),100)
        m=R(rng.randrange(1,100),100)
        a=(1-r+m*m)/(2*m+r)
        w=[R(rng.randrange(7),6) for v in V]
        n=len(V)
        d=sum(w)/n
        h0=sum(x*v for x,v in zip(w,V))/n
        q=sum(x*v*v for x,v in zip(w,V))/n
        residual=d-q-(d+h0)**2/4
        err=sum(x*(v-m)**2 for x,v in zip(w,V))/n
        assert r*r-(2*m+r)*(h0-a*d)-err==residual+((d+h0)/2-r)**2
        stats["event identities"]+=1

if __name__=="__main__":
    stats=Counter()
    tests(stats)
    unscored(stats)
    events(stats)
    print(dict(stats))

