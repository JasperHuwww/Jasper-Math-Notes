"""NUMERICAL EVIDENCE: effect of theta>1/8 and of a 1/sqrt2 aggregated-Cauchy factor."""
import math, sys
import explore
from explore import worst
def ex(h,b0,thetas,**kw):
    return worst(math.sqrt(4*h),b0,thetas=thetas,nalpha=150,NU=160,ND=100,nang=9,amax=0.99,**kw)
def suph(b0,thetas,lo=5e-6,hi=2e-4):
    for _ in range(18):
        mid=math.sqrt(lo*hi)
        if ex(mid,b0,thetas)[0]>0: lo=mid
        else: hi=mid
    return lo
T1=(0.125,0.1,0.08,0.06,0.04)
T2=T1+(0.15,0.18,0.21)
print('theta<=1/8 :', suph(0.0,T1)); sys.stdout.flush()
print('theta<=.21 :', suph(0.0,T2)); sys.stdout.flush()
g0=explore.g5
explore.g5=lambda u,e,r: g0(u,e,r/math.sqrt(2))
print('rho/sqrt2 (estimate of aggregated Cauchy):', suph(0.0,T1)); sys.stdout.flush()
