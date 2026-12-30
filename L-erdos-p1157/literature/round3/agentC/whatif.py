"""Hypothetical sensitivity of the pooled-charge ratio (7): scale the denominator losses
K=M/(2-z0) and J=h(y) by sK,sJ and the vertex price B*b by sB (NOT theorems; tells which
loss would have to shrink, and by how much, for e=1/4). gamma=1e-10."""
import math, random
import pooled_opt as P
def ratio(x,sK,sJ,sB,gamma=1e-10):
    z,y,lam,g=x
    if not(0<z<1 and 0<y<1 and 0<g<=.04): return -1
    sigma=32/(4+y)**2-1; J=8*y*y/(4+y)**2; a=(sigma-g)*(1-z)**2/2; beta=sigma-a; M=beta-a-g
    if not(0<a<=.1 and g<=a and M>0 and 2*g<=z*(beta-a)): return -1
    eta=P.vertex_eta(a,lam)
    if eta is None or eta<=0: return -1
    A=1/3-sB*P.B*(.60-a)+P.q*lam*(P.C**2-.0485); b0=2.867*math.sqrt(gamma)
    den=1+sK*M/(2-z)+sJ*J-b0
    r=(A-a/2-b0)/den
    if g*math.sqrt(max(r,0))>.08*min(eta,P.B): return -1
    return r
def opt(sK,sJ,sB):
    best=-1
    for seed in range(3):
        rng=random.Random(seed); x=[.535,.768,.243,.0298]; fx=ratio(x,sK,sJ,sB); st=[.02,.02,.01,.003]
        for i in range(30000):
            s=1 if i<15000 else .1
            y=[a+rng.gauss(0,b*s) for a,b in zip(x,st)]; fy=ratio(y,sK,sJ,sB)
            if fy>fx: x,fx=y,fy
        best=max(best,fx)
    return best
for sK,sJ,sB in [(1,1,1),(0,1,1),(1,0,1),(0,0,1),(1,1,0),(0,0,0),(.5,.5,1),(.5,.5,.5),(.25,.25,.5),(0,0,.5),(.3,.3,.3)]:
    print("sK=%.2f sJ=%.2f sB=%.2f  ratio=%.5f"%(sK,sJ,sB,opt(sK,sJ,sB)))
