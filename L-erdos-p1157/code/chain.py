# Closed row chains X_R(w)(F_q) for twisted field x∘y = xy - c x^p y^{p^2} over F_{p^k}, by brute force with Latin inverse tables.
# For random words w of length 2m, record fR = #X_R(w)/(p-1) (projective), fC = same for rot(w); joint stats.
import sys, numpy as np
from collections import Counter
sys.path.insert(0,'../kfam')
from tf import build
p,k,m,N,seed=map(int,sys.argv[1:6]); rng=np.random.default_rng(seed)
q,exp,log,add,sub=build(p,k); n=q-1
exp=np.array(exp); log=np.array(log)
# find nonsquare-type c: need c not in image of x^{p-1} y^{p^2-1}; image = subgroup of index g=gcd(p-1,p^2-1,n)
g=np.gcd(np.gcd(p-1,p*p-1),n)
cexp=1 if g>1 else None
assert g>1
X=np.arange(1,q)  # nonzero elements (ints)
lx=log[X]
# table T[a,b] = a∘b for a,b in F_q^*, indices by log
L=np.arange(n)
def el(e): return exp[e% n]
A=L[:,None]; B=L[None,:]
xy=el(A+B)
t2=el(cexp + p*A + p*p*B)
T=np.array(sub(xy,t2)) if False else None
# vectorized subtraction via digit arrays
dig=np.array([[ (x//p**i)%p for i in range(k)] for x in range(q)])
pw=p**np.arange(k)
def vsub(a,b): return ((dig[a]-dig[b])%p)@pw
T=vsub(xy,t2)           # values in F_q (should be nonzero)
assert (T!=0).all()
Tl=log[T]               # symbol log
# inverse tables: colof[a, s] = column-log c with a∘c = s ; rowof[c, s] = row-log a with a∘c = s
colof=np.full((n,n),-1); rowof=np.full((n,n),-1)
for a in range(n): colof[a,Tl[a]]=L
for c in range(n): rowof[c,Tl[:,c]]=L
assert (colof>=0).all() and (rowof>=0).all()
def count(w):  # w: list of 2m symbol logs; R chain: s1=a0∘c1, s2=a2∘c1, s3=a2∘c3, ...
    a=L.copy()
    for i in range(m):
        c=colof[a,w[2*i]]
        a=rowof[c,w[2*i+1]]
    return int((a==L).sum())
fr=[];fc=[]
for t in range(N):
    w=rng.integers(0,n,2*m)
    fr.append(count(w)//(p-1)); fc.append(count(np.roll(w,-1))//(p-1))
fr=np.array(fr); fc=np.array(fc)
print('p,k,m',p,k,m,'N',N)
print('E fR',fr.mean(),' E fR^2',(fr**2).mean(),' E fR*fC',(fr*fc).mean(), ' E (fR fC)^2',((fr*fc)**2).mean())
print('E fR(fR-1)',(fr*(fr-1)).mean(),' E fR(fR-1) fC(fC-1)',(fr*(fr-1)*fc*(fc-1)).mean())
print('dist fR',sorted(Counter(fr.tolist()).items()))
print('dist fC',sorted(Counter(fc.tolist()).items()))
