import sys, math, random
import numpy as np
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def run(x, passes, seed):
    rng=random.Random(seed)
    P=[p for p in primes(int(x**.5)+1) if p*p<=x]
    cnt=np.zeros(x+1,dtype=np.int16); cnt[0]=99
    b={p:rng.randrange(1,p*p+1) for p in P}
    for p in P: cnt[b[p]::p*p]+=1
    idx=np.arange(x+1)
    hist=[]
    for ps in range(passes):
        order=P[::-1] if ps%2==0 else P[:]
        for q in order:
            m=q*q
            cnt[b[q]::m]-=1
            T=np.flatnonzero(cnt==0)
            c=np.bincount(T%m, minlength=m)
            r=int(np.argmin(c)); b[q]= r if r>0 else m
            cnt[b[q]::m]+=1
        A=int(np.count_nonzero(cnt==0))
        hist.append(A-6*x/math.pi**2)
    return hist
x=int(sys.argv[1]); passes=int(sys.argv[2])
h=run(x,passes,1)
ex=h[-1]; L=math.log(x); LL=math.log(L)
print(x, [round(v,1) for v in h], f"ex/sqrt={ex/math.sqrt(x):.3f} ex/(sqrt/sqrt(LlogL))={ex/(math.sqrt(x)/math.sqrt(L*LL)):.3f} ex/(sqrt/loglog)={ex/(math.sqrt(x)/LL):.3f}")
