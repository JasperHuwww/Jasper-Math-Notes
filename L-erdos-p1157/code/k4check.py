import itertools
cells=[('r1','c','a'),('r2','b','s'),('y','c','s'),('r2','c','a2'),('r1','b3','s'),('r1','b','s1'),('y1','c','s1'),('r2','c4','a'),('y4','c4','s')]
# Latin sanity: each pair in <=1 cell
from collections import Counter
pc=Counter()
for e in cells:
    for p in itertools.combinations(e,2): pc[frozenset(p)]+=1
print("linear:",max(pc.values())==1)
bad=[]
for k in range(3,len(cells)+1):
    for S in itertools.combinations(cells,k):
        v=len(set().union(*map(set,S)))
        if v<=k+3 and k>=4 or (k==3 and v<=6): bad.append((k,v,S))
print("points:",len(set().union(*map(set,cells))))
for b in bad[:20]: print(b)
print("num (e+3,e)-or-denser subconfigs, e>=4:",sum(1 for b in bad if b[0]>=4))
