"""Exact price and activation arithmetic for baseline-deficit.md."""
from fractions import Fraction as R
from random import Random
from collections import Counter
from itertools import product

A=R(1513,6912)
d0=2*A-R(1,12)
j=32/(4+d0)**2-1
p0=R(3,4)
f=lambda d:d*(4-d)/(4+d)

def prices(stats):
    assert d0==R(1225,3456) and j==R(155733551,226472401)
    for alpha in (R(3,5),j):
        assert R(5,2)*alpha>=1/p0 and R(5,4)*alpha<=1
        assert alpha-(4*A-R(2,3))/(5*p0**2)>=R(1,2)
        assert 3*alpha/2-1/(5*p0)>=R(19,30)
        for k,r in product(range(75,101),range(101)):
            p=R(k,100)
            h=(1-p)*r/100
            t=p-R(2,3)
            x0=(4*A+t-h)/5
            D0=2*A-t-3*h/2
            value=(4*A+t)/(5*p)-alpha*(2*A-t)+(3*alpha/2-1/(5*p))*h
            assert value==x0/p-alpha*D0
            for x in (x0,R(0),p):
                y=min((5*x-3*t)/2-h,A+5*(x-t-h)/4)
                assert x/p-alpha*y>=value
                if x==x0:
                    assert y==D0
                stats["price evaluations"]+=1
    for i in range(1001):
        d=R(i,1000)
        assert d**2<=d/3+max(0,d-R(1,3))
        assert f(d)<=f(d0)+j*(d-d0)
        c=6*(A+d/4)-1
        assert 36*c>1 and (36*c-1)**2>=73+1728*d
        stats["tangents"]+=1

def activation(stats,rng):
    for _ in range(400):
        # Synthetic posterior columns, testing just the finite inequalities.
        count=2*rng.randint(1,10)
        values=sorted(R(rng.randint(-9,9),10) for k in range(count))
        xi=(values[count//2-1]+values[count//2])/2
        a={1:R(0),-1:R(0)}
        b=a.copy()
        budget=cost=R(0)
        for k,v in enumerate(values):
            s=1 if 2*k>=count else -1
            q=(1-s*v)/2
            C=R(rng.randrange(16),10)
            B=[R(rng.randrange(-10,11),10) for _ in range(5)]
            # Force -s*y>=B independently on each row of the opposite branch.
            Y=[-s*(r+(1-r)*rng.randrange(11)/10) for r in B]
            y=sum(Y)/len(Y)
            T=min(1,max(0,s*y-C))
            cost+=abs(v-xi)*T/count
            a[s]+=q*T/count
            b[s]+=(1-q)*T/count
            budget+=q*sum(max(0,-r-C) for r in B)/(count*len(B))
            assert abs(v-xi)<=2*(1-q)
            stats["opposite branches"]+=1
        assert sum(a.values())<=budget
        assert cost<=2*sum(b.values())
        if b[1]**2<=2*a[1] and b[-1]**2<=4*a[-1]:
            assert cost**2<=24*budget
            stats["activation feasible"]+=1

def margins():
    gap=(4*A+R(1,12))/(5*p0)-(R(3,5)*d0+f(d0))/2
    improved=gap+R(19,30)*R(1,18)
    assert gap==R(778619,780140160) and improved==R(5645599,156028032)
    assert R(1,2)-R(19,30)*R(2,9)>0
    for d,root,cut in [(gap,10000,R("3.95e-9")),(improved,100,R("4.40e-7"))]:
        excess=d-R("2.867")/root
        assert excess>0
        assert excess**2/32>4*cut
        print("gap",d,"cut slack",excess**2/128-cut)

if __name__=="__main__":
    stats=Counter()
    prices(stats)
    activation(stats,Random(1157505))
    margins()
    print(dict(stats))
