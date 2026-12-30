# Agent D: independent float recomputation of twin-projections (9) from the stated formulas.
from math import sqrt
rows=[(100000,141650,340800,473342,736824,36230,39998,864050),
      (1000,139950,338700,477952,739225,36224,39996,929200),
      (200,132900,329600,497527,748871,36173,39997,1010400),
      (100,124000,317900,524406,762243,36006,39874,1303800),
      (50,105160,291680,546161,772912,37784,37784,666280)]
B,C=.2072,.2432
for inv,*v in rows:
    e0,p,z0,y,g1,g2,r=[x*1e-6 for x in v]
    gam=1/inv**2; b0=2.867*sqrt(gam)
    g=(g1+g2)/2
    sig=32/(4+y)**2-1; J=8*y*y/(4+y)**2
    al=(sig-g)*(1-z0)**2/2; be=sig-al
    b=.60-al; W=b+.20; a0=.6525*(1-W); l=2*a0*C; L0=a0*(C*C-.0485)
    Km=a0*C*C/b**2
    Kp=max(25*(W/6-l)**2/(4*a0),(1+r)*Km*b*b/(.36-2*al))
    L=(1+1/r)/4*Km; E0=B-Kp/2
    lam=[sqrt(e0),p]
    cons={'alpha in (0,.1]':0<al<=.1,'g_j<=min(al,.04)':max(g1,g2)<=min(al,.04),
          'be-al>g':be-al>g,'2g<=z0(be-al)':2*g<=z0*(be-al),
          '0<=b/6-l<=.26(W-b)':0<=b/6-l<=.26*(W-b),'2a0C^2/B<b':2*a0*C*C/B<b,
          '(3)':3*e0+p**3<=4*p*p and p<sqrt(e0),'E0>=2Lb':E0>=2*L*b,
          '(8) j=1':g1*lam[0]/.08<=E0-L*.08*e0/lam[0],'(8) j=2':g2*lam[1]/.08<=E0-L*.08*e0/lam[1],
          '.08e0/lam<b':all(.08*e0/x<b for x in lam)}
    val=(1/3-B*b+L0-al/2-b0)/(1+z0*(sig-g)+J-b0)
    bad=[k for k,ok in cons.items() if not ok]
    print(inv, 'value(9)=%.7f'%val, 'min(e0,.)=%.7f'%min(e0,val), 'alpha=%.6f'%al, 'failed:',bad)
