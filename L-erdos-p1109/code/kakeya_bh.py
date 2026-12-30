import sys, math, random
import numpy as np
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def run(Y, e, rounds, seed):
    x=int(Y**e); rng=random.Random(seed)
    P=[p for p in primes(2*Y) if p>Y]
    cnt=np.zeros(x+1,dtype=np.int16); b={p:rng.randrange(1,p*p+1) for p in P}
    for p in P: cnt[b[p]::p*p]+=1
    M=lambda: int(cnt.sum()-np.count_nonzero(cnt))
    def br(q):
        m=q*q; cnt[b[q]::m]-=1
        c=np.bincount(np.flatnonzero(cnt>0)%m,minlength=m)
        best=c.max(); choices=np.flatnonzero(c==best)
        r=int(choices[rng.randrange(len(choices))]); b[q]=r if r>0 else m
        cnt[b[q]::m]+=1
    for _ in range(4):
        for q in P: br(q)
    best=M(); bestb=dict(b)
    for r in range(rounds):
        # kick: randomise a few primes, then re-optimise all
        for q in rng.sample(P, max(1,len(P)//6)):
            cnt[b[q]::q*q]-=1; b[q]=rng.randrange(1,q*q+1); cnt[b[q]::q*q]+=1
        for _ in range(2):
            for q in rng.sample(P,len(P)): br(q)
        cur=M()
        if cur>=best: best=cur; bestb=dict(b)
        else:  # revert
            for q in P: cnt[b[q]::q*q]-=1
            b=dict(bestb)
            for q in P: cnt[b[q]::q*q]+=1
    return len(P), best
for Y in [60,100,160,250]:
    L,m=run(Y,3,40,1)
    print(f"theta=1/3 Y={Y} L={L}: basin-hopping M={m}, M/L={m/L:.2f}  (budget prediction 2.00, trivial cap L/2={L/2:.1f})", flush=True)
