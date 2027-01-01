"""Exact rates from check_short_flags.cpp, plus direct weak-flag intersection tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from sys import stdin


def weak():
    H=[set(map(int,s)) for s in ("012","034","135","236","147","248","259")]
    E=6
    z=7
    pairs={p for p in combinations(range(7),2) if H[p[0]]&H[p[1]]}
    seed=next(p for p in pairs if E in p and 0 in p)
    K=[seed]
    for p in K:
        for q in sorted(pairs-set(K)):
            if not set(p)&set(q):
                continue
            e,=set(p)&set(q)
            if (H[sum(p)-e]&H[sum(q)-e])-H[e]:
                K.append(q)
    K=set(K)
    assert len(K)==16 and set().union(*K)==set(range(7))
    assert pairs-K=={(5,6)}
    assert len([p for p in K if E in p])==3
    requests=set()
    for i in range(7):
        U=H[i]|set().union(*(H[sum(p)-i] for p in pairs if i in p))
        for a in range(2,7):
            for J in combinations(range(7),a):
                if not any(i in p and set(p)<=set(J) for p in K):
                    continue
                W=set().union(*(H[j] for j in J))
                assert len(W)>=a+3
                if len(W)==a+3:
                    requests.update((i,v) for v in W-U)
    weak_list={(i,v) for i,v in requests if sum(i in p for p in K)<4}
    assert len(requests)==6 and weak_list=={(6,7)}
    print("requests",sorted(requests))
    counts=Counter()
    for j in range(3,8):
        for J in combinations(range(7),j):
            if E not in J:
                continue
            u=len({z}|set().union(*(H[i] for i in J)))
            assert u>=j+3
            if u==j+3:
                assert j>=5
                counts["tight"]+=1
            if j in (4,5) and u<=8:
                g=sum(p in K for p in combinations(J,2))
                assert g>=3
                counts["weak-weak"]+=1
    print(counts)


def rates(D):
    targets={7:Q(19,225),8:Q(25,288),9:Q(43,486),10:Q(29,324),11:Q(73,810)}
    if any(z[0]==12 for z in D):
        targets[12]=Q(377,4140)
    for k in sorted(targets):
        v=[z for z in D if z[0]==k]
        assert sum(z[-1] for z in v if z[1]==k-1)==[12,42,217,1222,7691,50446][k-7]
        cost={d:max([Q(2*a,2*a+c) for _,u,a,c,*_ in v if u<=d]+[Q(0)]) for d in range(k)}
        result=[]
        for _,m,a,c,req,safe,light,num in v:
            if k==11 and (m,a,safe)==(7,16,5):
                assert req==6 and num==1
                safe=req
            if k==12 and m>=8:
                safe+=light
            if safe:
                assert 2*m>=k+1 and k-m<m
            q=(2*a+safe*cost[k-m])/(2*a+c+safe)
            assert q<=9*targets[k]
            result.append((q/9,m,a,safe))
        assert max(result)[0]==targets[k]
        print(k,"rate/9 and active data",max(result))


if __name__=="__main__":
    weak()
    rates([list(map(int,line.split())) for line in stdin])
