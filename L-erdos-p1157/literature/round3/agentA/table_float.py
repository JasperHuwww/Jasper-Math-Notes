"""NUMERICAL EVIDENCE: float excess of the refined relaxation (theta=.3535^2) on a grid."""
import math, sys
from explore import worst
rs=[float(x) for x in sys.argv[1].split(',')]
gams=[float(x) for x in sys.argv[2].split(',')]
for r in rs:
    row=[]
    for g in gams:
        b0=2.867*math.sqrt(g)
        w=worst(r,b0,thetas=(0.3535**2,),nalpha=200,NU=200,ND=120,nang=13,amax=0.999)
        row.append('%.4e'%w[0])
    print('r=%.4f h=%.4e '%(r,r*r/4)+' '.join(row)); sys.stdout.flush()
