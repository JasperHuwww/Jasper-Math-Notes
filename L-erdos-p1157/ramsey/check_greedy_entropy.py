"""Finite enumeration for random ordering, last steps, marked roots and gluing."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import comb, factorial, log, prod
from fractions import Fraction as Q
from check_typical_paths import models

stats=Counter()


def fano_designs():
    n,t,blocks=next(models())
    assert (n,t,len(blocks))==(7,2,7)
    return sorted(set(tuple(sorted(tuple(sorted(p[x] for x in e)) for e in blocks))
                      for p in permutations(range(n))))


def pasches(blocks):
    return [frozenset(c) for c in combinations(blocks,4)
            if len(set().union(*c))==6]


def test_order():
    designs=fano_designs()
    assert len(designs)==30
    candidates=list(combinations(range(7),3))
    def avail(prefix):
        occupied=set(p for e in prefix for p in combinations(e,2))
        return [e for e in candidates if not occupied.intersection(combinations(e,2))]
    # A nonuniform subfamily. The positions of all blocks meeting a fixed test
    # pair or contained in {0,1,2,3} are revealed before sampling the next block.
    family=[D for D in designs if (0,1,2) not in D]
    for DD in (designs,family):
        cnt=defaultdict(Counter)
        signal=Counter()
        total=len(DD)*factorial(7)
        for D in DD:
            S={e for e in D if (0 in e and 1 in e) or max(e)<4}
            for p in permutations(D):
                z=sum((1<<i) for i,x in enumerate(p) if x in S)
                signal[z]+=1
                for j,e in enumerate(p):
                    cnt[z,p[:j]][e]+=1
        # The conditional law of the next block depends on the full signal.
        # Counts can be grouped by unordered prefix and restricted positional signal.
        kl=lhs=0.
        for (z,p),choices in cnt.items():
            W=sum(choices.values())
            v=avail(p)
            assert choices.keys()<=set(v)
            kl+=sum(c*log(len(v)*c/W) for c in choices.values())/total
            lhs+=W*log(len(v))/total
            for e in choices:
                assert bool((z>>len(p))&1)==((0 in e and 1 in e) or max(e)<4)
            stats["histories"]+=1
        h=-sum(v/total*log(v/total) for v in signal.values())
        assert abs(kl-(lhs-log(total)+h))<1e-8
        stats["orders"]+=total

    for D in designs:
        P=pasches(D)
        assert len(P)==7
        # At a fixed missing edge the other three form a loose triangle.
        # Average over all prefixes, then sum over assignments and candidates.
        for j in range(3,7):
            prefixes=list(combinations(D,j))
            left=right=0
            for earlier in combinations(D,3):
                if len(set().union(*earlier))!=6:
                    continue
                names=Counter(x for e in earlier for x in e)
                new=tuple(sorted(x for x in names if names[x]==1))
                owners={B for B in D if len(set(B)&set(new))>=2}
                assert not owners.intersection(earlier)
                assert len(new)==3
                extension=[p for p in prefixes if set(earlier)<=set(p)]
                actual=sum(new in avail(p) for p in extension)
                expected=comb(4-len(owners),j-3)
                assert actual==expected
                assert actual>=len(extension)*(1-Q(3*(j-3),4))
                left+=len(extension)
                right+=1
                stats["available"]+=1
            assert Q(left,len(prefixes))==Q(comb(j,3),comb(7,3))*right
        # Each chosen rooted record is charged once when the root arrives last.
        for mark in D:
            roots={B:next(c for c in P if mark in c and B in c)
                   for B in D if B!=mark and any({B,mark}<=c for c in P)}
            ordered=0
            for j in range(3,6):
                for past in combinations(D,j):
                    for B,C in roots.items():
                        if B in past or not (C-{B})<=set(past):
                            continue
                        assert mark in past and B in avail(past)
                        ordered+=factorial(j)*factorial(6-j)
            assert Q(ordered,factorial(7))==Q(len(roots)*comb(6,4),4*comb(7,4))
            stats["roots"]+=len(roots)


def counts():
    # Degree and factorial pairs, allowing extra coincidences in the real examples.
    for n,t,blocks in models():
        r=len(next(iter(blocks)))
        if (r,t) not in ((3,2),(4,3)) or n>16:
            continue
        if t==2:
            C=pasches(blocks)
        else:
            C=[frozenset(c) for c in combinations(blocks,3)
               if len(set().union(*c))==6]
        for B in blocks:
            copies=[c for c in C if B in c]
            free=overlap=0
            for x,y in permutations(copies,2):
                U=set().union(*x)|set().union(*y)
                d=len(U)-(r-t)*len(x|y)
                if (set().union(*x)&set().union(*y))==B:
                    assert d==t
                    free+=1
                else:
                    assert d<t
                    overlap+=1
            assert free+overlap==len(copies)*(len(copies)-1)
            stats["free"]+=free
            stats["overlap"]+=overlap
        stats["models"]+=1


if __name__=="__main__":
    test_order()
    counts()
    print(dict(stats))
