"""Relate the rooted census to the internal-core census by orbit counting."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_components import components,check_fans


@lru_cache(maxsize=None)
def automorphisms(core):
    degrees=Counter(x for b in core for x in b)
    triples=set(map(frozenset,core))
    adj={x:set() for x in degrees}
    for b in core:
        for x,y in combinations(b,2):
            adj[x].add(y)
            adj[y].add(x)
    signature={x:(d,tuple(sorted(degrees[y] for y in adj[x]))) for x,d in degrees.items()}
    choices={x:[y for y in degrees if signature[x]==signature[y]] for x in degrees}
    order=sorted(degrees,key=lambda a:len(choices[a]))
    tails={x:[set(t)-{x} for t in triples if x in t] for x in degrees}
    def dfs(idx,match):
        if idx==len(order):return 1
        x=order[idx]
        total=0
        for y in choices[x]:
            if y in match.values():continue
            if any((u in adj[x])!=(v in adj[y]) for u,v in match.items()):continue
            if any(frozenset([match[a],match[b],y]) not in triples
                   for a,b in tails[x] if a in match and b in match):
                continue
            match[x]=y
            total+=dfs(idx+1,match)
            del match[x]
        return total
    return dfs(0,{})


def check():
    folder=Path(__file__).resolve().parent/'tmp'/'fans_v1'
    counts=Counter()
    inspected=0
    for m in range(9,15):
        for p in range(3,m-5):
            with (folder/f'{m}-{p}.txt').open() as records:
                for i,row in enumerate(records):
                    data=row.split()
                    size,inside,e,a,x,b=map(int,data[:6])
                    assert (size,inside)==(m,p)
                    core=tuple(data[6:6+p])
                    aut=automorphisms(core)
                    assert aut>0 and (e+2*a)%3==0
                    counts[m,e>0]+=Fraction(2*(e+2*a),aut)
                    if i%97==0:
                        H=list(map(frozenset,data[6:]))
                        cs=list(components(H))
                        B,K,L=max(cs,key=lambda t:len(t[1]))
                        assert len(B)==m and len(K)==a and 3*L-2*a==e
                        assert sum(len(C) for _,C,_ in cs)==x+a
                        check_fans(H,B,K,L)
                        inspected+=1
    # Raw labelled outputs of rooted.cpp (v1), no core or fan pruning.
    baseline={9:(16,0),10:(666,0),11:(12540,315),
              12:(165572,11424),13:(1832016,225246)}
    for m in range(9,15):
        totals=(counts[m,False],counts[m,True])
        assert all(t.denominator==1 for t in totals)
        if m in baseline:assert totals==baseline[m],(m,totals)
        print(m,*map(int,totals))
    print("sampled families",inspected)


if __name__=='__main__':
    check()
