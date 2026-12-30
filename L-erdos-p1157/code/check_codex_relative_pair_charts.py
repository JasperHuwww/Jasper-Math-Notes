"""Finite accounting for the two projections of a paired slot law."""
from fractions import Fraction as Q
from random import Random
from collections import Counter
from itertools import product

rng=Random(1157273)
stats=Counter()

def test(n):
    rows=list(range(n))
    cols=list(range(n))
    lab=list(range(n))
    for perm in (rows,cols,lab):
        rng.shuffle(perm)
    v=range(n)
    S={o for o in v if rng.randrange(3)}
    P={(x,b):cols[(rows[x]+lab[b])%n] for x in v for b in S if rng.randrange(4)}
    B={(x,u):j for (x,j),u in P.items()}
    ks=rng.randint(1,n)
    groups=[rng.randrange(ks) for x in v]
    slots=Counter()
    for (x,u),j in B.items():
        for y in v:
            if groups[x]==groups[y] and (y,u) in B:
                slots[x,y,j,B[y,u],u]=1
    deg=Counter((groups[x],u) for x,u in B)
    total=Counter()
    delta=rng.choice([Q(0),Q(1,10),Q(1,3),Q(1,2)])
    for c in set(groups):
        C=[x for x in v if groups[x]==c]
        p={u:Q(deg[c,u],len(C)) for u in v}
        w={u:(1/p[u] if p[u] and p[u]>=delta else Q(0)) for u in v}
        omit=sum(deg[c,u] for u in v if p[u]<delta)
        assert omit <= delta*len(C)*n
        L=Counter()
        for x,y,j,o,u in slots:
            if x not in C: continue
            L[x,y,j,o,u]=w[u]/len(C)
        for x,y,j,o,u in L:
            assert L[x,y,j,o,u]==L[y,x,o,j,u]
            total[x,u]+=L[x,y,j,o,u]
            stats["swaps"]+=1
        for x,u in B:
            if x in C:
                assert total[x,u]==int(p[u]>=delta)
        # Compare the direct expansions to the two conditioned sums.
        A=Counter()
        D=Counter()
        for x,y,j,o,u in L:
            for z in v:
                if (y,z) not in B or (x,z) not in B: continue
                A[y,B[y,z],o]+=L[x,y,j,o,u]*w[z]
                D[x,B[x,z],o]+=L[x,y,j,o,u]*w[z]
        for (y,i),z in P.items():
            if y not in C: continue
            for o in v:
                u=P.get((y,o))
                if u is None: continue
                comp=sum((x,u) in B and (x,z) in B for x in C)
                assert A[y,i,o]==w[u]*w[z]*comp/len(C)
                assert w[u]*w[z]*p[u]*p[z]<=1
                stats["first"]+=1
        for (x,d),z in P.items():
            if x not in C: continue
            for o in v:
                vals=[(y,P[y,o]) for y in C if (y,o) in P]
                comp=sum(w[u] for y,u in vals if (x,u) in B and (y,z) in B)
                assert D[x,d,o]==w[z]*comp/len(C)
                step=sum(p[u]*w[u] for y,u in vals)
                assert w[z]*p[z]*step/len(C)<=1
                stats["second"]+=1
        for (y,i),z in P.items():
            if y in C:
                assert sum(1 for o in v if P.get((y,o))==z)==1
        stats["classes"]+=1
    stats["boards"]+=1

for k in range(1,1001):
    eps=Q(1,100*k)
    c=Q(1,8*k)
    rhs=1-eps/(2*c*(2-eps))-2*k*c
    assert rhs>0 and rhs*rhs>16*2*eps/(2-eps)
for n in range(2,12):
    for _ in range(20):
        test(n)
print(dict(stats))
