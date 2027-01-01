"""Sample actual tight components. Direct subset counts versus the joint test."""
from collections import Counter
from itertools import combinations
from random import Random

from check_eight_direct import component
from check_joint_insertions import candidates
from check_star_returns import projected
from check_tree_budget import pure_test
from check_window_growth import Family

rng=Random(1515)
stats=Counter()


def extend(H,m,mode):
    D=len(H)-1
    old=set().union(*H)
    while len(H)<m:
        nb=component(H)
        flags={(i,x) for i in range(len(nb)) for j in nb[i] for x in H[j]-H[i]}
        present=set().union(*H)
        options=[]
        for U in sorted(candidates(H,flags),key=sorted):
            hits={i for i,B in enumerate(H)
                  if len(U-B)==1 and (i,next(iter(U-B))) in flags}
            assert hits
            if len(hits)>D or any(len(nb[i])>=D for i in hits):
                continue
            lost=sum(len(U-B)==1 and i not in hits for i,B in enumerate(H))
            active=len(hits)
            score=[(0,), (active,lost), (lost,active), (int(U<=old),active),
                   (int(not U<=old),lost)][mode]
            options.append((score,rng.random(),U))
        if not options:
            return False
        H.append(set(max(options)[2])|{len(present)})
    return True


def inspect(H,D):
    b=D+1
    m=len(H)
    S=Family(H[:b],4)
    a=len(S.A)
    z=len(S.R)+len(S.maximal)
    P={frozenset(E&H[0]) for E in H[1:b]}
    alternating=len(P)==2 and len(set.union(*map(set,P)))==4
    dist={(x,y):int(x!=y)*100 for x in S.W-H[0] for y in S.W-H[0]}
    for E in H[1:b]:
        x,y=E-H[0]
        dist[x,y]=dist[y,x]=1
    for v in S.W-H[0]:
        for x,y in dist:
            dist[x,y]=min(dist[x,y],dist[x,v]+dist[v,y])
    L=max(dist.values())
    pure=[E for E in H[b:] if len(S.W&E)==4]
    mixed=[E for E in H[b:] if len(S.W&E)<4]
    reordered=H[:b]+pure+mixed
    assert len(reordered)==m
    F=Family(reordered,4)
    assert max(map(len,F.nb))==D
    A=len(F.A)
    assert A==len(Family(H,4).A)
    actual=F.status((m+2)//2)
    assert 5*A<=12*m+10*(actual-1)
    if A>=15:
        assert actual>=2
        stats['two credits']+=1
    stats['completed']+=1
    stats['both types']+=int(bool(pure and mixed))
    stats['pure']+=len(pure)
    stats['mixed']+=len(mixed)
    stats['reordered']+=int(H!=reordered)
    G=S
    initial=set()
    for j in range(b,m):
        K=Family(reordered[:j+1],4)
        fresh,=K.W-G.W
        losses=G.R-K.R
        assert all(frozenset([i,j]) in K.maximal for i,x in losses)
        stats['losses']+=len(losses)
        if j<b+len(pure):
            initial.add((0,fresh))
            assert initial<=K.R
        G=K
    assert len(initial&F.R)>=len(pure)-len(mixed)
    for w in range(5,min((m+1)//2 if b<m else (m+2)//2,b+1)+1):
        for length in {0,L}:
            for target in [None,actual+1]:
                result=pure_test(m,D,A,a,z,w,alternating,length,target)
                assert result is not None and result<=actual,(H,w,length,target,result,actual)
                stats['window comparisons']+=1
    for w in range(5,L+1):
        if L<D:
            far=sum(dist[x,y]>=w for x,y in combinations(S.W-H[0],2))
            assert 2*far<=(b-w)*(b+1-w)-2
            stats['distance']+=1
    if D==7 and L==5 and a==19 and z==9:
        assert sum(d==5 for d in dist.values())<=6


if __name__=='__main__':
    assert __debug__
    for m in range(9,14):
        for D in range(5,m):
            for mode in range(5):
                H=projected(D,(D+2*m+mode)%6)
                if extend(H,m,mode):
                    inspect(H,D)
                else:
                    stats['unfinished']+=1
    print(dict(stats))
