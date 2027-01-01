"""Exact residual-prefix checks and subpattern counts. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from fractions import Fraction as Q


def fano():
    points=range(7)
    candidates=list(map(frozenset,combinations(points,3)))
    pairs=list(map(frozenset,combinations(points,2)))
    by_pair={x:[b for b in candidates if x<=b] for x in pairs}
    # Complete the first uncovered pair, trying all possible third points.
    def rec(sofar, missing):
        if not missing:
            yield frozenset(sofar)
            return
        x=next(x for x in pairs if x in missing)
        for b in by_pair[x]:
            cover={p for p in pairs if p<=b}
            if cover<=missing:
                yield from rec(sofar+[b],missing-cover)
    all_designs=list(rec([],set(pairs)))
    assert len(set(all_designs))==len(all_designs)==30
    completions=defaultdict(list)
    for D in all_designs:
        for m in range(8):
            for R in combinations(D,m):
                completions[frozenset(R)].append(D)
    ratios=Counter()
    for prefix,family in completions.items():
        m=len(prefix)
        ratios[m]+=Q(len(family),30*comb(7,m))
        missing=[x for x in pairs if not any(x<=b for b in prefix)]
        residual=[b for b in candidates if all(len(b&a)<2 for a in prefix)]
        assert sum(len(set(by_pair[x])&set(residual)) for x in missing)==3*len(residual)
        # Jensen over both the random priority at a free step and the completion.
        # Given the completion, a candidate meeting j actual residual blocks
        # has integrated availability 1/j conditional on freedom.
        upper=Q(1)
        for x in missing:
            avg=0
            for full in family:
                for b in by_pair[x]:
                    if b in residual:
                        j=sum(len(b&a)>=2 for a in full-prefix)
                        assert j==(1 if b in full else 3)
                        avg+=Q(1,j)
            upper*=avg/len(family)
        assert len(family)**3<=upper
    assert ratios=={m:1 for m in range(8)}
    # Exact expected number of survivors under a random m-block prefix.
    for m in range(8):
        mean=sum(len(fam)*sum(all(len(b&a)<2 for a in P) for b in candidates)
                 for P,fam in completions.items() if len(P)==m)
        assert mean==30*(7*comb(6,m)+28*comb(4,m))
    return len(completions),sum(map(len,completions.values()))


def patterns():
    count=0
    for k in range(3,18):
        edges=[{0,1,2}]+[{i%3,i+2,i+3} for i in range(1,k)]
        colours=[0,1,2]+[(j-1)%3 for j in range(k)]
        assert all({colours[v] for v in edge}=={0,1,2} for edge in edges)
        for j in range(2,k+1):
            for J in combinations(edges,j):
                assert len(set.union(*J))>=j+3
                count+=1
    return count


if __name__=="__main__":
    print(fano(),patterns())
