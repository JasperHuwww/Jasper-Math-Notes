"""1-bit Cayley star colouring of K_{n,n}, n=2^t: colour(r,s)=(r xor s, q(r,s)), 2n-1 colours.
Conditions: q(r,r)=1; q(r,s)!=q(s,r) (r!=s); for every square p=(r,s1), w!=0 with s1!=r, s1^w!=r:
 not( q(p)==q(p+(w,w)) and q(p+(w,0))==q(p+(0,w)) )."""
import sys, time, itertools
from pysat.solvers import Cadical153
t=int(sys.argv[1]); n=1<<t; t0=time.time()
v=lambda r,s: r*n+s+1
cl=[[v(r,r)] for r in range(n)]
for r in range(n):
    for s in range(r+1,n): cl+= [[v(r,s),v(s,r)],[-v(r,s),-v(s,r)]]
# xor helper: e = (a==b) ; forbid e1 & e2  -> clauses over 4 vars: forbid assignments with a==b and c==d
for r in range(n):
    for s1 in range(n):
        if s1==r: continue
        for w in range(1,n):
            if s1^w==r: continue
            a,b,c,d=v(r,s1),v(r^w,s1^w),v(r^w,s1),v(r,s1^w)
            for A in (0,1):
                for C in (0,1):
                    # forbid a=b=A and c=d=C
                    cl.append([-a if A else a, -b if A else b, -c if C else c, -d if C else d])
print("n",n,"vars",n*n,"clauses",len(cl),flush=True)
S=Cadical153(bootstrap_with=cl); ok=S.solve(); print("t",t,"n",n,"SAT" if ok else "UNSAT",round(time.time()-t0,1),flush=True)
if ok:
    m=set(l for l in S.get_model() if l>0)
    Q=[[1 if v(r,s) in m else 0 for s in range(n)] for r in range(n)]
    open(f"q_{n}.txt","w").write("\n".join("".join(map(str,row)) for row in Q))
    if n<=16:
        for row in Q: print("".join(map(str,row)))
