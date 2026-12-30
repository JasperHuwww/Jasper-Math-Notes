# PM3 test: energy ratio E_L(X,Y) / (|X|^2|Y|^2/n) for structured X,Y; =1 means mixing, >1 excess
import numpy as np, sys
exec(open('gnorm.py').read().split("om=np.exp")[0])
dig=np.array([[ (x//p**t)%p for t in range(kk)] for x in range(q)])
def energy(L,X,Y):
    sub=L[np.ix_(X,Y)].ravel(); r=np.bincount(sub,minlength=n).astype(float)
    return (r**2).sum()/(len(X)**2*len(Y)**2/n)
sets={}
m=4
sets['mult interval n/4']=np.arange(n//m)
sets['mult subgroup idx 2']=np.arange(0,n,2)
sets['mult subgroup idx 4']=np.arange(0,n,4)
X=exp[np.arange(n)]
sets['F_p-hyperplane (digit0=0)']=np.array([s for s in range(n) if dig[X[s]][0]==0])
sets['F_p-codim2']=np.array([s for s in range(n) if dig[X[s]][0]==0 and dig[X[s]][1]==0])
sets['additive interval digit_top<p/2']=np.array([s for s in range(n) if dig[X[s]][-1]< (p+1)//2])
for name,S in sets.items():
    print(f"{name:32s} |S|/n={len(S)/n:.3f}  field E={energy(Lf,S,S):.3f}  twisted E={energy(Lt,S,S):.3f}")
