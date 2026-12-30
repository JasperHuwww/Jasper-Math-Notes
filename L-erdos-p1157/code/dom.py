# Dominance check: how much of box space is reached from a generic box in 1 and 2 move-steps.
import numpy as np, sys
exec(open('sg.py').read().split("def lam_row(L):")[0])
rng=np.random.default_rng(1)
for name,L in (("field",Lf),("twisted",Lt)):
    A,B=moves(L)   # rows (s,s'), value = image of x
    res=[]
    for trial in range(3):
        x,xp,y,yp=rng.integers(0,n,4)
        r1=set(zip(A[:,x],A[:,xp]))                      # row-pair, 1 step
        S1=np.stack([A[:,x],A[:,xp],B[:,y],B[:,yp]],1)
        S1=np.unique(S1,axis=0)
        S2=np.stack([A[:,S1[:,0]].ravel(),A[:,S1[:,1]].ravel(),B[:,S1[:,2]].ravel(),B[:,S1[:,3]].ravel()],1)
        k2=np.unique(S2[:,0]*n**3+S2[:,1]*n**2+S2[:,2]*n+S2[:,3]).size
        res.append((len(r1)/n**2, len(S1)/n**4, k2/n**4))
    print(name, f"q={q}", "row-pair 1-step / joint 1-step / joint 2-step reach fractions:", np.round(res,4).tolist())
