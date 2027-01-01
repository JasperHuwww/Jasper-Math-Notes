"""Cross-axis constraints and the price of nonsimplex angles at strength four."""
from collections import Counter,defaultdict
from itertools import combinations,product
from random import Random

from check_old_nonmerger import comps

rng=Random(1517)
count=Counter()


def verify(H):
    owner={}
    row=defaultdict(list)
    for i,E in enumerate(H):
        for x in E:
            assert E-{x} not in owner
            owner[E-{x}]=i
        for T in combinations(E,3):
            row[frozenset(T)].append(i)
    good=set()
    for edges,blocks,_ in comps(H,4,range(len(H))):
        if len(blocks)!=5 or len(edges)!=10:
            continue
        mult=Counter(x for i in blocks for x in H[i])
        if sorted(mult.values())==[1]*5+[4]*5:
            good.update(edges)
    n=1+max(set.union(*map(set,H)))
    c=Counter()
    for W in combinations(range(n),5):
        ids=[owner.get(frozenset(W)-{x}) for x in W]
        if None not in ids and len(set(ids))>1:
            assert len(set(ids))==5
            for i in ids:
                y,=H[i]-set(W)
                c[i,y]+=1
    bad=0
    error=0
    cm=Counter()
    for T,ids in row.items():
        for i,j in combinations(ids,2):
            cells=list(product(H[i]-T,H[j]-T))
            scores=[tuple(int((T-{u})|{x,y} in owner) for x,y in cells) for u in T]
            full=[int(all(col)) for col in zip(*scores)]
            if (i,j) in good:
                assert all(s==tuple(full) for s in scores) and sum(full)==1
            else:
                bad+=1
                count['failed squares']+=int(any(s!=tuple(full) for s in scores) or sum(full)!=1)
            cm[T,i]+=sum(full)-1
            cm[T,j]+=sum(full)-1
        for i in ids:
            x,y=H[i]-T
            e=c[i,x]+c[i,y]+1-len(ids)
            assert e==cm[T,i]
            error+=abs(e)
    assert error<=6*bad
    inv12=0
    for i,E in enumerate(H):
        d={frozenset(p):len(row[E-set(p)])-1 for p in combinations(E,2)}
        for x in E:
            estimate12=4*sum(v for pair,v in d.items() if x in pair)-sum(d.values())
            inv12+=abs(12*c[i,x]-estimate12)
    assert inv12<=9*error
    count['good']+=len(good)
    count['bad']+=bad
    count['hosts']+=1
    count['blocks']+=len(H)
    count['abs defect']+=error
    count['max positive multiplicity error']=max(count['max positive multiplicity error'],max(cm.values(),default=0))


def simplex(W,tail):
    return [frozenset(W)-{x}|{z} for x,z in zip(W,tail)]


if __name__=='__main__':
    assert __debug__
    H=simplex(range(5),range(5,10))
    verify(H)
    # Two distinct proper simplices sharing their first angle.
    extra=simplex([0,5,2,3,4],[1,6,10,11,12])
    assert set(extra[:2])==set(H[:2])
    verify(H+extra[2:])
    for trial in range(120):
        n=10+trial%5
        choices=list(map(frozenset,combinations(range(n),5)))
        rng.shuffle(choices)
        blocks=H[:] if trial%3 else []
        target=5+trial%30
        for E in choices:
            if len(blocks)>=target:
                break
            if all(len(E&B)<=3 for B in blocks):
                blocks.append(E)
        verify(blocks)
    print(dict(count))
