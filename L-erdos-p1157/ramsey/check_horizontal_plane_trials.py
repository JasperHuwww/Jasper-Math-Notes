"""Rational comparisons for horizontal-ovoids §8, using the plane counts."""
from fractions import Fraction as Q
import check_horizontal_joint as joint
import check_horizontal_residual as residual


def run():
    for p,x_str,counts in [
        (3,".195921",[5,5,5]),
        (5,".105971",[9,89,840]),
        (7,".074030",[13,182,2464]),
        (11,".046028",[21,472,10254]),
        (13,".038797",[25,664,17124])
    ]:
        x=Q(x_str)
        cap=17 if p==5 else p*(p-1)
        if p==3:
            result=max(joint.verify(p,x,Q(369,944),Q(146,3687),cap))-1
        else:
            result=residual.bound(p,x,cap)
        assert result is not None and result<0
        assert x<Q(1,2*p)+Q(9,10*p**3)
        assert counts==[1//(x**(j if p>=5 else 1)) for j in range(1,4)]
        print("trial",p,x,counts,float(result))
    tests=[]
    for p in range(13,101,2):
        x=Q(1,2*p)+Q(3,4*p**3)
        result=residual.bound(p,x,p*(p-1))
        assert result is not None and result<0
        tests.append((result*p*p,p))
    print("uniform",len(tests),"worst scaled excess",float(max(tests)[0]),max(tests)[1])
    z=sum(map(Q,[".516",".275",".256",".001",".013"]))+Q(".72")**2/Q("3.6")+Q(".19")**2/Q("1.8")
    assert z<Q("1.23")
    for c,d in [(Q(3,4),1),(Q(0),3)]:
        assert Q("1.23")-Q(".988")*c-Q(d,2)<0
    print("final constant",z)


if __name__=="__main__":
    run()
