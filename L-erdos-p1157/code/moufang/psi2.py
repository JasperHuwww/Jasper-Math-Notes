import numpy as np, sys
exec(open('testH.py').read().split('def run(')[0])
from collections import Counter
def run(M,name):
    n=len(M); rng=np.random.default_rng(3)
    cands=set(frozenset(subloop(M,[x])) for x in range(n))
    for _ in range(3000):
        x,y=map(int,rng.integers(0,n,2)); cands.add(frozenset(subloop(M,[x,y])))
    for A in cands:
        L=sorted(A)
        if len(L)<2 or len(L)==n: continue
        if not all(M[a,b]==M[b,a] for a in L for b in L) or not is_group(M,A) or not normal(M,A): continue
        idx={a:i for i,a in enumerate(L)}
        rho={u:np.array([idx[ldiv(M,u,M[a,u])] for a in L]) for u in range(n)}
        orders=Counter()
        for u in range(n):
            for v in range(n):
                w=int(M[M[u,v],u])
                comp=rho[u][rho[v][rho[u]]]       # as permutations of index set (composition order irrelevant for palindrome)
                inv_w=np.argsort(rho[w]); Psi=inv_w[comp]
                k=1; P=Psi.copy()
                while not (P==np.arange(len(L))).all(): P=Psi[P]; k+=1
                orders[k]+=1
        print(name,"|A|",len(L),"orders of Psi:",dict(orders))
for gens,name in [([(1,0,2,3),(1,2,3,0)],"S4"),([(1,2,0,3),(0,2,3,1)],"A4"),([(1,0,2),(1,2,0)],"S3")]:
    G=perm_group(gens); T,inv,e=group_table(G); run(chein(T,inv),f"M({name},2)")
