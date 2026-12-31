"""Rational endpoint checks for horizontal-percent.md, independent sign margins."""
from fractions import Fraction as Q
import check_horizontal_residual as scalar


def envelopes():
    u=Q(1,10**7)
    for t0,weight,lbound in [(Q(".011"),Q(".00008"),Q(".041")),(Q(1,45),Q(".00004"),Q(".041"))]:
        l=lbound+u
        t=t0+15*weight if t0<Q(".02") else t0
        s=1-t
        assert lbound**2/2>10*weight
        assert s-u-l-Q(".4")>l+2*t+Q(".4")
        assert s*s/4-u*(1+2*u)/2 > 3*weight+(l+2*t)*l
        if t0<Q(".02"):
            r1=6*weight/(s-4*(l+2*t))
            r2=6*weight/(s-4*(Q(".000662")+2*t))
            assert r1<Q(".000662") and r2<Q(".000542")
            assert 2*t+r2<Q(".025") and 2*t+2*r2<Q(".0255")
            assert Q(".01265")**2>2*weight
            assert s-11*Q(".0085")-3*Q(".01265")-Q(".05")>Q(".8")
            for v in (Q(".0085"),Q(".0255")):
                assert 4*v+2*(1+2*u)*Q(".000542")/v<Q(".1878")
            assert Q("2.06")*(s-(1+3*u)/2)>1
            print("percent chart degree caps", r1,r2)
        else:
            assert 6/(s-4*Q(".086"))<=10 and l+2*t<Q(".086")
            assert 2*t+10*weight<Q(".045") and 6/(s-4*Q(".045"))<=8
            assert Q(".009")**2>=2*weight
            assert s-11*Q(".005")-3*Q(".009")-Q(".09")>Q(".8")
            assert Q(".82")+16*(1+2*u)*weight/Q(".005")<Q(".949")
            assert Q(2,45)-154*weight>Q(".038")
            assert 16*(1+2*u)/Q(".038")<422
            assert Q("2.1")*(s-Q(".5"))>1
            print("arc upper endpoint slope bound",-616+422)
        assert Q(".72")-(1+3*u)/2>Q(".2")


def spatial():
    u=Q(1,10**7)
    b=Q(".01")
    s2=Q(".00010001")
    assert (1+u)*b*(b+2*u)<s2
    assert 2*b*(1+u)+b**3<Q(".02001")
    assert Q(".02001")*u/Q(".001")**2<Q(".00201")
    assert 55/(1-16*b)<66
    assert 132*s2/Q(".09")<Q(".147")
    assert 1-b-Q(".011")-2*Q(".09")==Q(".799")
    assert s2/(2*Q(".799")*Q(".00008"))<Q(".783")
    assert 1-Q(".783")-Q(".147")-Q(".00201")>Q(".06")
    assert Q(".06")*(Q(".9878")-u)>u*(1+u**2)*(1+u)
    assert Q(".25")-Q("1.25")*Q(".000317")-4*u>2*(Q(".0122")+u)
    print("minimum pole proportion", 1-Q(".783")-Q(".147")-Q(".00201"))


def horizontal():
    u=Q(1,10**7)
    b=Q(".01")
    c=Q(".0049")
    assert Q(".5")+c*(1+(1+u*u)/(1-u))+Q("1.01")*u<Q(".511")
    assert (1-b)*(1+u-u*u)/((1-u)*(1-u*u))+c<Q("1.01")
    assert Q("1.02")*c-b/2+Q("1.46")*u<0
    assert 2*c*2*4==Q(".0784") and 2*c*3*8==Q(".2352")
    for p in (10**7,10**7+19,10**8+7,10**10+19,10**15,10**25):
        x=Q(1,2*p)-c/p**2
        w=scalar.bound(p,x,(1-b)*p*p)
        assert w is not None and w<0
        for j in (1,2,3):
            assert (2*p)**j*(1+2*c*j/p)*x**j<1
            assert (2*p)**j*x**j==(1-2*c/p)**j
    print("six trials, 18 full and 18 deletion comparisons")


if __name__=="__main__":
    envelopes()
    spatial()
    horizontal()
