import math, sys
from explore import worst_for, FLAGS
h=float(sys.argv[1]); gam=float(sys.argv[2])
r=math.sqrt(4*h); b0=2.867*math.sqrt(gam)
print('r',r)
for sc in (1.0,0.9,0.8,0.6,0.4,0.2,0.0):
  row=[]
  for k in range(9):
    th=-math.pi/2+math.pi*k/8
    eps=r*sc*math.sin(th); rho=r*sc*math.cos(th)
    nu=eps*eps+rho*rho
    best=max((worst_for(r,b0,eps,rho,eps/8,r*r/2-nu/4,t,True,True,NU=160,ND=100,nalpha=150,amax=0.99)+(t,) for t in (0.125,0.1,0.08,0.06,0.04)),key=lambda z:z[0])
    row.append('%.2e(a%.2f,m%.1f,t%.2f)'%(best[0],best[1][0],best[1][1],best[2]))
  print(sc,' '.join(row)); sys.stdout.flush()
