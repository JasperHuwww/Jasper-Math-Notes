# Agent D: independent float recomputation of cross-probes §§3-4 from the stated formulas
# (twin projections (8),(9),(12) and cross probes (5)).  Floats only; margins reported.
from math import sqrt
rows=[(100000,141850,327004,248000,479627,739842,35821,46098,949625,73636,141817),
      (1000,140100,324987,246000,485576,742266,35763,46053,1041534,72692,140058),
      (200,132940,316436,239000,509906,754990,35463,45853,1567131,68839,132913),
      (100,123930,306344,227000,533543,766905,35443,45678,1632394,64014,123892),
      (50,105400,297905,181000,545931,773520,37692,43344,1456999,54167,105332)]
B,C=.2072,.2432
def ordinary(g,lam,al,e0,E0,L,b,us,F0):
    t=min(g,al,.04); res={}
    res['g<=2t']=g<=2*t+1e-15
    res['(8)']=g*lam/.08-(E0-L*.08*e0/lam)
    res['.08e0/lam<b']=.08*e0/lam<b
    res['u*<lam']=us<lam
    res['(12a)']=2*(g-t)+(2*t-g)*us-F0(us)
    res['(12b)']=(g-t)*e0/us+t*us-F0(us)
    res['(12c)']=(g-t)*e0/lam+t*lam-F0(lam)
    return res
for inv,*v in rows:
    e0,k,q,z0,y,g1,g2,r,us,target=[x*1e-6 for x in v]
    b0=2.867/inv; g=(g1+g2)/2
    sig=32/(4+y)**2-1; J=8*y*y/(4+y)**2
    al=(sig-g)*(1-z0)**2/2; be=sig-al
    b=.60-al; W=b+.20; a0=.6525*(1-W); l=2*a0*C; L0=a0*(C*C-.0485)
    Km=a0*C*C/b**2
    Kp=max(25*(W/6-l)**2/(4*a0),(1+r)*Km*b*b/(.36-2*al))
    L=(1+1/r)/4*Km; E0=B-Kp/2
    F0=lambda x:.08*(E0-.08*L*x)
    common={'al':0<al<=.1,'be-al>g':be-al>g,'2g<=z0(be-al)':2*g<=z0*(be-al),
            'vertex':0<=b/6-l<=.26*(W-b) and 2*a0*C*C/B<b,'E0>=2Lb':E0>=2*L*b,
            'k<sqrt e0':k<sqrt(e0)}
    pos1=ordinary(g1,sqrt(e0),al,e0,E0,L,b,us,F0)
    zero=ordinary(g,k,al,e0,E0,L,b,us,F0)
    d=(e0-k*k)/(1-k*k); t2=min(g2,al,.04)
    pos2={'g2<=2t':g2<=2*t2,'d<q<k':d<q<k,'e0-k2+k2q<=q2':e0-k*k+k*k*q<=q*q,
          '(e0/k)^2<=q':(e0/k)**2<=q,'.08e0/q<b':.08*e0/q<b,
          '(5a)':2*(g2-t2)+(2*t2-g2)*d-F0(d),'(5b)':g2*q-F0(e0/q)}
    val=(1/3-B*b+L0-al/2-b0)/(1+z0*(sig-g)+J-b0)
    def bad(dct): return [kk for kk,vv in dct.items() if (vv is False) or (not isinstance(vv,bool) and vv>0)]
    worst=max([vv for dd in (pos1,zero,pos2) for vv in dd.values() if not isinstance(vv,bool)])
    print(inv,'(9)=%.7f target=%.6f alpha=%.5f g=%.5f'%(val,target,al,g),
          'fail:',bad(common),bad(pos1),bad(zero),bad(pos2),'worst slack %.2e'%worst)
