"""Worst monotone error budgets for finite-planes.md."""
from fractions import Fraction as F
from check_shifted_bounds import lower
from check_plane_repair import P, HMIN, D, A, prices

def check():
    n=2**15
    p=F(327,1000)
    assert F(1,2)-F(5,9)*A-F(7,n-4)>p
    eta=F(4,n-4)
    loss=F(210*83,4*320)*F(8,637)*(3*eta/2+eta**2)/(1-eta)
    assert min(lower(p),lower(F(1,2)))-loss>A
    print("line loss",loss, "remaining gap", lower(p)-loss-A)
    assert F(1,5)-F(14,n)>HMIN
    assert F(3,10)-F(7,n)>P
    b=F(42,64)*(4*D)**2
    cost=2*(F(42,64)*(1-F(4,n))-6*(F(11,32)-P+b)-b)
    assert cost>A
    print("quadratic cost",cost)
    adjusted=F(3111,10000)
    assert A+F(21,8*n)<=adjusted
    prices(adjusted)
    err=F(31*45*2*16*16*67,4*5*155*1000)*F(n,n-16)
    assert err<16
    clean=F(27,1000)*sum(4**i for i in range(5))*F(n,n-16)
    assert clean<10 and F(72,155)*clean<5
    assert F(11*31*67,155*1000)*F(n,n-1)<1
    assert F(62377,200000)-F(21,n)>A
    print("seed budget left",F(62377,200000)-F(21,n)-A)
    assert F(12*106,4096)/(1-F(7,n))<A
    q=n//16
    value=33+F(12*(q-1)*(q-2)*(106*q-4),(n-1)*(n-2)*(n-4))
    print("finite score at dimension 15",value)

if __name__=="__main__":
    check()
