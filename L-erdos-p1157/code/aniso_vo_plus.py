# Find F: F_2^m -> F_2^m with (x^y).(F(x)^F(y)) = 1 (dot product parity) for all x != y.  SAT, F(0)=0 wlog.
import sys, time, threading
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
m=int(sys.argv[1]); tlim=float(sys.argv[2]); N=1<<m
par=lambda v: bin(v).count('1')&1
P=IDPool(); f=lambda x,v:P.id((x,v)); cl=[]
for x in range(N): cl.extend(CardEnc.equals(lits=[f(x,v) for v in range(N)],bound=1,vpool=P,encoding=EncType.seqcounter).clauses)
cl.append([f(0,0)])
for x in range(N):
    for y in range(x+1,N):
        h=x^y
        for v in range(N):
            for w in range(N):
                if par(h&(v^w))==0: cl.append([-f(x,v),-f(y,w)])
s=Cadical153(bootstrap_with=cl); tm=threading.Timer(tlim,lambda:s.interrupt()); tm.start()
t0=time.time(); r=s.solve_limited(expect_interrupt=True); tm.cancel()
out={True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r]
F=None
if r:
    mm=set(l for l in s.get_model() if l>0); F=[next(v for v in range(N) if f(x,v) in mm) for x in range(N)]
print('m',m,out,round(time.time()-t0,1),F,flush=True)
