"""Deficit branch: smallest deleted-score deficit kappa = E D(1-Q) for which the
Gini-signs rho=0 inequality excludes zero excess at deletion fraction e (NUMERICAL)."""
import math, random
import largeh_opt as L
def kneed(x,e,gamma):
    z,y,lam,t=x
    if not(0<z<1 and 0<y<1): return 9
    sigma=32/(4+y)**2-1; J=8*y*y/(4+y)**2; alpha=sigma*(1-z)**2/2; M=sigma-2*alpha
    if M<=0: return 9
    P=L.price(alpha,lam,t)
    if P is None: return 9
    A,k=P; b0=2.867*math.sqrt(gamma)
    # e(1-t+K+J-b0) >= A-alpha/2-b0 + k*kappa  must FAIL for zero excess -> need
    # kappa > [e(1-t+K+J-b0)-(A-alpha/2-b0)]/k ; note b0 multiplies p=1-e
    return (e*(1-t+M/(2-z)+J-b0)-(A-alpha/2-b0))/k
def opt(e,gamma,seed):
    rng=random.Random(seed); x=[.4,.7,.25,0.0]; fx=kneed(x,e,gamma); st=[.02,.02,.02,.01]
    for i in range(60000):
        s=1 if i<30000 else .1
        y=[a+rng.gauss(0,b*s) for a,b in zip(x,st)]; y[3]=max(0.0,y[3])
        fy=kneed(y,e,gamma)
        if fy<fx: x,fx=y,fy
    return x,fx
if __name__=="__main__":
    for gamma in [1e-10,1/120000]:
        for e in [.15,.175,.2,.225,.25]:
            best=min((opt(e,gamma,s) for s in range(3)),key=lambda r:r[1])
            print("gamma=%g e=%.3f kappa*=%.6f (cond. deleted mean score <= %.4f) %s"%(gamma,e,best[1],1-best[1]/e,["%.5f"%v for v in best[0]]))
