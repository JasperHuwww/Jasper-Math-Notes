"""Finite charges and conjugator comparisons in negative-row-pairs.md."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from random import Random

rnd = Random(1157316)
stats = Counter()


def mul(x,y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def trial(r,prob):
    group = list(permutations(range(r)))
    n = len(group)
    inverse = {x:inv(x) for x in group}
    def quot(p,x):
        return mul(p,inverse[x])
    def conj(x,d):
        return mul(mul(inverse[x],d),x)
    right = {(p,x):mul(inverse[x],p) for p,x in product(group,repeat=2)}
    count = Counter()
    memberships = defaultdict(set)
    for x,d in product(group,repeat=2):
        memberships[d,conj(x,d)].add(x)
    for p,x in product(group,repeat=2):
        count[p,x] = len(memberships[quot(p,x),right[p,x]])
    L = {(x,v):mul(x,v) for x,v in product(group,repeat=2) if rnd.random()<prob}
    P = {(x,i):v for (x,v),i in L.items()}
    negatives = Counter()
    bins = defaultdict(lambda:defaultdict(set))
    angles = Counter()
    for (x,i),v in P.items():
        for p in group:
            w = P.get((p,i))
            if w is None:
                continue
            if (p,v) not in L and (x,w) not in L:
                negatives[p,x] += 1
            if (p,v) in L and (x,w) in L:
                angles[p,x] += 1
            if (p,v) in L and (x,w) not in L:
                d = quot(p,x)
                bins[d][right[p,x]].add(x)
    H,cut,L0,C = 2,max(1,n//8),2,3
    total,low,positive,enlarged,truncated,high = [Fraction() for _ in range(6)]
    costs = Counter()
    for d,lists in bins.items():
        used = set()
        for key,J in lists.items():
            t = len(J)
            if t<H:
                continue
            U = memberships[d,key]
            assert not (U & used) and J <= U
            used.update(U)
            if len(U)>C*t:
                truncated += t
                continue
            step = Fraction(1,t)
            for u,x in product(J,repeat=2):
                p,y = mul(d,u),mul(d,x)
                assert t <= count[p,u] <= C*t
                assert u in memberships[quot(p,x),right[p,x]]
                if negatives[p,x] >= cut:
                    costs[p,x] += 1
                    high += step
                    if count[p,x] < L0*count[p,u]:
                        enlarged += step
                    if count[p,x] > count[p,u]:
                        stats['strict increases'] += 1
                for i in group:
                    l = mul(d,i)
                    v,w,V = P.get((u,i)),P.get((p,i)),P.get((x,i))
                    if (v is None or w is None or V is None or
                            P.get((p,l)) != v or P.get((y,l)) != V or
                            (y,v) not in L or (x,w) in L):
                        continue
                    total += step
                    if (p,V) in L:
                        positive += step
                    elif negatives[p,x] < cut:
                        low += step
                    else:
                        stats['negative stars'] += 1
    assert all(r0<=count[p,x] for (p,x),r0 in costs.items())
    assert truncated*C <= n*n
    assert positive*H <= sum(angles.values())*n
    assert low <= cut*n*n
    assert total <= low+positive+n*high
    assert enlarged <= C*L0*sum(z>=cut for z in negatives.values())
    stats['charged pairs'] += sum(costs.values())
    stats['boards'] += 1


if __name__ == '__main__':
    for r in (3,4):
        for p in (.45,.55,.72,.84):
            for _ in range(6):
                trial(r,p)
    assert min(stats.values()) > 0
    print(dict(stats))
