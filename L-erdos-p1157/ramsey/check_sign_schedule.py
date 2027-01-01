"""Exact local sign and counterexample checks, with no numerical optimization."""
from itertools import product, combinations
from collections import defaultdict
from fractions import Fraction as Q
from check_fibre_nonsails import signs, costs

def pair(e,i,j):
    return 1 if e[i]==e[j] else -1

def price(e,b,idx):
    # Direct four-subsets including exactly the indicated fibre or pair.
    j=idx[0] if len(idx)==1 else 6-sum(idx)
    return sum(Q(costs(e,t,b)[j],3) for t in range(3))

def allcost():
    out={}
    for e,b in product(signs,range(4)):
        for idx in list(combinations(range(3),1))+list(combinations(range(3),2)):
            q=price(e,b,idx)
            w=Q(3 if b==0 else -1,6)
            if len(idx)==1:
                assert q==Q(1,2)+w*sum(pair(e,i,j) for i,j in combinations(range(3),2))
            else:
                assert q==(Q(1,2) if b==0 else Q(5,6))+w*pair(e,*idx)
            out[e,b,idx]=q
    return out

def distribution(c,owner):
    if len(set(c))==1:
        return [Q(0),Q(1,3),Q(1,3),Q(1,3)] if c[0]==owner else [1,0,0,0]
    i,j=next((x,y) for x,y in combinations(range(3),2) if c[x]==c[y])
    if owner==c[i]:return [Q(1,2) if pair(e,i,j)<0 else 0 for e in signs]
    return [Q(1,3) if pair(e,i,j)>0 else Q(1,6) for e in signs]

def verify():
    tab=allcost()
    # Endpoint type fixes both the colour and the offset of that point.
    types=list(product(range(2),repeat=2))
    conditional=defaultdict(Q)
    values=defaultdict(set)
    total=0
    for triple in product(types,repeat=3):
        c,f=zip(*triple)
        owner=f[0]^f[1]^f[2]
        p=distribution(c,owner)
        assert sum(p)==1 and min(p)>=0
        v=0
        for e,w in zip(signs,p):
            for i,j in combinations(range(3),2):
                conditional[i,j,triple[i],triple[j]]+=Q(w,4)*pair(e,i,j)
            for i,b in enumerate(c):
                v+=w*tab[e,b^owner,(i,)]
                for j in range(i):
                    if c[i]==c[j]:v+=w*tab[e,b^owner,(j,i)]
        values[len(set(c)),c.count(owner)].add(v)
        total+=v/64
    assert len(conditional)==48 and not any(conditional.values())
    assert values=={(1,3):{1},(1,0):{2},(2,2):{Q(2,3)},(2,1):{Q(7,3)}}
    assert total==Q(3,2) and total/54==Q(1,36)<Q(2531,72000)
    print("local prices",len(tab),"conditional means",len(conditional))
    print("classes",dict(values),"cost",total,"coefficient",total/54)

def one_permutation():
    tab=allcost()
    types=list(product(range(2),repeat=2))
    ans=[]
    for pivot in [0,1,2,None]:
        cond=defaultdict(Q)
        values=defaultdict(set)
        total=0
        for triple in product(types,repeat=3):
            c,f=zip(*triple)
            owner=f[0]^f[1]^f[2]
            repeat=next(v for v in set(c) if c.count(v)>=2)
            p=pivot if pivot is not None or len(set(c))==1 else c.index(1-repeat)
            if p is None:p=0
            x,y=[i for i in range(3) if i!=p]
            allowed=[e for e in signs if pair(e,x,y)==(-1 if owner==repeat else 1)]
            assert len(allowed)==2
            v=0
            for e in allowed:
                for i,j in combinations(range(3),2):
                    cond[i,j,triple[i],triple[j]]+=Q(pair(e,i,j),8)
                for i,b in enumerate(c):
                    v+=tab[e,b^owner,(i,)]/2
                    for j in range(i):
                        if c[i]==c[j]:v+=tab[e,b^owner,(j,i)]/2
            total+=v/64
            values[len(set(c)),c.count(owner),c[x]==c[y]].add(v)
        assert len(cond)==48 and not any(cond.values())
        ans.append(total/54)
        print("pivot",pivot,"costs",dict(values),"coefficient",total/54)
    assert ans==[Q(11,324)]*3+[Q(5,162)]
    assert max(ans)<Q(2531,72000)

if __name__=="__main__":
    verify()
    one_permutation()
