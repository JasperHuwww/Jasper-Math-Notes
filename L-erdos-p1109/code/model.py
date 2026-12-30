import math, sys
import numpy as np
from scipy.stats import poisson
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return np.array([i for i in range(n+1) if s[i]],dtype=float)
delta=6/math.pi**2
for e in [4,5,6,7,8,10,12,15,18]:
    x=10.0**e; R=math.sqrt(x)
    P=primes(int(min(R,3e7)))
    # tail sum of 1/r^2 over primes > y approx 1/(y log y) beyond computed range
    inv2=1/P**2; cs=np.cumsum(inv2[::-1])[::-1]  # sum_{r>=P[i]} 1/r^2 within table
    def tail(y):
        i=np.searchsorted(P,y,side='right')
        s=cs[i] if i<len(P) else 0.0
        top=P[-1]
        if R>top: s+= 1/(top*math.log(top)) - 1/(R*math.log(R))
        return s
    tot=0.0
    # sample primes q by dyadic blocks of k to save time
    ks=[]; 
    K=1.0
    while K<x/4:
        qlo=math.sqrt(x/(2*K)); qhi=math.sqrt(x/K)
        # number of primes in (qlo,qhi]
        npr=(qhi/math.log(qhi)-qlo/math.log(qlo)) if qlo>50 else float(((P>qlo)&(P<=qhi)).sum())
        k=1.5*K; q=math.sqrt(x/k)
        lam=delta*k*tail(math.sqrt(k))
        # t* : largest t with q^2 * P(Pois(lam)>=t) >= 1
        v=poisson.isf(1/(q*q),lam); t=int(v) if v==v else 0  # P(X>t) <= 1/q^2
        s=min(max(t-lam,0), delta*k)
        tot+=npr*s
        K*=2
    L=math.log(x); LL=math.log(L)
    print(f"x=1e{e}: model excess/sqrt x = {tot/R:.3f}   /(sqrt x/sqrt(L LL)) = {tot/(R/math.sqrt(L*LL)):.3f}")
