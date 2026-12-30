import sys, random, math
import numpy as np
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def run(x, iters, seed):
    rng=random.Random(seed)
    P=[p for p in primes(int(x**.5)+1) if p*p<=x]
    cnt=np.zeros(x+1,dtype=np.int32)  # cover counts for 1..x
    b={}
    def add(p,bp,s):
        cnt[bp::p*p]+=s
    for p in P:
        # start: class with floor count (b in (x mod p^2, p^2]) random
        bp=rng.randrange(1,p*p+1)
        b[p]=bp; add(p,bp,1)
    def surv(): return int(np.count_nonzero(cnt[1:]==0))
    cur=surv(); best=cur; T=2.0
    for it in range(iters):
        p=rng.choice(P); old=b[p]
        # proposal: move AP so its first point lands on an already-killed point, or random
        if rng.random()<0.7:
            killed=np.flatnonzero(cnt[1:]>=1)+1
            t=int(killed[rng.randrange(len(killed))])
            nb=t%(p*p) or p*p
        else:
            nb=rng.randrange(1,p*p+1)
        add(p,old,-1); add(p,nb,1)
        new=surv()
        if new>=cur or rng.random()<math.exp((new-cur)/T):
            b[p]=nb; cur=new; best=max(best,cur)
        else:
            add(p,nb,-1); add(p,old,1)
        T=max(0.05,T*0.9995)
    return best
x=int(sys.argv[1]); iters=int(sys.argv[2])
best=max(run(x,iters,s) for s in range(3))
main=6*x/math.pi**2
print(x, best, round(best-main,1), round((best-main)/math.sqrt(x),3), round((best-main)/(math.sqrt(x/(math.log(x)*math.log(math.log(x))))),3))
