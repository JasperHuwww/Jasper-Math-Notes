"""Exact margins at k=18. No floating point input and no branch log dependency."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from run_eighteen_five import params

rho=Q(204,245)
base={7:Q(3,4),8:Q(3,4),9:Q(5,7),10:Q(2,3)}
cost={7:Q(13,72),8:Q(1,4),9:Q(2,5),10:Q(7,12)}
rows=[tuple(map(int,s.split())) for s in
      Path(__file__).with_name('eleven-five-counts.txt').read_text().splitlines()]


def price(a):
    if not a:
        return Q(0)
    return min(rho,Q(a,a+1),Q(13,16) if a==5 else 1)


def small():
    for m,p in base.items():
        v=17-m
        for a in range(1,v+1):
            surcharge=price(a)-p
            if m==7:
                assert surcharge<=Q(a,72)
            if m==8:
                assert (a>=4 or surcharge<=0) and surcharge<=Q(1,12)
            if m in (9,10):
                assert surcharge<=cost[m]*comb(a,2)/comb(v,2)
        double=[(a,(rho+price(a))/2-p) for a in range(12-m)]
        for a,c in double:
            if c>0:
                assert 2*a-1>11-m
            assert c<=cost[m]
        selected=[(rho*(2*A+m+R)-2*A-p*R,A,R)
                  for i,d,A,C,a,R,w in rows if i==m and 2*A>=5*m]
        assert selected and min(selected)[0]>=cost[m]
        print('small',m,*min(selected),cost[m],min(selected)[0]-cost[m])


def upper(m,R):
    if m==11:
        return Q(2*R,3)+Q(1,3)
    if m==12:
        return Q(2*R,3)+Q(1,6)
    if m==13:
        # Either one full four-set or at most one triple and up to three
        # two-sets incident to the fourth vertex, or only small sets.
        return max([Q(2*R,3)]+([Q(4,5)+Q(R-1,2),Q(3,4)+Q(2*min(3,R-1),3)+Q(max(R-4,0),2)] if R else []))
    if m==14:
        return max(Q(2*R,3),Q(3,4)+Q(R-1,2)) if R else Q(0)
    if m==15:
        return Q(R,2)+Q(bool(R),6)
    if m==16:
        return Q(R,2)
    assert m==17
    return Q(0)


def large():
    for m,(P,bonus,limit) in params.items():
        cases=[]
        for A in range((5*m+1)//2,1+min(comb(m,2),6*(m-2)+1)):
            for R in range(m*m-2*A-m+1):
                if 2*A-5*m+bonus>P*R:
                    continue
                total=2*A+m+R
                cases.append((rho*total-2*A-upper(m,R),A,R))
        margin,A,R=min(cases)
        print('large',m,len(cases),margin,A,R)
        assert margin>=0


if __name__=='__main__':
    small()
    large()
