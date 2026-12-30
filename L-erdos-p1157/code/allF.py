from freereal import *
import itertools, time
t0=time.time(); good=[]; cnt=0
for mask in range(1,1<<16):
    F=[DET[i] for i in range(16) if mask>>i&1]
    if len(F)<2: continue
    cnt+=1
    res=realize(F)
    if res is None: good.append((F,'unreal')); continue
    C,ns=res
    if ns==1: good.append((F,'trivial')); continue
    if has74(C): good.append((F,'74'))
print("patterns",cnt,"working",len(good),round(time.time()-t0,1))
for g in good[:10]: print(g)
