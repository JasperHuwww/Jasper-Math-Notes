"""Deficit branch table: optimise (float) then certify exactly (Fraction) e_max(kappa).
kappa = liminf E D(1-Q) (deleted-score deficit, original units)."""
import random
from fractions import Fraction as F
import largeh_opt as L
import cert
def fl(x,kappa,gamma): return L.emax(x,4*kappa,gamma)   # largeh_opt is written with h = 4 kappa
def opt(kappa,gamma,seed,start):
    rng=random.Random(seed); x=list(start); fx=fl(x,kappa,gamma); st=[.02,.02,.02,.01]
    for i in range(50000):
        s=1 if i<25000 else .05
        y=[a+rng.gauss(0,b*s) for a,b in zip(x,st)]; y[3]=max(0.0,y[3])
        fy=fl(y,kappa,gamma)
        if fy>fx: x,fx=y,fy
    return x,fx
def exact(x,root,kappa):
    X=[F(round(v*100000),100000) for v in x]; X[3]=max(X[3],F(0))
    for bump in range(300):
        try: return cert.deficit(*X,root,kappa),X
        except AssertionError: X[0]+=F(1,100000)
    return None,X
if __name__=="__main__":
    root=100000; gamma=1e-10
    for kappa in [F(0),F(1,400),F(1,200),F(1,100),F(1,40),F(1,20),F(1,10),F(1,8),F(3,20)]:
        best=(None,None,-1)
        for s in range(3):
            for st in ([.51,.755,.16,.067],[.47,.74,.28,0.0],[.345,.672,.2625,0.0]):
                x,fx=opt(float(kappa),gamma,s,st)
                r,X=exact(x,root,kappa)
                if r is not None and r>best[2]: best=(fx,X,r)
        fx,X,r=best
        print("kappa=%-6s float %.7f exact %.7f  params(z,y,lam,t)*1e5=%s"%(kappa,fx,r,[int(v*100000) for v in X]))
