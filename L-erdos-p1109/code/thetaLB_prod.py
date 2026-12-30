import sys, numpy as np
from itertools import combinations
def sqf(n):
    d=2
    while d*d<=n:
        if n%(d*d)==0: return False
        d+=1
    return True
def primes(m): return [p for p in range(3,m+1) if all(p%q for q in range(2,int(p**.5)+1))]
N=int(sys.argv[1])
W=[n for n in range(1,N+1) if n%4==1 and sqf(n)]
P=[p for p in primes(int((2*N)**.5)+1) if p*p<=2*N]
n=len(W); X=np.zeros((n,n)); act=[set() for _ in range(n)]
for a in range(n):
    for b in range(n):
        if a==b: continue
        i,j=W[a],W[b]; val=1; R=[]
        for p in P:
            q=p*p
            s=(1 if (i-j)%q==0 else 0)-(1 if (i+j)%q==0 else 0)
            val*=1+s
            if s: R.append(p)
        X[a,b]=val
        for k in range(len(R)+1):
            for T in combinations(R,k): act[a].add(T)
        # edge check
        if not sqf(i+j): assert val==0
for a in range(n): X[a,a]=len(act[a])
ev=np.linalg.eigvalsh(X)
print(N,n,"minEig",round(ev.min(),6),"ratio",round(X.sum()/np.trace(X),3),"avgdiag",round(np.trace(X)/n,2))
