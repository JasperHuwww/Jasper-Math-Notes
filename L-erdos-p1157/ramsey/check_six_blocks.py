"""Separated auxiliary starts, repeated edges and the paired three-step contraction."""
from collections import Counter
from itertools import product, permutations
from random import Random
from fractions import Fraction as Q
from check_crossed_name_trace import groups
from check_six_arm_returns import base_test
from check_pinched_six import physical


def classify(G,legal):
    m=len(G)
    H=range(m)
    P=[[row.index(z) for z in H] for row in G]
    R=[[col.index(z) for z in H] for col in zip(*G)]
    k=sum(G[a][b]==G[b][a] for a,b in product(H,repeat=2))//m
    out=Counter()
    for w in legal:
        adj=[j for j in range(6) if w[j]==w[j-1]]
        out["adj"]+=len(adj)
        shapes=set()
        for start,q in product(H,range(2)):
            x=start
            cells=[]
            for j,z in enumerate(w):
                y=P[x][z] if j%2==q else R[x][z]
                cells.append((x,y) if j%2==q else (y,x))
                x=y
            assert x==start
            shape=tuple(sorted(Counter(cells).values()))
            shapes.add(shape)
            if not adj:
                assert len(set(cells))==6
                out["simple"]+=1
            if min(shape)>1:
                assert shape in ((6,),(2,2,2),(2,4))
                if shape==(2,4):
                    assert any(len(set(t[:2]))==len(set(t[2:]))==1 and t[0]!=t[2]
                               for t in (w[r:]+w[:r] for r in range(6)))
                    out["4+2"]+=1
        if (2,4) in shapes:
            assert len(shapes)==1
    assert out["adj"]==6*k*m**3
    return out


def agreement_moments(h):
    H=range(h)
    perms=list(permutations(H))
    best=0
    checks=0
    # One example of each derangement cycle type through order six.
    ds=[tuple((x+1)%h for x in H)]
    if h%2==0:
        ds.append(tuple(x^1 for x in H))
    if h in (5,6):
        ds.append(tuple([1,0]+[2+(x-1)%(h-2) for x in H if x>=2]))
    if h==6:
        ds.append((1,2,0,4,5,3))
    for D in set(ds):
        assert sorted(D)==list(H) and all(D[i]!=i for i in H)
        dist=Counter()
        for p in perms:
            inv=[p.index(y) for y in H]
            dist[tuple(inv[D[p[x]]] for x in H)]+=1
        for F in perms:
            t=Q(sum(mult*sum(F[x]==q[x] for x in H)**3
                    for q,mult in dist.items()),len(perms))
            best=max(best,t)
            checks+=1
    return checks,best


def two_steps(h):
    H=range(h)
    perms=list(permutations(H))
    # Matrix of the tensor pairing, with column and row order matched.
    # Both component matching families are independently conjugated cyclic shifts.
    size=h*h
    A=Counter()
    for p,q in product(perms,repeat=2):
        for i,j,z,t in product(H,repeat=4):
            x=p.index((p[i]+z-t)%h)
            y=q.index((q[j]+z-t)%h)
            A[i,j,x,y]+=1
    for i,j,x,y in product(H,repeat=4):
        target=Q((i==x and j==y),h)+Q((i!=x and j!=y),h*(h-1))
        assert Q(A[i,j,x,y],len(perms)**2*size)==target
    return size**2


def collision_cost(h):
    # The four-step condition from an additive table occurs with probability 1/h.
    # Using the very same block twice gives E R^2=h. For a second independently
    # permuted output, enumerate equality patterns and use the exact conditional law.
    H=range(h)
    types=Counter()
    good=Counter()
    for w in product(H,repeat=4):
        tp=tuple(w.index(z) for z in w)
        types[tp]+=1
        good[tp]+=int((w[0]+w[2]-w[1]-w[3])%h==0)
    assert sum(good.values())==h**3
    independent=sum(Q(good[t]**2,types[t]*h*h) for t in types)
    assert independent<=5
    return str(independent)


if __name__=="__main__":
    rng=Random(11571350)
    gs=dict(groups())
    stats=Counter()
    data=[]
    for k in ("C2","C3","C5","S3","D8"):
        G=gs[k]
        legal,K=base_test(G)
        stats+=classify(G,legal)
        if k in ("C2","C3"):
            data.append(physical(G,2,legal,rng,True))
        if k=="C2":
            data.append(physical(G,3,legal,rng,True))
    print("shape counts",stats,"separated side checks",len(data)*2)
    moments=[agreement_moments(h) for h in range(2,7)]
    print("derangement cases",sum(a for a,b in moments),"largest third moment",max(b for a,b in moments))
    print("paired atoms",sum(two_steps(h) for h in range(2,5)))
    print("independent vs shared",[(h,collision_cost(h),h) for h in (2,3,4,5,8,16,24)])
