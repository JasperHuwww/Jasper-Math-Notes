import sys
from dc import proj_edges, mis
from collections import Counter
n=int(sys.argv[1])
res=[]
th=[None]*n; usedv={0}; usedd={0}; th[0]=0
def bt(i):
    if i==n:
        res.append(tuple(th)); return
    for v in range(n):
        d=(v-i)%n
        if v in usedv or d in usedd: continue
        th[i]=v; usedv.add(v); usedd.add(d); bt(i+1); usedv.discard(v); usedd.discard(d)
bt(1)
print("n",n,"normalized orthomorphisms",len(res),flush=True)
dist=Counter(); best=[]
for t in res:
    M=proj_edges(n,list(t)); a,S=mis(n,M); dist[a]+=1
    lin = all((t[i]-i*t[1])%n==0 for i in range(n))
    if a>=max(dist): best.append((a,t,S,lin))
print("alpha distribution",sorted(dist.items()))
mx=max(dist); 
for a,t,S,lin in best:
    if a==mx: print("best",a,"theta",t,"T",S,"linear" if lin else "")
