# Collision-energy estimate C = n^4 * P(two random 2-step move sequences from a fixed box collide).
# |image| >= n^4 / C, so a bounded C means the 2-step relation is dense (a positive fraction of boxes is reached).
import numpy as np, sys
exec(open('gnorm.py').read().split("for L in (Lf,Lt):")[0])
m=int(sys.argv[5]); rng=np.random.default_rng(7)
for name,L in (("field",Lf),("twisted",Lt)):
    rs=np.argsort(L,axis=1); cs=np.argsort(L,axis=0).T   # rs[x,s]=col of s in row x ; cs[c,s]=row of s in col c
    al=lambda x,s,t: cs[rs[x,s],t]; be=lambda y,s,t: rs[cs[y,s],t]
    Cs=[]
    for trial in range(3):
        x,xp,y,yp=rng.integers(0,n,4)
        s=rng.integers(0,n,(4,m))
        X=al(al(x,s[0],s[1]),s[2],s[3]); XP=al(al(xp,s[0],s[1]),s[2],s[3])
        Y=be(be(y,s[0],s[1]),s[2],s[3]); YP=be(be(yp,s[0],s[1]),s[2],s[3])
        key=((X*n+XP)*n+Y)*n+YP
        _,cnt=np.unique(key,return_counts=True)
        pairs=(cnt*(cnt-1)//2).sum()
        Cs.append(pairs/(m*m/2)*n**4)
    print(f"{name:8s} q={q} n={n} m={m}: C estimates {np.round(Cs,2).tolist()}",flush=True)
