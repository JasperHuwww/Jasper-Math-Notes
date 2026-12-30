import sys, math
import numpy as np
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
x=int(sys.argv[1]); main=6*x/math.pi**2
P_all=[p for p in primes(int(x**.5)+1) if p*p<=x]
best=None
for P in P_all:
    killed=np.zeros(x+1,bool); killed[0]=True
    for r in P_all:
        if r<=P: killed[r*r::r*r]=True
    ok=True
    for p in P_all:
        if p<=P: continue
        q=p*p; found=False
        for b in range(1,q+1):
            if killed[b:x+1:q].all(): found=True; break
        if not found: ok=False; break
    if ok:
        val=int((~killed[1:]).sum()); 
        if best is None or val>best[1]: best=(P,val)
print(x, best, round(best[1]-main,1))
