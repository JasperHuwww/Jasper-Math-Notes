import sys, math, random
import numpy as np
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def run(Y, expo, passes, seed):
    x=int(Y**expo); rng=random.Random(seed)
    P=[p for p in primes(2*Y) if p>Y]
    cnt=np.zeros(x+1,dtype=np.int16)
    b={p:rng.randrange(1,p*p+1) for p in P}
    for p in P: cnt[b[p]::p*p]+=1
    def M(): return int(cnt.sum()-np.count_nonzero(cnt))
    m0=M()
    for ps in range(passes):
        for q in P:
            m=q*q; cnt[b[q]::m]-=1
            occ=np.flatnonzero(cnt>0)          # points of union of others
            c=np.bincount(occ%m,minlength=m)   # shared points for each class
            r=int(np.argmax(c)); b[q]= r if r>0 else m
            cnt[b[q]::m]+=1
    L=len(P); k=x/(1.5*Y)**2
    return x,L,k,m0,M()
for Y,e in [(40,3),(80,3),(160,3),(60,2.8),(120,2.8)]:
    x,L,k,m0,m=run(Y,e,6,1)
    print(f"Y={Y} x=Y^{e}={x}: L={L} primes, k~{k:.0f} pts each, total pts~{L*k:.0f}, L^2/2={L*L//2}; overlap M random={m0}, optimised={m}, M/L={m/L:.2f}")
