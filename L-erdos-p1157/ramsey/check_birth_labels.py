"""Check owner counts by birth times on arbitrary tight prefixes and components."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random
from check_old_nonmerger import comps

rng=Random(1486)
tot=Counter()


def verify(H,t,l):
    m=len(H)
    s=l+1
    birth={z:1 for z in H[0]|H[1]}
    T=[(H[0]&H[1])|{rng.choice(sorted(H[i]-H[1-i]))} for i in [0,1]]
    for i in range(2,m):
        T.append(H[i]&birth.keys())
        assert len(T[i])==t
        birth.update({z:i for z in H[i] if z not in birth})
    for K,B,_ in comps(H,t,range(m)):
        if len(B)!=m:continue
        charges=Counter()
        for i,j in K:
            P=H[i]&H[j]
            assert P<=T[j]
            if P<=T[i]:
                W=frozenset(T[i]|T[j])
                charges[W]+=s
            else:
                for x in H[i]-P:
                    W=frozenset(T[j]|{x})
                    charges[W]+=1
                    assert birth[x]<=max(birth[v] for v in T[j])
        assert sum(charges.values())==s*len(K)
        used=[set() for _ in H]
        for W,num in charges.items():
            assert len(W)==t+1
            q=max(birth[x] for x in W)
            owners=[i for i in B if len(W&H[i])==t]
            assert min(owners)<=q
            for i,j in combinations(sorted(owners),2):
                assert (i,j) in K
            marked=[i for i in owners if T[i]<=W]
            good=[i for i in marked if max(birth[v] for v in T[i])==q]
            h,r,u=len(good),len(marked),len(owners)-len(marked)
            assert h>=max(1,r-1)
            assert num<=s*r*(r-1)//2+u*h
            assert 2*num<=s*h*(t+1)
            for i in good:
                x,=W-T[i]
                assert x not in used[i]
                used[i].add(x)
            tot["sets"]+=1
            tot["equal"]+=2*num==s*h*(t+1)
        for i in range(m):
            q=max(birth[v] for v in T[i])
            nbr=[j for j in range(q+1) if tuple(sorted((i,j))) in K]
            choices=set().union(*(H[j]-H[i] for j in nbr))
            assert used[i]<=choices and len(choices)<=3*l+1
            if q>1:
                assert len([j for j in nbr if j<q])<=2
                tot["two"]+=len([j for j in nbr if j<q])==2
            tot["full"]+=len(used[i])==3*l+1
        assert 2*len(K)<=(t+1)*(3*l+1)*m
        assert 2*len(K)<=(t+1)*((3*l+1)*m-4*l)
        assert all(len(used[i])<=l+1 for i in [0,1])
        tot["components"]+=1


def run():
    for t in range(2,8):
        for l in range(1,5):
            for _ in range(18):
                H=[set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
                while len(H)<11:
                    i,j=rng.choice(sorted(next(K for K,B,F in comps(H,t,range(len(H))) if (0,1) in K)))
                    opts=set()
                    for a,b in [(i,j),(j,i)]:
                        for P in combinations(H[a],t-1):
                            for x in H[b]-H[a]:
                                R=frozenset(P)|{x}
                                if not any(R<=E for E in H):
                                    opts.add(tuple(sorted(R)))
                    if not opts:break
                    n=len(set().union(*H))
                    H.append(set(rng.choice(sorted(opts)))|set(range(n,n+l)))
                    verify(H,t,l)
    print(tot)


if __name__=="__main__":
    run()
