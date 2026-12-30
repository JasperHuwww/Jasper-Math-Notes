# Is there a NONLINEAR orthomorphism theta of Z_n (theta(0)=0) with all anti-diagonal maps s -> s+theta(sigma-s)-theta(s) bijective?
import sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
n=int(sys.argv[1]); P=IDPool(); t=lambda s,v:P.id(('t',s,v)); cl=[]
eq1=lambda L: cl.extend(CardEnc.equals(lits=L,bound=1,vpool=P,encoding=EncType.seqcounter).clauses)
for s in range(n): eq1([t(s,v) for v in range(n)])
for v in range(n): eq1([t(s,v) for s in range(n)])
for e in range(n): eq1([t(s,(s+e)%n) for s in range(n)])
cl.append([t(0,0)])
if len(sys.argv)<3:
  for lam in range(n): cl.append([-t(x,(lam*x)%n) for x in range(n)])   # theta != lam*id
# H: for sigma, s != s2 (s2 != sigma - s handled too): phi(s) != phi(s2)
# phi(s) = s + theta(sigma-s) - theta(s).  Forbid theta(s)=a, theta(sigma-s)=b, theta(s2)=c, theta(sigma-s2)=d with s+b-a = s2+d-c.
# Use aux D[s][u][delta] <=> theta(u)-theta(s)=delta  (s<u or any order)
D=lambda s,u,dl:P.id(('D',s,u,dl))
for s in range(n):
    for u in range(n):
        if s==u: continue
        for a in range(n):
            for dl in range(n):
                cl.append([-t(s,a),-t(u,(a+dl)%n),D(s,u,dl)])
for sg in range(n):
    for s in range(n):
        u=(sg-s)%n
        for s2 in range(s+1,n):
            u2=(sg-s2)%n
            if s==u or s2==u2: 
                # fixed point sigma/2: phi = s; still must be distinct from others
                pass
            for dl in range(n):
                # phi(s)=s+dl  (dl = theta(u)-theta(s)); need phi(s2) != s+dl i.e. theta(u2)-theta(s2) != s+dl-s2
                dl2=(s+dl-s2)%n
                lit1=[] if s==u else [-D(s,u,dl)]
                lit2=[] if s2==u2 else [-D(s2,u2,dl2)]
                if s==u and dl!=0: continue
                if s2==u2 and dl2!=0: continue
                cl.append(lit1+lit2)
sv=Cadical153(bootstrap_with=cl); t0=time.time(); r=sv.solve()
out=[n,'SAT' if r else 'UNSAT',round(time.time()-t0,1)]
if r:
    m=set(l for l in sv.get_model() if l>0); out.append([next(v for v in range(n) if t(x,v) in m) for x in range(n)])
print(*out,flush=True)
