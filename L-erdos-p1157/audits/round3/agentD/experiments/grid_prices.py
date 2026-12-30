# Agent D: grid test (not a proof) that the cross-probes prices satisfy P(.08x) <= x F0(x)
# on 0 < .08x <= b, for all three price uses, plus exact-corner check of twin-projections (10).
from math import sqrt
from fractions import Fraction as Fr
rows=[(100000,141850,327004,248000,479627,739842,35821,46098,949625),
      (1000,140100,324987,246000,485576,742266,35763,46053,1041534),
      (200,132940,316436,239000,509906,754990,35463,45853,1567131),
      (100,123930,306344,227000,533543,766905,35443,45678,1632394),
      (50,105400,297905,181000,545931,773520,37692,43344,1456999)]
B,C=.2072,.2432
for inv,*v in rows:
    e0,k,q,z0,y,g1,g2,r=[x*1e-6 for x in v]; g=(g1+g2)/2
    sig=32/(4+y)**2-1; al=(sig-g)*(1-z0)**2/2; b=.60-al; W=b+.20; a0=.6525*(1-W); l=2*a0*C
    Km=a0*C*C/b**2; Kp=max(25*(W/6-l)**2/(4*a0),(1+r)*Km*b*b/(.36-2*al))
    L=(1+1/r)/4*Km; E0=B-Kp/2; F0=lambda x:.08*(E0-.08*L*x)
    def P11(gj,lam,x):
        t=min(gj,al,.04); Q=min(x*x,lam*x,e0)
        return min(2*(gj-t)*x+(2*t-gj)*Q,(gj-t)*e0+t*Q)
    def M(x): return min(x,e0,max(e0-k*k+k*k*x,(e0/k)**2*x))
    def P2(x):
        t=min(g2,al,.04); return 2*(g2-t)*M(x)+(2*t-g2)*min(x*x,M(x))
    N=400000; xs=[(i/N)*b/.08 for i in range(1,N+1)]
    worst={}
    for name,f in [('zero g,k',lambda x:P11(g,k,x)),('pos g1,sqrt e0',lambda x:P11(g1,sqrt(e0),x)),('pos g2 M',P2)]:
        worst[name]=max(f(x)-x*F0(x) for x in xs)
    print(inv,{kk:'%.2e'%vv for kk,vv in worst.items()})
# twin (10) corner identity, exact over a rational grid
bad=0
for gi in range(1,21):
  for ti in range(1,21):
    gg=Fr(gi,20); t=Fr(ti,20)
    if not (t<=gg<=2*t): continue
    for mi in range(0,25):
      for mj in range(0,25):
        m=Fr(mi,20); mm=Fr(mj,20)
        h=max(0,1-m/t); hh=max(0,1-mm/t)
        lhs=max(0,gg-m-mm); rhs=(gg-t)*(h+hh)+(2*t-gg)*h*hh
        if lhs>rhs: bad+=1
print('twin (10) exact grid violations:',bad)
