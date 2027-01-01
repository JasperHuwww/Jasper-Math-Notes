"""Fresh insertions, inherited spanning angles and the two-component test."""
from collections import Counter
from itertools import combinations
from random import Random

nchecks=Counter()
rng=Random(1477)


def comps(H,t,B):
    rows={}
    for i,j in combinations(sorted(B),2):
        X,Y=H[i],H[j]
        if len(X&Y)!=t-1:
            continue
        flags={(i,x) for x in Y-X}|{(j,x) for x in X-Y}
        rows[i,j]=flags
    left=set(rows)
    out=[]
    while left:
        todo=[left.pop()]
        for a in todo:
            done=[b for b in left if rows[a]&rows[b]]
            left.difference_update(done)
            todo.extend(done)
        angles=set(todo)
        used=set().union(*(rows[p] for p in angles))
        out.append((angles,set().union(*angles),used))
    return out


def insertion(H,t,old):
    idx=len(H)-1
    updated=comps(H,t,range(idx+1))
    for K,B,_ in updated:
        parents=[(J,U) for J,U,_ in old if J&K]
        if not parents:
            assert len(K)==1 and idx in B
            nchecks["isolated"]+=1
        else:
            assert len(parents)==1
            J,U=parents[0]
            assert J<=K and B-{idx}==U
            nchecks["attached"]+=len(K-J)
    nchecks["insertions"]+=1
    return updated


def verify(H,t,l,components):
    for K,B,flags in components:
        union=set().union(*(H[i] for i in B))
        assert len(union)==l*len(B)+t+1
        for j in range(2,len(B)):
            for sub in combinations(B,j):
                if len(set().union(*(H[i] for i in sub)))!=l*j+t+1:
                    continue
                S=set(sub)
                subcomponents=comps(H,t,S)
                assert sum(V==S for J,V,_ in subcomponents)<=1
                restricted={p for p in K if set(p)<=S}
                if restricted:
                    assert any(J==restricted and V==S for J,V,_ in subcomponents)
                    nchecks["internal"]+=1
                else:
                    nchecks["external"]+=1
    for (K,B,F),(L,D,G) in combinations(components,2):
        assert not F&G
        j=len(B&D)
        if j<1:
            continue
        S=set().union(*(H[i] for i in B&D))
        if j>=2 and len(S)==l*j+t+1:
            assert not (any(set(p)<=B&D for p in K) and any(set(p)<=B&D for p in L))
            nchecks["tight_intersection"]+=1
        for e in B&D:
            both=set().union(*(H[i] for i in B))&set().union(*(H[i] for i in D))
            for z in both-H[e]:
                if (e,z) in F|G:continue
                h=len(S|{z})-l*j-t-1
                a=sum(e in p for p in K|L)
                assert l*(a+1)+2+h<=l*len(B|D)
                nchecks["common"]+=1


def run():
    for t in range(2,7):
        for l in (1,2,3):
            for trial in range(12):
                r=t+l
                H=[set(range(r)), set(range(t-1))|set(range(r,r+l+1))]
                V=set().union(*H)
                cur=comps(H,t,range(2))
                while len(H)<9:
                    cand=[]
                    for P in {p for B in H for p in combinations(sorted(B),t-1)}:
                        for z in V-set(P):
                            T=set(P)|{z}
                            if not any(T<=B for B in H):
                                cand.append(T)
                    if not cand:break
                    Q=rng.choice(cand)
                    D=Q|set(range(len(V),len(V)+l))
                    H.append(D)
                    V.update(D)
                    cur=insertion(H,t,cur)
                verify(H,t,l,cur)
                nchecks["hosts"]+=1
    # Two four-block components make the same request at their common root.
    base=[(0,1,2),(0,3,4),(1,3,5),(4,5,6),(0,7,8),(1,7,9),(8,9,6)]
    for t in range(2,7):
        for l in (1,2,3):
            H=[set(e)|set(range(10,8+t))|set(range(20+i*(l-1),20+(i+1)*(l-1)))
               for i,e in enumerate(base)]
            cs=comps(H,t,range(len(H)))
            assert sum(0 in B and len(B)==4 and (0,6) not in F for K,B,F in cs)==2
            before=nchecks['common']
            verify(H,t,l,cs)
            assert nchecks['common']>before
            nchecks['planted']+=1
    print(nchecks)


if __name__=="__main__":
    run()
