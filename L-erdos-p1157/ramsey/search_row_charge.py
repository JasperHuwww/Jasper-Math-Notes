"""Numerical search for the row-dependent reserve. Recheck outputs exactly."""
import math
from random import Random


def value(z,y,g,root):
    B=.2072
    C=.2432
    sigma=32/(4+y)**2-1
    a=(sigma-g)*(1-z)**2/2
    b=.6-a
    W=b+.2
    lam=1-W
    if not 0<z<1 or not 0<y<1 or not 0<g<=min(.04,a) or not a<=.1 or 2*g>z*(sigma-2*a): return 0
    q=.6525*lam
    if not q>0:return 0
    l=2*q*C
    hp=25*max(W/6-l,0)**2/(4*q)
    hm=q*C*C/b**2
    if b/6-l-.26*(W-b)>0 or l>b/6 or 2*q*C*C/B>b: return 0
    if 2*hm*b*b>hp*(.36-2*a):return 0
    E=B-hp/2
    if E<hm*b:return 0
    J=8*y*y/(4+y)**2
    K=z*(sigma-g)
    b0=2.867/root
    A=1/3-B*b+q*(C*C-.0485)
    cap=(E/(g/.08+.08*hm/2))**2
    return min((A-a/2-b0)/(1+K+J-b0),cap)


def main():
    rng=Random(1157654)
    for root in [10**5,10**3,200,100,50,20]:
        x=[.52,.765,.031]
        best=value(*x,root)
        for k in range(30000):
            s=.03*(.0001**(k/30000))
            z,y,g=x
            w=[z+rng.gauss(0,s),y+rng.gauss(0,s),g+rng.gauss(0,.1*s)]
            f=value(*w,root)
            if f>best:
                best,x=f,w
        r=[round(a,6) for a in x]
        print(root,r, best,value(*r,root))

if __name__=="__main__":
    main()
