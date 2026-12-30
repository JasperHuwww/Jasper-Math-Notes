import sys, math, random
import numpy as np
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
rng=random.Random(1)
for Y in [20,30,45,64]:
    Ps=[p for p in primes(2*Y) if p>Y]
    res=[]
    for trial in range(3):
        q1,q2,q3=rng.sample(Ps,3)
        m2,m3=q2*q2,q3*q3
        others=[p for p in Ps if p not in (q1,q2,q3)]
        a=np.arange(-Y,Y+1); a=a[a!=0]
        tot=np.zeros(m2*m3,dtype=np.int32)
        for p in others:
            for i in range(Y):
                A=(a*p*p - i*q1*q1)%m2          # first coord over a
                B=(a*p*p - i*q1*q1)%m3          # second coord over b (same range)
                # all pairs (a,b) with a!=b
                idx=(A[:,None]*m3 + B[None,:]).ravel()
                mask=(a[:,None]!=a[None,:]).ravel()
                tot+=np.bincount(idx[mask],minlength=m2*m3).astype(np.int32)
        nz=tot[tot>0]
        res.append((int(tot.max()), float((nz.astype(float)**5).sum())/Y**4, float(nz.sum())/Y**4))
    L=len(Ps)
    print(f"Y={Y} L={L}: per triple (max mult*, sum mult^5 / Y^4, sum mult / Y^4) = {[(m,round(s5,2),round(s1,2)) for m,s5,s1 in res]}", flush=True)
