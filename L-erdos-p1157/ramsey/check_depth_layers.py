"""Generate all one-step extensions from actual flags. No recurrence used for growth."""
from collections import defaultdict, Counter
from itertools import combinations
from math import comb
from random import Random

from check_old_nonmerger import comps

rng = Random(1493)


def member(H,t):
    # Direct exploration by old roots and their outside points.
    bucket=defaultdict(list)
    for i,B in enumerate(H):
        for P in combinations(sorted(B),t-1):
            bucket[P].append(i)
    flags=defaultdict(list)
    for L in bucket.values():
        for i,j in combinations(L,2):
            assert len(H[i]&H[j])==t-1
            for a,b in [(i,j),(j,i)]:
                for x in H[b]-H[a]:
                    flags[a,x].append((i,j))
    K={(0,1)}
    todo=[(0,1)]
    for i,j in todo:
        for a,b in [(i,j),(j,i)]:
            for x in H[b]-H[a]:
                for f in flags.pop((a,x),[]):
                    if f not in K:
                        K.add(f)
                        todo.append(f)
    assert set().union(*(set(f) for f in K))==set(range(len(H)))
    if len(H)<=100:
        assert K==next(L for L,B,R in comps(H,t,range(len(H))) if (0,1) in L)
    return K


def available(H,K,t):
    covered=set()
    for B in H:
        for p in combinations(sorted(B),t):
            assert p not in covered
            covered.add(p)
    ans=set()
    for i,j in K:
        for a,b in [(i,j),(j,i)]:
            for z in H[b]-H[a]:
                for P in combinations(sorted(H[a]),t-1):
                    T=tuple(sorted(P+(z,)))
                    if T not in covered:
                        ans.add(T)
    return sorted(ans)


def seed(t):
    return [set(range(t+1)),set(range(t-1))|{t+1,t+2}]


def run_full(t,depth):
    H=seed(t)
    K={(0,1)}
    n=a=1
    for h in range(1,depth+1):
        fresh=len(H)+t+1
        L=available(H,K,t)
        if h>1:
            assert min(max(T) for T in L)>=fresh-n
        rng.shuffle(L)
        before=len(H)
        H.extend(set(T)|{fresh+i} for i,T in enumerate(L))
        J=member(H,t)
        assert K<=J
        assert all(j>=before for i,j in J-K)
        n1,a1=len(L),len(J)-len(K)
        print("t",t,"depth",h,"new",n1,"angles",a1,"total",len(H),len(J),flush=True)
        if h==1:
            assert n1==2*t*(t-1) and a1==(t+1)*n1
        else:
            assert n1==comb(t,2)*n+(t-1)**2*a
            assert 4*(t-1)*a1==(4*(t+1)*(t-1)+2*t)*n1-t*t*(t-1)*n
            bysize=Counter()
            for i,j in J-K:
                bysize[max(max(L[j-before]),max(L[i-before]) if i>=before else -1)]+=1
            bymark=Counter(max(T) for T in L)
            inc=Counter(j for i,j in K)
            for x in range(fresh-n,fresh):
                d=inc[x-t-1]
                assert bymark[x]==comb(t,2)+(t-1)**2*d
                assert 4*(t-1)*bysize[x]==(4*(t+1)*(t-1)+2*t)*bymark[x]-t*t*(t-1)
        n,a=n1,a1
        K=J
    return H,K


if __name__=="__main__":
    for t,h in [(2,5),(3,2),(4,2),(5,2),(6,2)]:
        run_full(t,h)
