"""Independent subset and link checks of the maximum-star arguments."""
from collections import Counter
from itertools import combinations
from random import Random

from check_window_growth import Family,trial
from check_joint_insertions import candidates
from check_pure_star import loss
from check_tree_budget import table,row

stats=Counter()
rng=Random(1511)
letters=list(map(set,combinations(range(5),3)))


def projected(d,mode):
    O=set(range(5))
    V=[5]
    used={5:[]}
    H=[O]
    for i in range(d):
        if mode<3:
            u=V[-1]
            P=[letters[0],letters[1 if mode==0 else 8]][i%2] if mode!=2 else rng.choice([P for P in letters if P not in used[u]])
        else:
            u=rng.choice([x for x in V if len(used[x])<10])
            P=rng.choice([P for P in letters if P not in used[u]])
        v=6+i
        H.append(P|{u,v})
        used[u].append(P)
        used[v]=[P]
        V.append(v)
    return H


def rowcheck(K):
    O=K.n-1
    F=K.H[O]
    S=K.nb[O]
    Y=K.index-{O}-S-set().union(*(I for I in K.maximal if O in I))
    for I,J in combinations([I for I in K.maximal if O in I],2):
        for i in Y:
            stats['group-pair tests']+=1
            assert not K.H[i]<=K.support(I|J)
    x=K.n-1-len(S)
    assert len(Y)>=row(x)
    stats['last rows']+=1
    stats['two or more free']+=int(len(Y)>=2)


def inspect(H,planted=False):
    K=Family(H,4)
    d=len(H)-1
    O=H[0]
    P=[F&O for F in H]
    R=[F-O for F in H]
    val=Counter(x for e in R for x in e)
    leaves=sum(v==1 for v in val.values())
    u=e=pairs=0
    for i,j in combinations(range(1,d+1),2):
        adj=bool(R[i]&R[j]) and len(P[i]&P[j])==2
        u+=adj
        pairs+=int(P[i]==P[j])
        bridges=[k for k in range(1,d+1) if P[i]==P[j] and len(P[k]&P[i])==2 and R[i]&R[k] and R[j]&R[k]]
        assert len(bridges)<=1 and ((i,j) in K.A)==(adj or bool(bridges))
        e+=len(bridges)
    z=len(K.R)+len(K.maximal)
    assert z==d*(d-1)-3*pairs-2*u+e
    assert len(K.A)==d+u+e
    assert all(len(I)==2 for I in K.maximal)
    dist={(x,y):int(x!=y)*100 for x in val for y in val}
    for x,y in R[1:]:
        dist[x,y]=dist[y,x]=1
    for v in val:
        for x,y in dist:
            dist[x,y]=min(dist[x,y],dist[x,v]+dist[v,y])
    L=max(dist.values())
    assert 2<=L<=d
    alternating=len(set(map(frozenset,P[1:])))==2 and u>0
    assert z>=table(d,alternating,L)[len(K.A)]
    stats['stars']+=1
    stats['bridges']+=e
    for w in range(3,len(H)+1):
        visible=set()
        seen=set()
        for S,W in K.tight.items():
            if len(S)>w or 0 not in S:
                continue
            visible.update((i,x) for i in S for x in W if (i,x) in K.R)
            seen.update(I for I in K.maximal if I<=S)
        assert len(visible)+len(seen)>=z-loss(len(H),w)
        stats['cutoffs']+=1
    Tlist=sorted((T for T in candidates(H,K.F) if len(T&O)<=2),key=sorted)
    tall=[]
    for T in Tlist:
        hits=sum(len(T-B)==1 and (i,next(iter(T-B))) in K.F
                 for i,B in enumerate(H))
        assert 1<=hits<=5
        stats['hit tests']+=1
        if hits==5:
            tall.append(T)
            assert L<=d-2 and leaves>=4
            if L==d-2 and L>=4:
                assert sum(r==L for r in dist.values())<=4
    if L==d-2:
        assert len(tall)<=1
    if planted:
        assert frozenset([0,1,5,6]) in tall
    picked=rng.sample(Tlist,min(4,len(Tlist)))
    for T in picked+[T for T in tall if T not in picked]:
        F=set(T)|{len(K.W)}
        bigger=Family(H+[F],4)
        rowcheck(bigger)
        W=set().union(*(I for I in bigger.maximal if d+1 in I))-{d+1}
        nfree=d+1-len(bigger.nb[-1])-len(W)
        assert nfree>=d+1-7
        assert len(bigger.nb[-1])<=5
        if planted and T=={0,1,5,6}:
            assert bigger.nb[-1]=={1,2,3,5,6}
            assert frozenset([4,7,8]) in bigger.maximal and nfree==1
            stats['central regression']+=1
        for w in range(5,d+3):
            short={i for S in bigger.tight if len(S)<=w and d+1 in S
                   for i in S if bigger.nb[i]&S and (i,len(K.W)) in bigger.R}
            assert 0 in short
            assert len(short)>=max(1,min(d+1-7,w-5))
            stats['short fresh tests']+=1
        assert nfree==sum(z==len(K.W) for i,z in bigger.R)
        choices=[S for S,V in K.tight.items() if 0 in S and T<=V]
        assert min(map(len,choices))<=4
        stats['pure marks']+=1
        stats['nonfree maximum']=max(stats['nonfree maximum'],d+1-nfree)


if __name__=='__main__':
    for d in range(4,12):
        for mode in range(12):
            inspect(projected(d,mode))
    for j in range(96):
        H=trial(4,1,j,11)
        for q in range(3,len(H)+1):
            rowcheck(Family(H[:q],4))
    inspect([set(range(5)),{0,2,3,5,6}]+
            [{0,1,i,x,7+3*(x-5)+i-2} for x in [5,6] for i in [2,3,4]],True)
    assert stats['central regression']==1
    print(dict(stats))
