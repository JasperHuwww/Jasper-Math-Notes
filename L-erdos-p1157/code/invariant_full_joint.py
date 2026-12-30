# Max |T| over all orthomorphisms phi of Z_n of a full-(7,4)-free invariant set (all three projection types, 6.3).
# tri(a,b,c) <=> phi(b)-phi(c)+c = a.  Type xy: pair in coords (x,y) completed in two triangles.
import sys, time, threading
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def build(n,k):
    P=IDPool(); t=lambda s,v:P.id(('t',s,v)); T=lambda s:P.id(('T',s)); tri=lambda a,b,c:P.id(('r',a,b,c))
    cl=[]
    eq1=lambda L: cl.extend(CardEnc.equals(lits=L,bound=1,vpool=P,encoding=EncType.seqcounter).clauses)
    for s in range(n): eq1([t(s,v) for v in range(n)])
    for v in range(n): eq1([t(s,v) for s in range(n)])
    for e in range(n): eq1([t(s,(s+e)%n) for s in range(n)])
    cl.append([t(0,0)])
    for b in range(n):
        for c in range(n):
            if b==c: continue
            for v in range(n):
                for a in range(n):
                    cl.append([-t(b,v),-t(c,(v-a+c)%n),tri(a,b,c)])
    for x in range(n):
        for y in range(n):
            if x==y: continue
            for z in range(n):
                for z2 in range(n):
                    base=[-T(x),-T(y),-T(z),-T(z2)]
                    if x<y:
                        cl.append(base+[-tri(x,y,z),-tri(y,x,z2)])   # type 12: (a,b)=(x,y), c=z, c'=z2
                        cl.append(base+[-tri(x,z,y),-tri(y,z2,x)])   # type 13: (a,c)=(x,y), b=z, b'=z2
                        cl.append(base+[-tri(z,x,y),-tri(z2,y,x)])   # type 23: (b,c)=(x,y), a=z, a'=z2
    cl.extend(CardEnc.atleast(lits=[T(s) for s in range(n)],bound=k,vpool=P,encoding=EncType.seqcounter).clauses)
    return cl,t,T
def solve(n,k,tlim):
    cl,t,T=build(n,k); s=Cadical153(bootstrap_with=cl)
    tm=threading.Timer(tlim,lambda:s.interrupt()); tm.start()
    t0=time.time(); r=s.solve_limited(expect_interrupt=True); tm.cancel()
    res=None
    if r:
        m=set(l for l in s.get_model() if l>0)
        res=([next(v for v in range(n) if t(x,v) in m) for x in range(n)],[x for x in range(n) if T(x) in m])
    s.delete(); return r,round(time.time()-t0,1),res
n=int(sys.argv[1]); tlim=float(sys.argv[2]); k=int(sys.argv[3])
while True:
    r,dt,res=solve(n,k,tlim)
    print(n,k,{True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r],dt,res if res else '',flush=True)
    if r is not True: break
    k=len(res[1])+1
