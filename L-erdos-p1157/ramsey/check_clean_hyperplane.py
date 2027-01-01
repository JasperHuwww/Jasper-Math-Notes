"""An exact interval cover for clean-hyperplane.md. Python 3.9 or later."""
from fractions import Fraction as F
from math import prod

def avoid(r,e):
    return prod(max(0,1-2**i*e) for i in range(r))

def outside(e):
    t=(F(1,16)-F(3,2)*e+5*e**2 if e<=F(1,32)
       else F(21,1024)-F(37,32)*(2*e-F(1,16)))
    return 7*e-28*e**2-F(56,9)*e**3+14*e*t

def inside(b):
    return max(0,F(159,4096)-F(21,4)*b)

def certify(l,u):
    # The upper endpoint gives the weakest clean-space term.
    rate=F(12,155)*avoid(5,u)
    slope=F(203,16)*u
    def clean(b):
        y=max(0,1-32*(u-b))
        return rate*min(6,15*y/(1+y))
    # Locate a split only for efficiency. Each certificate needs just its final split.
    lo,hi=F(0),u
    if clean(0)>=inside(0):
        b=F(0)
    else:
        for i in range(19):
            m=(lo+hi)/2
            if clean(m)<inside(m):
                lo=m
            else:
                hi=m
        b=max(hi,u-F(1,32))
    assert max(0,u-F(1,32))<=b<=u
    val=clean(b)
    if b:
        val=min(val,inside(b))
    base=min(outside(l),outside(u))
    if l<=F(1,32)<=u:
        base=min(base,outside(F(1,32)))
    return max(base+min(val-slope*b-7*b*b,clean(u)-slope*u-7*u*u),7*l-35*l*l+val)

def main():
    threshold=F(11,50)
    # The nonspanning comparison inside H is linear after the product estimate.
    for x in (0,F(159,512*21)):
        assert F(1056,155*19)*(1-63*x)>=F(159,512)-21*x
    end=F(1,25)
    assert (9*F(67,100)-2)/7>F(69,100)**2+F(31,100)**2
    assert min(3*x-6*x*x for x in (F(15,100),F(31,100)))>F(31,100)
    assert min(7*x-35*x*x for x in (end,F(15,100)))>threshold
    assert min(F(9,10)-F(9,5)*F(37,100),F(67,100)*F(33,100),F(37,100)*F(63,100))>threshold
    assert 42-168*end>=35 and F(609,16)**2<4*F(105,2)*7
    cuts=[(F(0),end,0)]
    worst=(F(2),0,0)
    n=0
    depth=0
    while cuts:
        l,u,k=cuts.pop()
        v=certify(l,u)
        if v>=threshold:
            n+=1
            worst=min(worst,(v,l,u))
            depth=max(depth,k)
        else:
            assert k<20,(l,u,v)
            m=(l+u)/2
            cuts.extend([(l,m,k+1),(m,u,k+1)])
    assert n==22 and depth==7
    assert (33+threshold)/13122==F(1661,656100)
    assert (33+threshold)/F(17055,512)==F(425216,426375)
    print("verified intervals",n,"depth",depth,"weakest",worst)
    print("lower fraction",float(F(425216,426375)))

if __name__=="__main__":
    main()
