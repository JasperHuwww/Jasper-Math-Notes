"""Independent finite transfer from isolated flags of Wu--Peng to angle components.

The only canonicalization used merges families when an explicit vertex permutation
has given equal sorted triples. A noncanonical output could duplicate work but
cannot delete an isomorphism class. No saved enumeration is used.
"""
from collections import Counter
from itertools import combinations as pairs
from fractions import Fraction as Q
from check_triples import canonical, children
from check_components import components
from check_wp_templates import trees, data, roots, product


def profile(H, K):
    V = set.union(*H)
    m = len(H)
    assert len(V) == m+3
    requests = {}
    C = 0
    for i, f in enumerate(H):
        adj = [j for j in range(m) if tuple(sorted((i,j))) in K]
        cols = [H[j]-f for j in adj]
        R = set.union(*cols)
        assert len(R)>len(cols)
        C += len(R)-len(cols)
        if any(f & e and j!=i and j not in adj for j,e in enumerate(H)):
            continue
        for x in V-f-R:
            assert all(x not in e or not (e & f) for e in H)
            if any(x in e and not e & R for e in H):
                continue
            for j,l in pairs(adj,2):
                if not H[j]&H[l] or H[j]&H[l]&f:
                    continue
                a,b = H[j]-f-H[l], H[l]-f-H[j]
                assert len(a)==len(b)==1
                if a|b|{x} not in H:
                    continue
                z=H.index(a|b|{x})
                inside=(H[j]&H[l])|a|b
                tips=(H[j]&f)|(H[l]&f)|{x}
                assert len(tips)==len(inside)==3 and inside<=R
                assert Counter(p for t in (j,l,z) for p in H[t])==Counter(list(tips)+2*list(inside))
                B={i,j,l,z}
                while True:
                    U=set.union(*(H[k] for k in B))
                    E={t for t,e in enumerate(H) if len(e&U)>=2}
                    if E==B:break
                    B=E
                if len(B)==m:
                    requests[i,x]=(j,l,z)
                    break
    return (len(K),C,len(requests))


def linear(limit):
    layer = {((0,1,2),(0,3,4))}
    shapes = {}
    best = {1:Q(0)}
    for m in range(2,limit):
        shapes[m]=Counter()
        for h in sorted(layer):
            H=[set(e) for e in h]
            for B,K,L in components(H):
                if len(B)==m:
                    prof=profile(H,K)
                    shapes[m][prof]+=1
        best[m]=max(best[m-1],max(Q(2*a,2*a+c) for a,c,r in shapes[m]))
        print('layer',m,len(layer),sum(shapes[m].values()),'raw',best[m]/9,flush=True)
        if m+1<limit:
            layer={canonical(g) for h in layer for g in children(h)}
    for k in range(6,limit+1):
        outcomes=[]
        for m in range(2,k):
            for (A,C,R),n in shapes[m].items():
                if m<max(5,k-3):R=0
                t=Q(R,3) if k==6 else Q(R)
                cost=best[k-m]
                rate=(2*A+t*cost)/(2*A+C+t)
                outcomes.append((rate,(m,A,C,R,n)))
        winner=max(outcomes)[0]
        print('k',k,'rate',winner,'bound',winner/9,'binding',[v for u,v in outcomes if u==winner],
              'improved profiles', [v for u,v in outcomes if Q(2*v[1],2*v[1]+v[2])>winner],flush=True)


def weighted():
    for r in [6,7]:
        count=Counter()
        best=Q(0)
        for tree in trees(r):
            for cols in product(range(3),repeat=r-1):
                H=[{0,1,2}]+[{i,j,d} for (i,j),d in zip(tree,cols)]
                wp,b,prof=data(H)
                if b!=Q(r, (r*(r-1))//2-(r-4)):continue
                P,full=roots(H)
                marked={}
                for j,e in enumerate(H):
                    common={tuple(sorted(e&f)) for f in H if len(e&f)==2}
                    if common:
                        assert len(common)==1
                        xy=set(next(iter(common)))
                        petal,=e-xy
                        assert sum(petal in f for f in H)==1
                        marked[j]=xy
                A={(i,j) for i,j in pairs(range(r),2) if len(H[i]&H[j])==1}
                assert len(A)==r*(r-1)//2-(r-4)
                assert all(len(p)==1 for p in P)
                if not marked:
                    assert r==6 and profile(H,A)[2]>=2
                t=Q(1,300) if r==6 else Q(1,1400)
                val=sum(2*(1-t)**((i in marked)+(j in marked)) for i,j in A)
                cost=2*len(A)+r+(0 if marked else 2)
                best=max(best,val/cost)
                count[len(marked)]+=1
        rest=Q(r-2,r-1)*(1+2*t)**2
        print('weighted r',r,'by marked arms',dict(count),'winning templates',best/9,
              'rest',rest/9,'total',max(rest,best)/9,flush=True)


if __name__=='__main__':
    weighted()
    linear(10)

