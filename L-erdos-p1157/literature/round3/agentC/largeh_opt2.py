"""Large-h branch with the extra restriction lam <= (1-5.5 t)/4 needed for the monochrome
bookkeeping (Z(t)/3 >= k/4); see arbitrary-deletion.md section 4.2."""
import largeh_opt as L, random
def emax_r(x,h,g):
    z,y,lam,t=x
    if lam>(1-5.5*t)/4: return -1
    return L.emax(x,h,g)
def opt(h,g,seed):
    rng=random.Random(seed); x=[.53,.77,.2,0.0]; fx=emax_r(x,h,g)
    st=[.02,.02,.02,.01]
    for i in range(40000):
        s=1 if i<20000 else .1
        y=[a+rng.gauss(0,b*s) for a,b in zip(x,st)]; y[3]=max(0.0,y[3])
        fy=emax_r(y,h,g)
        if fy>fx: x,fx=y,fy
    return x,fx
if __name__=="__main__":
    import sys
    for gamma in [1e-10,1/120000]:
      for h in [0,.001,.002,.003,.005,.01,.05,.1,.2,.3,.4,.5]:
        best=max((opt(h,gamma,s) for s in range(3)),key=lambda r:r[1])
        print("gamma=%g h=%-6g e_max=%.6f %s"%(gamma,h,best[1],["%.5f"%v for v in best[0]])); sys.stdout.flush()
