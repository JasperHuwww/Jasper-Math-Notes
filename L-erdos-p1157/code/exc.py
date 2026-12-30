import itertools, numpy as np
from fractions import Fraction
exec(open('lfc.py').read().split("good=[]")[0])
def exceptional(invs):
    E=set(); ident_bad=False
    for T,Ai in invs.items():
        r,c,s=Ai[0],Ai[1],Ai[2]
        for (row,col,sym) in suncells(r,c,s):
            for k in range(3):
                R,C=int(row[k]),int(col[k])
                if R==0 and C==0: ident_bad=True
                elif R!=0 and C!=0: E.add(Fraction(-R,C))   # rho=beta/alpha
    return ident_bad,E
encs=[]
for Q in itertools.combinations(forms,4):
    invs=works(Q)
    if invs is None: continue
    bad,E=exceptional(invs)
    if not bad: encs.append((Q,E))
print("full-support encodings:",len(encs))
from collections import Counter
cnt=Counter(len(E) for _,E in encs); print("sizes of exceptional rho-sets:",sorted(cnt.items()))
# rho=1 corresponds to a=infinity (impossible), so ignore it
encs=[(Q,E-{Fraction(1)}) for Q,E in encs]
mn=min(encs,key=lambda t:len(t[1])); print("smallest:",mn[0],sorted(mn[1]))
# find a pair with disjoint exceptional sets
for (Q1,E1),(Q2,E2) in itertools.combinations(encs,2):
    if not (E1&E2):
        print("disjoint pair:",Q1,sorted(E1),"|",Q2,sorted(E2)); break
else: print("no disjoint pair")
