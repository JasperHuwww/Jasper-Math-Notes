"""Growth diagnostics for persistence of a request from a short subfamily."""
from collections import Counter
from itertools import combinations
from random import Random
from check_old_nonmerger import comps

rng=Random(1480)
counts=Counter()


def state(H,t,l):
    K,B,F=next(c for c in comps(H,t,range(len(H))) if (0,1) in c[0])
    assert len(B)==len(H)
    return K,F


def requests(H,t,l,K,limit=6):
    n=len(H)
    full=[E|set().union(*(D for D in H if len(D&E)==t-1)) for E in H]
    internal=[set() for _ in H]
    banned=[set() for _ in H]
    for j in range(2,n+1):
        for S in combinations(range(n),j):
            V=set().union(*(H[i] for i in S))
            assert len(V)>=l*j+t+1
            if len(V)>l*j+t+1:continue
            endpoints=set().union(*(p for p in combinations(S,2) if p in K))
            if not endpoints:
                for i in S:banned[i].update(V)
            elif j<=limit:
                for i in endpoints:internal[i].update(V)
    return {(i,z) for i in range(n) for z in internal[i]-banned[i]-full[i]}


def trial(t,l):
    r=t+l
    H=[set(range(r)),set(range(t-1))|set(range(r,r+l+1))]
    old=set()
    while len(H)<11:
        K,F=state(H,t,l)
        V=set().union(*H)
        options=set()
        for i,z in sorted(F):
            for P in combinations(sorted(H[i]),t-1):
                T=frozenset(P+(z,))
                if not any(T<=D for D in H):options.add(tuple(sorted(T)))
        if not options:break
        # Try to steal a requested point if possible.
        choices=sorted(options)
        risk=[T for T in choices if any(z in T and len(set(T)&H[i])==t-1 for i,z in old)]
        T=set(rng.choice(risk or choices))
        H.append(T|set(range(len(V),len(V)+l)))
        L,G=state(H,t,l)
        cur=requests(H,t,l,L)
        assert K<=L and F<=G
        lost=old-cur
        assert all(z in T and len(T&H[i])==t-1 and (i,len(H)-1) not in L for i,z in lost)
        assert len(lost)==len({i for i,z in lost})
        assert len(lost)<=len(H)-1-(len(L)-len(K))
        counts["insertions"]+=1
        counts["exposed"]+=len(old)
        counts["lost"]+=len(lost)
        counts["max lost"]=max(counts["max lost"],len(lost))
        if lost and "printed" not in counts:
            print("Example",t,l,[sorted(e) for e in H],sorted(lost))
            counts["printed"]=1
        old=cur


if __name__=="__main__":
    for t,l in [(4,1),(2,1),(3,1),(3,2),(4,2)]:
        for i in range(20):
            trial(t,l)
    print(counts)
