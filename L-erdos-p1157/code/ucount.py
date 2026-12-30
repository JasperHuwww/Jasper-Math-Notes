# m=3 rational projective solutions via the u-system, with Kummer lift status; compare to brute-force closed chains.
import sys, numpy as np
from collections import Counter, defaultdict
sys.argv=[sys.argv[0]]+sys.argv[1:]
p,k,N,seed=map(int,sys.argv[1:5]); m=3
exec(open('chain.py').read().split('fr=[];fc=[]')[0].replace('p,k,m,N,seed=map(int,sys.argv[1:6])','m=3'))
# field helpers on ints (0..q-1)
def lg(a): return log[a]
def mulv(a,b): return np.where((a==0)|(b==0),0,exp[(log[a]+log[b])%n])
def powv(a,e): return np.where(a==0,0,exp[(log[a]*e)%n])
def invv(a): return exp[(-log[a])%n]
c=int(exp[cexp])
U=np.arange(q)
def G(s,t):
    # G(u) = (u-u^{p^2})^{p-1} (t - u s) / (t - u^{p^2} s)^p ; return (num, den) arrays over all u
    up2=powv(U,p*p)
    A=vsub(U,up2); num=mulv(powv(A,p-1), vsub(np.full(q,t),mulv(U,np.full(q,s))))
    den=powv(vsub(np.full(q,t),mulv(up2,np.full(q,s))),p)
    return num,den
def ratio(num,den):
    out=np.full(q,-1)
    ok=(den!=0)&(num!=0)
    out[ok]=mulv(num[ok],invv(den[ok])); return out
mixed=0; tot=0; agree=0; stats=Counter()
for trial in range(N):
    wl=rng.integers(0,n,6); w=[int(exp[e]) for e in wl]   # sigma_1..sigma_6 as field elements
    s1,s2,s3,s4,s5,s6=w
    G1=ratio(*G(s2,s3)); G2=ratio(*G(s4,s5)); G0=ratio(*G(s6,s1))
    e=p*p-p
    # need: G2(u2)=G1(u1) u1^e ; G0(u0)=G2(u2) u2^e ; u0 u1 u2 = 1
    idx=defaultdict(list)
    for u in range(1,q):
        if G2[u]>0: idx[int(G2[u])].append(u)
    sols=[]
    for u1 in range(1,q):
        if G1[u1]<=0: continue
        v=int(mulv(np.array([G1[u1]]),powv(np.array([u1]),e))[0])
        for u2 in idx.get(v,[]):
            u0=int(invv(np.array([int(mulv(np.array([u1]),np.array([u2]))[0])]))[0])
            if G0[u0]<=0: continue
            if int(G0[u0])==int(mulv(np.array([G2[u2]]),powv(np.array([u2]),e))[0]):
                gam=int(mulv(np.array([G1[u1]]),np.array([int(invv(np.array([c]))[0])]))[0])
                lift = (log[gam] % (p-1))==0
                sols.append(lift)
    nl=sum(sols); brute=count(wl)//(p-1)
    agree+= (nl==brute); tot+=1
    if 0<nl<len(sols): mixed+=1
    stats[(len(sols),nl)]+=1
print('words',tot,'u-lift count == brute closed-chain count:',agree,'/',tot)
print('mixed lift patterns:',mixed)
print(sorted(stats.items()))
