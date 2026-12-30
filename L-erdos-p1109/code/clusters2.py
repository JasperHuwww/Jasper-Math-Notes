import sys, numpy as np
from fractions import Fraction
X=int(sys.argv[1]); e=float(sys.argv[2])
P=[p for p in range(2,X+1) if all(p%q for q in range(2,int(p**.5)+1))]
num=np.concatenate([np.arange(1,p*p,dtype=np.int32) for p in P]); den=np.concatenate([np.full(p*p-1,p,dtype=np.int32) for p in P])
v=num/den.astype(float)**2; o=np.argsort(v,kind='stable'); v=v[o]; d=den[o]; n=num[o]
Y=X**e; g=v[3:]-v[:-3]
dist=(d[3:]!=d[2:-1])&(d[3:]!=d[1:-2])&(d[3:]!=d[:-3])&(d[2:-1]!=d[1:-2])&(d[2:-1]!=d[:-3])&(d[1:-2]!=d[:-3])
idx=np.where((g<=Y/X**4)&dist)[0]
from collections import Counter
C=Counter()
for i in idx:
    fr=Fraction(float(v[i])).limit_denominator(60)
    C[(fr.denominator)]+=1
print("clusters:",len(idx)," nearest small-denominator rational (den<=60) histogram:",sorted(C.items())[:20])
for i in idx[:8]:
    print([ (int(n[i+j]),int(d[i+j])) for j in range(4)], Fraction(float(v[i])).limit_denominator(60), "minp", min(d[i:i+4]))
