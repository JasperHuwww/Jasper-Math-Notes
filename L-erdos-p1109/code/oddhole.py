# search induced odd holes (C5, C7) and odd antiholes (complement C7) in branched graphs G[S_H], N=1000 class 1, halves from the 33-set
import sys, random, itertools
exec(open('theta_branchA.py').read().split("A=[61")[0].split("def theta(")[0])
A=[61, 97, 113, 133, 149, 185, 221, 257, 273, 309, 345, 349, 385, 421, 457, 473, 485, 509, 521, 545, 561, 581, 597, 633, 745, 761, 773, 781, 797, 809, 813, 849, 957]
N=1000
V0=[a for a in range(1,N+1) if sqfree(2*a) and a%4==1]
def find_C(adj,n,L):
    # find induced cycle of length L via DFS on induced paths
    for s in range(n):
        stack=[[s]]
        while stack:
            path=stack.pop()
            if len(path)==L:
                if path[0] in adj[path[-1]]: return path
                continue
            last=path[-1]
            for v in adj[last]:
                if v<=s or v in path: continue
                # induced: v not adjacent to any path vertex except last (and first only if closing at length L)
                ok=True
                for k,u in enumerate(path[:-1]):
                    if v in adj[u] and not (k==0 and len(path)==L-1): ok=False;break
                if ok: stack.append(path+[v])
    return None
for primes in ([3,5],[3,5,7]):
  for tr in range(2):
    random.seed(tr); H={}
    for p in primes:
        q=p*p; h=set(a%q for a in A)
        for r in range(1,q):
            if r in h or (q-r) in h: continue
            h.add(r if random.random()<0.5 else q-r)
        H[p]=h
    V=[a for a in V0 if all(a%(p*p) in H[p] for p in primes)]
    n=len(V); adj=[set() for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n):
            if not sqfree(V[i]+V[j]): adj[i].add(j); adj[j].add(i)
    cadj=[set(range(n))-adj[i]-{i} for i in range(n)]
    res=[]
    for L in (5,7):
        c=find_C(adj,n,L); res.append((f"C{L}",[V[i] for i in c] if c else None))
    c=find_C(cadj,n,7); res.append(("antiC7",[V[i] for i in c] if c else None))
    print(primes,tr,"|S_H|=",n,"edges=",sum(map(len,adj))//2,res,flush=True)
