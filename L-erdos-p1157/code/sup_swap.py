# Supersaturation check for the host-independent swap hypergraph H on Z_p^2:
# edges {Pe,Pf,P1,P2}: v1-t1 = vf-te, v2-t2 = ve-tf (te != tf).  Count(D) = sum_{Pe,Pf in D, te!=tf} R(vf-te) R(ve-tf),
# R(w) = #{P in D : v-t = w}.  Claim: Count(D) >= (delta/2)^6 p^6 - O(p^5).
import random, sys
def count(D,p):
    R=[0]*p
    for (t,v) in D: R[(v-t)%p]+=1
    pts=list(D); s=0
    for (te,ve) in pts:
        for (tf,vf) in pts:
            if te!=tf: s+=R[(vf-te)%p]*R[(ve-tf)%p]
    return s
p=int(sys.argv[1]) if len(sys.argv)>1 else 29
rnd=random.Random(1)
tests={}
d=0.3; m=int(d*p*p)
allp=[(t,v) for t in range(p) for v in range(p)]
tests['random']=set(rnd.sample(allp,m))
tests['product']={(t,v) for t in range(int(p*0.55)) for v in range(int(p*0.55))}
tests['diag band']={(t,v) for (t,v) in allp if (v-t)%p < int(0.3*p)}
tests['ordered']={(t,v) for (t,v) in allp if t<v and (v-t)<int(0.6*p)}
# greedy local search to minimise Count/|D|^... at fixed size m
D=set(rnd.sample(allp,m)); out=[q for q in allp if q not in D]
best=count(D,p)
for it in range(1500):
    a=rnd.choice(list(D)); b=rnd.choice(out)
    D.remove(a); D.add(b); c=count(D,p)
    if c<=best: best=c; out.remove(b); out.append(a)
    else: D.remove(b); D.add(a)
tests['local-search min']=D
for k,D in tests.items():
    dl=len(D)/p/p; c=count(D,p)
    print("%-18s delta=%.2f  Count/p^6=%.4f   bound (delta/2)^6=%.6f  ratio=%.0f"%(k,dl,c/p**6,(dl/2)**6,c/p**6/((dl/2)**6)))
