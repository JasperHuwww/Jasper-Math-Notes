import math, itertools
from math import comb, gcd
phi=lambda x:-math.log2(1-x)
C1=1/(2*math.log2(4/3))
def Mk(a,b,K):
    if a==0 or b==0: return 0.0
    pa=[comb(a,i)*(1/K)**i*(1-1/K)**(a-i) for i in range(a+1)]
    pb=[comb(b,i)*(1/K)**i*(1-1/K)**(b-i) for i in range(b+1)]
    return K*sum(pa[i]*pb[j]*min(i,j) for i in range(a+1) for j in range(b+1))
# validate e=2 generic: cost = (1/8) M_K(2,2)
print('e=2 costs by kappa:',[round(Mk(2,2,K)/8,4) for K in (1,2,3,4,5,6)],' numerics: k=2 .1569, k=3 .1204, k=4 .0993, k=5 .0811, k=6 .0711')
def kappa_dist(k):
    # distribution of gcd(k,p-1) over p uniform in (Z/k)^*  (p odd prime: use residues mod lcm(k,2))
    m=k if k%2==0 else 2*k
    res=[a for a in range(m) if gcd(a,m)==1]
    d={}
    for a in res: g=gcd(k,(a-1)%m) if (a-1)%m else k; d[g]=d.get(g,0)+1
    return {g:c/len(res) for g,c in d.items()}
def fixdist_Sn(n):
    cnt={}
    for perm in itertools.permutations(range(n)):
        f=sum(1 for i in range(n) if perm[i]==i); cnt[f]=cnt.get(f,0)+1
    t=sum(cnt.values()); return {f:c/t for f,c in cnt.items()}
def ratio_generic(fd,e,k):
    bits=0
    for K,w in kappa_dist(k).items():
        m=sum(fd[a]*fd[b]*Mk(a,b,K) for a in fd for b in fd)
        bits+=w*phi(m/2)
    return (1/(e*k))/bits
print('validate (x^3+1)^2+1 style e=2: ratios',[round(ratio_generic({0:.5,2:.5},2,k),3) for k in (2,3,4,5,6)],' numerics 1.015 .551 .628 .292 .469')
# exceptional (e,k) for the universal bound
exc=[(e,k) for e in range(2,40) for k in range(2,40) if (1/(e*k))/phi(1/(4*(k+e-1)))>=C1]
print('exceptions to universal bound (e>=3):',[x for x in exc if x[0]>=3 and x[1]>=3])
# exact for generic S_e outer, all exceptional pairs with e>=3
worst=0
for e in range(3,8):
    fd=fixdist_Sn(e)
    for k in range(2,25):
        r=ratio_generic(fd,e,k); worst=max(worst,r)
        if k<=4 or (e,k) in exc: pass
    print('S_%d outer: ratios k=2..8:'%e,[round(ratio_generic(fd,e,k),3) for k in range(2,9)])
print('max over e=3..7, k=2..24 (generic S_e, generic Kummer): %.3f'%worst)
