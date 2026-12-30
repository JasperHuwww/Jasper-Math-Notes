# 2-colour F2^k x F2^k with no monochromatic square {x,x+d}x{y,y+d}, d != 0  (= Latin Ramsey (7,4) for the group F2^k)
import sys, itertools, time
from pysat.solvers import Cadical153
k=int(sys.argv[1]); n=1<<k
var=lambda x,y: x*n+y+1
s=Cadical153(); cnt=0
for d in range(1,n):
    for x in range(n):
        if x>(x^d): continue
        for y in range(n):
            if y>(y^d): continue
            cl=[var(x,y),var(x^d,y),var(x,y^d),var(x^d,y^d)]
            s.add_clause(cl); s.add_clause([-v for v in cl]); cnt+=2
s.add_clause([var(0,0)])   # symmetry breaking
t=time.time(); r=s.solve(); print("k",k,"n",n,"clauses",cnt,"SAT" if r else "UNSAT", f"{time.time()-t:.1f}s",flush=True)
