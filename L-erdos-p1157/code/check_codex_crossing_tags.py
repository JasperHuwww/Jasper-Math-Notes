"""Direct finite comparison of forbidden tag patterns and four-record spans."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations as choose, product
from random import Random

rng = Random(8631)
stats = Counter()

def subsets(s):
    t = s
    while True:
        yield t
        if not t:
            return
        t = (t-1) & s

def run(M):
    k = len(M)
    adj = {(i,j) for i,j in choose(range(k),2) if any(x == y for x,y in zip(M[i],M[j]))}
    old_span = lambda Q: sum(len(set(col)) for col in zip(*(M[i] for i in Q)))
    G = set(adj)
    forbidden = []
    for Q in choose(range(k),4):
        miss = [ij for ij in choose(Q,2) if ij not in adj]
        if old_span(Q)==7:
            assert len(miss) == 1
            G.add(miss[0])
        if len(miss)==2 and len(set(miss[0]+miss[1]))==4:
            assert old_span(Q)==8
            forbidden.append(miss)
    D = max(max(Counter(col).values()) for col in zip(*M))
    assert max(sum(i in p for p in G) for i in range(k)) <= 6*D
    assert max(sum(i in u or i in v for u,v in forbidden) for i in range(k)) <= 9*D*D
    stats["old C4"] += len(forbidden)
    stats["new graph adjacencies"] += len(G-adj)
    for tags in product(range(3),repeat=k):
        legal = (all(tags[i]!=tags[j] for i,j in G)
                 and all(tags[i]!=tags[j] or tags[u]!=tags[v] for (i,j),(u,v) in forbidden))
        direct = all(tags[i]!=tags[j] for i,j in adj)
        if direct:
            for Q in choose(range(k),4):
                if old_span(Q)>6 and old_span(Q)+len({tags[i] for i in Q})<=10:
                    direct=False
                    break
        assert direct == legal
        stats["three-name tests"] += 1
    # Chromatic counts for arbitrary J from partitions into nonempty colours.
    J=12*D
    counts={}
    for S in sorted(subsets((1<<k)-1)):
        used = {}
        def rec(i,r):
            if i==k:
                prod=1
                for a in range(r):
                    prod*=J-a
                return prod
            if (1<<i)&S==0:
                return rec(i+1,r)
            val=0
            for col in range(r+1):
                used[i]=col
                if any(used[j]==col and (j,i) in G for j in used if j<i):
                    continue
                if any(all(u in used for u in left+right)
                       and used[left[0]]==used[left[1]] and used[right[0]]==used[right[1]]
                       for left,right in forbidden):
                    continue
                val+=rec(i+1,max(r,col+1))
            del used[i]
            return val
        counts[S]=rec(0,0)
        for i in range(k):
            if (1<<i)&S:
                assert counts[S] >= 3*D*counts[S^(1<<i)]
                stats["extension ratios"]+=1

if __name__=="__main__":
    for n in range(2,7):
        board=[(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)]
        for _ in range(9):
            run(rng.sample(board,min(6,len(board))))
    # Negative control: four known entries on eight points can acquire two new equalities.
    pat=[(0,0,0),(0,1,1),(1,1,2),(1,0,3)]
    run(pat)
    assert sum(len(set(col)) for col in zip(*(t+(i%2,) for i,t in enumerate(pat)))) == 10
    assert F(3,2) + F(2122,1000) < F(363,100)
    assert F(2122,1000)**2 > F(9,2)
    print(dict(stats))
