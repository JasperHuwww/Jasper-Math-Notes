"""Rational bounds for the two approximations in three-volumes section 8."""
from fractions import Fraction as Q


def poly(S,m=0):
    c=[Q(1)]
    for i in S:
        c=[(x-i*y)/(1+Q(i,3)) for x,y in zip(c+[0],[0]+c)]
    return [Q(0)]*m+[(-3)**m*x for x in c]


K=poly([1,2,3,-5,24])
M=poly([1,2,3,-Q(17,4)],3)
J=poly(range(1,10),3)


def value(c,t):
    return sum(a*t**i for i,a in enumerate(c))


def majorant(c,t):
    return sum(abs(a)*t**i for i,a in enumerate(c))


def scalar():
    for c,u in [(K,47),(M,609),(J,12079)]:
        assert value(c,Q(-1,3))==1 and value(c,1)==0
        assert majorant(c,1)<=2*u
        print("half coefficient norm",majorant(c,1)/2)
    limits=[Q(216,1000),Q(48,1000),Q(12,100)]
    def test(t,matched):
        k=value(K,t)
        m=value(M,t) if matched else 0
        j=value(J,t) if matched else 0
        return abs(k),abs(m),abs(j-k)
    cases=[(Q(b,d),True) for d in range(1,100) for b in (1,-1)
           if b==1 or d>=4]
    cases+=[(Q(b,3*d),False) for d in range(1,34) for b in (1,-1)
            if b==1 or d>=2]
    for i,v in enumerate(limits):
        best=max((test(t,a)[i],t,a) for t,a in cases)
        assert best[0]<=v
        print("maximum",best)
    t=Q(1,100)
    for a,v in zip([majorant(K,t),majorant(M,t),majorant(K,t)+majorant(J,t)],limits):
        assert a<=v
    k,m,r=limits
    cost=4+47+r*48*(1+k)+r*656*(k+m)+12126*m*m
    assert cost<108
    print("cases",len(cases),"cost",cost)
    def bound(d):
        return d*(4*d-1)/3+d*(1-d)*(1-2*d)/1296
    assert bound(Q(1,4))==Q(1,13824)
    assert bound(Q(24979,100000))>=Q(2,1000000)


if __name__=="__main__":
    scalar()
