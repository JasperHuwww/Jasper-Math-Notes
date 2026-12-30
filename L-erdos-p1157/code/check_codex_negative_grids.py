"""Verify the five charges and the three load calculations for negative grids."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(1157317)
stats = Counter()


def mul(x,y):
    return tuple(x[i] for i in y)


def trial(r,prob):
    group = list(permutations(range(r)))
    n = len(group)
    inv = {x:tuple(x.index(i) for i in range(r)) for x in group}

    def quo(x,y):
        return mul(x,inv[y])

    def left(x,y):
        return mul(inv[x],y)

    conjugators = defaultdict(set)
    for x,y in product(group,repeat=2):
        conjugators[quo(x,y),left(y,x)].add(y)
    def domain(x,y):
        return conjugators[quo(x,y),left(y,x)]

    L = {(x,v):mul(x,v) for x,v in product(group,repeat=2) if rng.random()<prob}
    P = {(x,i):v for (x,v),i in L.items()}
    T = {(v,i):x for (x,v),i in L.items()}
    # A single marked chart, with extra host cells allowed.
    G,F,H = set(L),set(P),set(T)
    for _ in range(n*n//4):
        x,v,i = (rng.choice(group) for _ in range(3))
        if (x,v) not in G and (x,i) not in F and (v,i) not in H:
            G.add((x,v))
            F.add((x,i))
            H.add((v,i))
    charges = [set() for _ in range(5)]
    grids, third, first, second = set(),set(),set(),set()
    for d in group:
        pairs = {}
        for (x,v),i in L.items():
            b,l = mul(d,x),mul(d,i)
            if (b,i) not in P or P.get((b,l)) != v:
                continue
            w = P[b,i]
            if (x,w) in G:
                continue
            pairs[i,x] = b,l,v,w
        for (i,x),(b,l,v,w) in pairs.items():
            for c in group:
                if (i,c) not in pairs or (c,v) not in L:
                    continue
                q,l1,V,W = pairs[i,c]
                s = L[c,v]
                if (s,c) not in pairs or pairs[s,c][3] != w:
                    continue
                assert l1==l and (c,w) not in G and (q,i) in F
                assert (v,i) in H and (q,v) in G
                assert x in domain(b,c) and i in domain(l,s)
                assert V in domain(w,v) and v in domain(w,V)
                stats['block stars'] += 1
                bad = ((b,V) in G,(b,s) in F,(c,l) in F,(w,l) in H,(V,s) in H)
                keys = ((l,b,q,i),(w,b,q,v),(V,c,q,v),(b,l,i,q),(c,s,i,q))
                for index,key in enumerate(keys):
                    if bad[index]:
                        assert key not in charges[index]
                        charges[index].add(key)
                if any(bad):
                    continue
                assert min(len({b,c,q}),len({l,s,i}),len({w,v,V})) == 3
                left_edges = [(b,i,w),(c,s,v),(q,l,V)]
                right_edges = [(c,i,V),(b,l,v),(q,s,w)]
                assert all(L[u,z]==h for u,h,z in left_edges+right_edges)
                assert all(sum(a==b for a,b in zip(u,y))==1 for u,y in product(left_edges,right_edges))
                assert ((b,c,q),(i,l,s),(v,w,V)) not in grids
                grids.add(((b,c,q),(i,l,s),(v,w,V)))
                for S,key in ((first,(d,x,c,i)),(second,(d,i,s,v)),(third,(v,w,V,q))):
                    assert key not in S
                    S.add(key)
                if c != x and v != V:
                    stats['proper grids'] += 1
    for i, S in enumerate(charges):
        stats['charge '+str(i)] += len(S)
    stats['boards'] += 1


if __name__ == '__main__':
    for r in (3,4):
        for p in (.52,.65,.76):
            for _ in range(10):
                trial(r,p)
    assert min(stats.values()) > 0 and stats['proper grids']
    print(dict(stats))
