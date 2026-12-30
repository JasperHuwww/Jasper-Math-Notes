import numpy as np, itertools, sys
exec(open('dcommon.py').read())
li=np.zeros((n,n),dtype=np.int32)
for x in range(n): li[x,T[x]]=np.arange(n)
for A,gens in normal_A_list():
    As=set(A.tolist()); badT=badL=0
    for x in range(n):
        if set(T[x,A].tolist())!=set(T[A,x].tolist()): badT+=1
    for _ in range(300):
        x,y=rng.integers(0,n,2)
        img=li[T[x,y]][T[x][T[y][A]]]
        if set(img.tolist())!=As: badL+=1
    print(f"|A|={len(A)}: xA!=Ax for {badT}/{n}; L(x,y)A!=A for {badL}/300",flush=True)
