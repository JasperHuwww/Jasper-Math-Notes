"""Finite checks for trimmed-designs and pair-circuit. No probability certification."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random


rng=Random(1458)
stats=Counter()


def submasks(mask):
    while mask:
        yield mask
        mask=(mask-1)&mask
    yield 0


def dimensions(edges,ell):
    return [len(set().union(*(e for i,e in enumerate(edges) if (1<<i)&mask)))
            -ell*bin(mask).count("1") for mask in range(1<<len(edges))]


def recurrence(edges,ell):
    d=dimensions(edges,ell)
    H=len(d)-1
    for P in range(H):
        ext=[P|q for q in submasks(H^P)]
        val=d[H]-min(d[j] for j in ext)
        j=min((a for a in ext if a!=P),key=lambda a:d[a])
        assert max(0,d[j]-d[P])+d[H]-d[j]==val
        assert all(d[k]>=d[j] for k in ext if k!=P)
        # Summing the fractional slots last contributes d[H]-d[R].
        for R in ext:
            cost=d[R]-min(d[k] for k in ext if k&R==k)+d[H]-d[R]
            assert cost<=val
            stats["mixed"]+=1
        stats["pins"]+=1


def doubles(edges,t):
    E=list(map(frozenset,edges))
    ell=len(E[0])-t
    V=set.union(*map(set,E))
    v=len(V)
    def good(F):
        return all(d>=t+1 for i,d in enumerate(dimensions(F,ell)) if bin(i).count("1")>1)
    assert good(E)
    for pin in E:
        outside=sorted(V-pin)
        for mapping in permutations(pin):
            a=dict(zip(pin,mapping))
            a.update({i:i+v for i in outside})
            G=[frozenset(a[x] for x in e) for e in E if e!=pin]
            assert good(E+G)
            stats["doubles"]+=1
            for b in range(1,len(outside)+1):
                for left in combinations(outside,b):
                    for right in permutations(outside,b):
                        c=dict(zip((i+v for i in left),right))
                        Q=set(E)|{frozenset(c.get(x,x) for x in e) for e in G}
                        s=len(E)+len(G)-len(Q)
                        assert b-ell*s>=1
                        assert len(set().union(*Q))-ell*len(Q)==2*(v-ell*len(E))-t-b+ell*s
                        stats["quotients"]+=1
                        if s:
                            stats["repeated_edges"]+=1


def pair_group(n,subset):
    # S(3,4,2^m) via binary addition. Compare cyclic descriptions and intrinsic sets.
    blocks=[frozenset((i,j,k,i^j^k)) for i,j,k in combinations(range(n),3)
            if (i^j^k)>k]
    if subset:
        blocks=[b for b in blocks if rng.randrange(3)]
    neighbours=defaultdict(dict)
    for i,b in enumerate(blocks):
        for X in combinations(sorted(b),2):
            Y=tuple(sorted(b.difference(X)))
            assert Y not in neighbours[X]
            neighbours[X][Y]=i
    desc=Counter()
    common=Counter()
    for x,dx in neighbours.items():
        for y,i in dx.items():
            for z,j in neighbours[y].items():
                common[x,z]+=1
                for w in dx.keys()&neighbours[z].keys():
                    stats["walks"]+=1
                    if len(set(x+y+z+w))==8:
                        s=frozenset((i,j,neighbours[z][w],dx[w]))
                        assert len(s)==4
                        desc[s]+=2**4
    assert all(v==128 for v in desc.values())
    assert sum(c*c for c in common.values())==sum(desc.values())//16+sum(
        c*c for (x,z),c in common.items() if x==z)+sum(
        c for (x,z),c in common.items() if x!=z)
    if n==8:
        true=set()
        for S in combinations(range(len(blocks)),4):
            E=[blocks[i] for i in S]
            if (len(set.union(*map(set,E)))==8 and
                    all(sorted(len(x&y) for y in E if x!=y)==[0,2,2] for x in E)):
                true.add(frozenset(S))
        assert set(desc)==true
    stats["sets"]+=len(desc)
    stats["descriptions"]+=sum(desc.values())
    stats["hosts"]+=1


if __name__=="__main__":
    for r,t in ((3,2),(4,2),(4,3)):
        for F in combinations(list(combinations(range(6),r)),4):
            recurrence(F,r-t)
    doubles([(0,1,2),(3,1,4),(3,5,2),(0,6,4)],2)
    doubles([(0,1,2),(3,0,4),(3,1,5),(3,2,6)],2)
    doubles([(0,1,2,3),(2,3,4,5),(4,5,6,7),(6,7,0,1)],3)
    for n in (8,16):
        for j in range(8):
            pair_group(n,j)
    print(dict(stats))
