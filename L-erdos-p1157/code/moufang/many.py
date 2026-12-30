import numpy as np, itertools, subprocess, sys
p=5; d=5
exec(open('malcev.py').read().split('found=[]')[0].replace("p=int(sys.argv[1]) if len(sys.argv)>1 else 5","p=5"))
# regenerate list
found=[]
targets={pr:[k for k in range(max(pr)+1,d)] for pr in pairs}
opts=[[None]+[k for k in targets[pr]] for pr in pairs]
for choice in itertools.product(*opts):
    if sum(ch is not None for ch in choice)<3: continue
    C={}
    for pr,ch in zip(pairs,choice):
        if ch is None: C[pr]=None
        else: v=np.zeros(d,dtype=np.int64); v[ch]=1; C[pr]=v
    if check(C): found.append({pr:ch for pr,ch in zip(pairs,choice) if ch is not None})
print(len(found))
import pickle; pickle.dump(found,open('found.pkl','wb'))
