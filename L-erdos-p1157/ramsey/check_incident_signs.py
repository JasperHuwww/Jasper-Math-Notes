"""Exact coefficient and local checks for incident-signs.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random

C=R(".2546")
B=(1+C)/6
half=R(1,2)
base=R(".60")
fudge=R(".285")
slope=R(".64")


def local(stats):
    for sf,sa,sh,A,V in product((-1,1),repeat=5):
        a,b,h=R(sf+sh,2),R(sa+sf,2),R(sh+sa,2)
        I=int(sf==sa==sh)
        assert a-b==R(sh-sa,2)
        assert a-h==R(sf-sa,2)
        assert abs(b)+2*abs(h)<=2*(1-abs(a))+3*I
        assert (2*A+V)*b+(A+2*V)*h<=3*(1-abs(a))+6*I
        assert A*(a+b+h)-A*(2*b+h)==A*(a-b)
        assert V*(a+b+h)-V*(b+2*h)==V*(a-h)
        assert abs(A+V)==1+A*V
        stats["signed cases"]+=1
    assert (1-R(".52")**2*R(2,3))>0
    assert (R(4,3)-R(".52")**2*R(2,3))**2<R(4,3)
    assert (1-base/4-R(".27"))**2>R(1,3)
    assert 2*(1-base)<1-R(".27")*base
    rng=Random(1157494)
    for _ in range(500):
        n=rng.randrange(2,15)
        m=rng.randrange(2,10)
        T=[rng.choice((-1,1)) for j in range(n)]
        U=[[rng.choice((-1,1)) for j in range(n)] for i in range(m)]
        Y=[R(rng.randrange(13),12) for i in range(m)]
        dot=lambda u,v:R(sum(x*y for x,y in zip(u,v)),n)
        s=[1 if dot(u,T)>=0 else -1 for u in U]
        lhs=sum(y*abs(dot(u,T)) for y,u in zip(Y,U))**2
        gram=sum(y*z*i*j*dot(u,v) for y,i,u in zip(Y,s,U) for z,j,v in zip(Y,s,U))
        excess=sum(max(0,abs(dot(u,v))-R(1,3)) for u in U for v in U)
        assert lhs<=gram<=sum(Y)**2/3+excess
        stats["marked Gram"]+=1


def certify(params,counts):
    z,y,t,lam,s,mu=[R(v,1000) for v in params]
    j=32/(4+y)**2-1
    h=8*y*y/(4+y)**2
    a=j*(1-z)**2/2
    b=base-a
    beta=j-a
    assert 0<z<1 and 0<y<1 and 0<a<=R(".10") and a<beta
    assert beta/a==1+2*z*(2-z)/(1-z)**2
    assert h==y*(4-y)/(4+y)-j*y
    L=lambda c:R(3,4)*lam*(c*c-c/12-R(1,27))
    l=R(3,4)*lam*(2*C-R(1,12))
    w0=t+s
    W=b+R(".20")
    Z=lambda w:1-R(3,2)*t-s/2-mu-lam-w
    k=lambda w:(w-t)/6-l-fudge*Z(w)
    assert min(lam,Z(W))>0 and w0<b and k(b)<0 and l<=(b-t)/6
    Kp=(5*max(0,k(W)))**2/(3*lam+4*slope*Z(W))
    d=(s/6-l)**2/(3*lam)
    assert 2*(w0+d/B)<b
    Km=max(d/(b-w0)**2,(B*w0+d)/b**2)
    assert 2*max(Kp/4,Km*b*b/(base**2-2*a))<B
    assert mu>0 or s==0
    penalty=(s*R(".52")/6)**2/(4*mu) if mu else 0
    assert 1-R(3,2)*t-s/2>0
    rng=Random(sum(params))
    for _ in range(300):
        w=W*R(rng.randrange(1001),1000)
        c=R(rng.randrange(1001),1000)
        diff=c-C
        ep=(fudge*diff+slope*diff**2 if diff>=0 else 0)+R(rng.randrange(1001),1500)
        D=(1+c)/6+ep if w>=w0 else 0
        left=(w-w0)*D+s*(1+c)/6-(Z(w0))*ep-L(c)
        right=(w-t)*B-L(C)+Kp*max(w-b,0)**2+Km*max(b-w,0)**2
        assert left<=right
        v=R(rng.randrange(1001),1000)
        u=max(0,v-a)
        g=(v-base)**2-2*max(0,a-v)
        assert Kp*max(u-b,0)**2/4+Km*max(b-u,0)**2<=B*g/2
        counts["prices"]+=1
    counts["interval certificates"]+=1
    def threshold(root,upper):
        b0=R("2.867")/root
        num=(1-t)/3-B*(b-t)+L(C)-a/2-penalty-b0
        den=(1-R(3,2)*t-s/2)*upper+t/2+s/2-s*R(".27")/6+(beta-a)/(2-z)+h-b0
        assert min(num,den)>0
        return num/den
    return threshold


def main():
    stats=Counter()
    local(stats)
    data=[
        (100000,1,(502,752,95,109),".13808"),
        (1000,1,(522,761,90,112),".13622"),
        (200,1,(549,775,0,241),".12891"),
        (100,1,(579,789,0,235),".12006"),
        (100000,R(7,9),(438,719,0,269),".16373"),
        (1000,R(7,9),(445,723,0,266),".16166"),
        (200,R(7,9),(474,737,0,258),".15328"),
        (100,R(7,9),(510,755,0,249),".14272"),
        (100000,1,(502,752,56,120,50,22),".13779")]
    for root,cap,par,target in data:
        value=certify(par+(0,)*(6-len(par)),stats)(root,cap)
        assert value>R(target)
        print(root,cap,target,"strict rational gap",value-R(target))
        stats["deletion margins"]+=1
    print(dict(stats))


if __name__=="__main__":
    main()
