# local-search lower bounds for alpha in the FF graph (vertices: sf f, deg<n; edge if f+g not sf)
import sys, itertools, random, numpy as np
exec(open('ff_theta.py').read().split("def theta(")[0])
n=int(sys.argv[2]); iters=int(sys.argv[3]) if len(sys.argv)>3 else 20
V=[trim(c) for c in itertools.product(range(q),repeat=n)]; V=[v for v in V if sqfree(v)]; k=len(V)
key={tuple(v):i for i,v in enumerate(V)}
adj=[set() for _ in range(k)]
for i in range(k):
    for j in range(i+1,k):
        if not sqfree(add(V[i],V[j])): adj[i].add(j); adj[j].add(i)
best=0; bestS=None
for r in range(iters):
    random.seed(r); order=list(range(k)); random.shuffle(order)
    S=set(); blocked=[0]*k
    order.sort(key=lambda v: len(adj[v])+random.random()*5)
    for v in order:
        if blocked[v]==0:
            S.add(v)
            for u in adj[v]: blocked[u]+=1
    # 1-2 swaps: remove one, add two
    improved=True
    while improved:
        improved=False
        for v in list(S):
            cand=[u for u in adj[v] if blocked[u]==1 and u not in S]
            for a in range(len(cand)):
                for b in range(a+1,len(cand)):
                    if cand[b] not in adj[cand[a]]:
                        S.remove(v); 
                        for u in adj[v]: blocked[u]-=1
                        for w in (cand[a],cand[b]):
                            S.add(w)
                            for u in adj[w]: blocked[u]+=1
                        improved=True; break
                if improved: break
            if improved: break
    if len(S)>best: best=len(S); bestS=S
lin=sum(1 for i in bestS if len(V[i])<=2)
print(f"q={q} n={n} |V|={k}: alpha >= {best}  (= {best/q**2:.2f} q^2); elements of degree<=1 in best set: {lin}")
