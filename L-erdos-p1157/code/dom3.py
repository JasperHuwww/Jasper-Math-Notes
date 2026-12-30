# Box-symbol map (x,x',y,y') -> (L(x,y),L(x,y'),L(x',y),L(x',y')): collision constant C = n^4 * P(collision).
# Bounded C <=> dominant with bounded multiplicity (the PM3 kernel is dense).
import numpy as np, sys
exec(open('gnorm.py').read().split("for L in (Lf,Lt):")[0])
m=int(sys.argv[5]); rng=np.random.default_rng(3)
for name,L in (("field",Lf),("twisted",Lt)):
    Cs=[]
    for t in range(3):
        x,xp,y,yp=rng.integers(0,n,(4,m))
        key=((L[x,y]*n+L[x,yp])*n+L[xp,y])*n+L[xp,yp]
        _,cnt=np.unique(key,return_counts=True)
        Cs.append((cnt*(cnt-1)//2).sum()/(m*m/2)*n**4)
    print(f"{name:8s} q={q}: C {np.round(Cs,2).tolist()}",flush=True)
