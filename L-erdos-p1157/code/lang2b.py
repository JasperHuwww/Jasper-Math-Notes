import sys,random
exec(open('lang2.py').read().split('stats=Counter()')[0])
from collections import Counter
fr_=[];fc_=[];joint=Counter()
for t in range(trials):
    M=[random.randrange(Q) for _ in range(4)]
    if sub(mul(M[0],M[3]),mul(M[1],M[2]))==0: continue
    cr=cyc(M,1); cc=cyc(M,2)
    if cr is None or cc is None: continue
    a=cr.get(1,0); b=cc.get(1,0); fr_.append(a); fc_.append(b); joint[(a,b)]+=1
N=len(fr_)
E=lambda L: sum(L)/len(L)
print('Q',Q,'N',N,'E fixR',E(fr_),'E fixC',E(fc_),'E fixR*fixC',E([a*b for a,b in zip(fr_,fc_)]),
      'E fixR^2',E([a*a for a in fr_]),'E (fixR fixC)^2', E([(a*b)**2 for a,b in zip(fr_,fc_)]))
print(sorted(joint.items()))
