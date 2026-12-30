# Joint SAT: does there exist an orthomorphism theta of Z_n AND a 2-colouring chi of Z_n with no monochromatic
# {s, s', theta(s')-theta(s)+s, theta(s)-theta(s')+s'} (s != s')?  theta(0)=0 and chi(0)=1 wlog.
import sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def run(n, tlim):
    P=IDPool(); t=lambda s,v:P.id(('t',s,v)); x=lambda s:P.id(('x',s)); d=lambda a,b,e:P.id(('d',a,b,e))
    cl=[]
    def exactly_one(lits):
        cl.extend(CardEnc.equals(lits=lits,bound=1,vpool=P,encoding=EncType.seqcounter).clauses)
    for s in range(n): exactly_one([t(s,v) for v in range(n)])
    for v in range(n): exactly_one([t(s,v) for s in range(n)])
    for e in range(n): exactly_one([t(s,(s+e)%n) for s in range(n)])   # theta - id bijective
    cl.append([t(0,0)]); cl.append([x(0)])
    for a in range(n):
        for b in range(a+1,n):
            for v in range(n):
                for e in range(1,n):
                    cl.append([-t(a,v),-t(b,(v+e)%n),d(a,b,e)])
            for e in range(1,n):
                S={a,b,(a+e)%n,(b-e)%n}
                cl.append([-d(a,b,e)]+[-x(q) for q in S]); cl.append([-d(a,b,e)]+[x(q) for q in S])
    s=Cadical153(bootstrap_with=cl)
    import threading
    timer=threading.Timer(tlim,lambda:s.interrupt()); timer.start()
    t0=time.time(); r=s.solve_limited(expect_interrupt=True); timer.cancel()
    out=(n,{True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r],round(time.time()-t0,1))
    if r:
        m=set(l for l in s.get_model() if l>0)
        th=[next(v for v in range(n) if t(s_,v) in m) for s_ in range(n)]
        ch=[1 if x(s_) in m else 0 for s_ in range(n)]
        out+=(th,ch)
    print(*out,flush=True); s.delete()
tlim=float(sys.argv[1])
for n in map(int,sys.argv[2:]): run(n,tlim)
