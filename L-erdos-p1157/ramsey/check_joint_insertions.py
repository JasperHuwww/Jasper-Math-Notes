"""Direct comparisons to the joint angle and disappearance estimates."""
from collections import Counter
from itertools import combinations
from random import Random
from check_flag_survival import state,requests

rng=Random(1484)
tot=Counter()


def candidates(H,F):
    old={frozenset(J) for B in H for J in combinations(B,4)}
    return {frozenset(J)|{z} for i,z in F for J in combinations(H[i],3)}-old


def inspect(H,limit):
    M=len(H)
    K,F=state(H,4,1)
    req=requests(H,4,1,K,limit)
    for m in range(3,M):
        s=M-m
        Q=H[:m]
        U=set().union(*Q)
        A,R=state(Q,4,1)
        V=requests(Q,4,1,A,limit)
        assert not V&R
        assert A=={(i,j) for i,j in K if j<m}
        cost=Counter()
        gain=Counter()
        maxp=max(Counter(tuple(sorted(J)) for B in Q for J in combinations(B,3)).values())
        for T in combinations(U,4):
            T=set(T)
            if any(T<=B for B in Q):continue
            for i,B in enumerate(Q):
                if len(T-B)!=1:continue
                z,=T-B
                code=tuple(sorted(T))
                if (i,z) in V:cost[code]+=1
                if (i,z) in R:gain[code]+=1
        for j in range(m,M):
            B=H[j]
            h=sum((i,j) in K for i in range(m))
            x=tuple(sorted(B&U))
            if len(x)==4:
                assert gain[x]==h
                tot["old_set"]+=1
                if gain[x] and cost[x]:tot["mixed"]+=1
            else:
                assert h<=maxp
                tot["new_point"]+=1
        oldhits=sum((i,j) in K for i in range(m) for j in range(m,M))
        for P in [244,384,489,1224]:
            for G in [0,246,492]:
                scores=[P*cost[t]+G*gain[t] for t in (cost.keys()|gain.keys())]+[maxp*G]*s
                lhs=G*oldhits+P*len(V-req)
                rhs=sum(sorted(scores,reverse=True)[:s])
                assert lhs<=rhs
                tot["comparisons"]+=1
        tot["lost"]+=len(V-req)
        tot["prefixes"]+=1


if __name__=="__main__":
    for i in range(60):
        H=[{0,1,2,3,4},{0,1,2,5,6}]
        while len(H)<11:
            K,F=state(H,4,1)
            allopts=[sorted(B) for B in candidates(H,F)]
            chosen=rng.choice(sorted(allopts))
            H.append(set(chosen)|{len(H)+5})
        inspect(H,7+i%2)
    print(tot)
