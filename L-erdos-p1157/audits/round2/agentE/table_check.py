# Check the score/weight table in Lemma leafcost (flags.tex).
# For each assignment (f_i,o_i) i=1..3 compute j_i=1+h-f_i+o_i, score, weight.
from itertools import product
from fractions import Fraction as Fr
best={}
viol=[]
for fs in product([0,1],repeat=3):
  for os_ in product([0,1],repeat=3):
    h=sum(fs); g=sum(os_)
    sc=Fr(0); wt=Fr(0)
    for i in range(3):
      j=1+h-fs[i]+os_[i]
      if j==1: s=-1
      elif j==2: s=0
      elif j==4:
        s=Fr(1,2)
        wt+= Fr(1,2) if (h==2 and g==1) else Fr(-3,2)
      elif j==3: s= 1 if os_[i]==1 else -1
      sc+=s
    val=sc-wt
    key=(h,g)
    best[key]=max(best.get(key,Fr(-99)),val)
    bound=3*max(g-1,0) - (1 if (h==1 and g==0) else 0)
    if val>bound: viol.append((fs,os_,val,bound))
for h in range(4):
  print(h,[str(best.get((h,g))) for g in range(4)])
print("violations:",viol)
