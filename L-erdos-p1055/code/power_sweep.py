from math import gcd, isqrt, prod
from sys import argv

# An anchor of at least L doublings forces both endpoints to be 1
# at every odd prime p<=L+2 with 2 primitive. Propagate that common
# rational label modulo all these primes and, separately, track all
# allowed labels at primes 7 through 61 using just 60 doublings.

def sweep(bound):
    # Smallest prime factors for p and p-1.
    spf=list(range(bound+1))
    for i in range(2,isqrt(bound)+1):
        if spf[i]==i:
            for j in range(i*i,bound+1,i):
                if spf[j]==j: spf[j]=i
    def full(p):
        d=p-1
        while d>1:
            t=spf[d]
            if pow(2,(p-1)//t,p)==1: return False
            while d%t==0: d//=t
        return True
    return [p for p in range(3,bound+1,2) if spf[p]==p and full(p)]

PS=[7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
def check(left,Q,labels):
    # Given the residue x of the current vertex, retain all possible
    # nonzero labels of the neighbor. The reverse map is a permutation.
    def step(state,k):
        nxt=[]
        for p,S in zip(PS,state):
            if left:
                T={(x*(1<<k)-1)%p for x in S}
            else:
                r=pow(1<<k,-1,p)
                T={((x+1)*r)%p for x in S}
            T.discard(0)
            if not T: return None
            nxt.append(T)
        return nxt
    start=[set(range(1,p)) for p in PS]
    for j in range(60):
        start=step(start,1)
    best=''
    nodes=0
    def visit(a,b,state,w):
        nonlocal best,nodes
        nodes+=1
        if nodes>500000 or len(w)>400: raise RuntimeError("incomplete")
        if len(w)>len(best):best=w
        if labels is not None:
            if left:
                labels.add((a,1))
            elif gcd(a+b,Q)==1 and step(state,1) is not None:
                # One more edge can use any positive exponent up to 8.
                # Nonvanishing of the new numerator is independent of k.
                for k in range(1 if w else 2,9):
                    u,v=a+b,b*(1<<k)
                    g=gcd(u,v)
                    labels.add((u//g,v//g))
        for k in ([1,3,5,7] if left else [1,5]):
            if not w and k==1:continue
            u,v=(a*(1<<k)-1,1) if left else (a+b,b*(1<<k))
            if gcd(Q,u)!=1:continue
            h=step(state,k)
            if h is not None:visit(u,v,h,w+str(k))
    visit(1,1,start,'')
    print("left" if left else "right",nodes,len(best),best)

emit="--labels" in argv[1:]
for x in argv[1:]:
    if x=="--labels":continue
    L=int(x)
    if not 60<=L<=32768: raise ValueError('require 60 <= L <= 32768')
    P=sweep(L+2)
    Q=prod(P)
    print("L",L,"primes",len(P))
    for side in [True,False]:
        labels={(1,1)} if L==32768 else None
        check(side,Q,labels)
        if labels is not None:
            if emit:
                for a,b in sorted(labels):
                    print("top" if side else "terminal",a,b)
            print("labels",len(labels),"Q bits",Q.bit_length(),"num bits",
                  max(a.bit_length() for a,b in labels),"den bits",
                  max(b.bit_length() for a,b in labels))
