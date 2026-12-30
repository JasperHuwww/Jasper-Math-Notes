"""Analyze external donor components by growing at most two new blocks.
The inputs are the canonical core expansions printed by fancheck.cpp.
"""
import sys
from pathlib import Path
from itertools import combinations
from fractions import Fraction
from collections import Counter
import json
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder))
from check_components import components


def successors(H):
    n=len(H)+3
    covered={tuple(sorted(p)) for b in H for p in combinations(b,2)}
    for x,y in combinations(range(n),2):
        if (x,y) not in covered:
            yield H+[frozenset([x,y,n])]


def examine(H,K,X):
    cs=list(components(H))
    if not any(C==K for B,C,L in cs):
        return None
    d=Fraction(0)
    for B,C,L in cs:
        t=len(C&X)
        if t:
            assert 2*len(C)>3*L
            d+=Fraction((2*len(C)-3*L)*t,len(C))
    return d


def augment(H,K,X):
    yield H
    if len(H)==13: return
    for J in successors(H):
        if examine(J,K,X) is None:
            continue
        yield J
        if len(J)<13:
            yield from successors(J)


def analyse(row):
    m,p,e,a,x,b=map(int,row.split()[:6])
    H=[frozenset(ord(c)-97 for c in t) for t in row.split()[6:]]
    cs=list(components(H))
    K=max((C for B,C,L in cs),key=len)
    X=set().union(*(C for B,C,L in cs))-K
    assert len(X)==x and len(K)==a
    if m in (9,10):
        drop=tuple(min(sum(not set(pair)&set(R) for pair in K)
                       for R in combinations(range(m),t)) for t in (3,4))
    else:
        drop=()
    counts=Counter()
    lowest=None
    if e>0 and m<=12:
        for J in augment(H,K,X):
            d=examine(J,K,X)
            if d is None: continue
            counts[len(J)-m]+=1
            if lowest is None or d<lowest[0]:
                lowest=(d,[''.join(chr(i+97) for i in sorted(t)) for t in J])
    return drop,counts,lowest


def main():
    keydir=folder/'tmp'/'fans_v1'
    for m in range(9,13):
        for p in range(3,m-5):
            src=keydir/f'{m}-{p}.txt'
            output=keydir/f'{m}-{p}.charges'
            if output.exists():
                print(output.read_text(),flush=True)
                continue
            batch=[]
            for row in src.read_text().splitlines():
                e=int(row.split()[2])
                if m>=11 and e==0:continue
                batch.append((e,analyse(row)))
            result={}
            for e in sorted(set(e for e,t in batch)):
                scores=[t for f,t in batch if f==e]
                drop=[min(v) for v in zip(*(d for d,c,w in scores))]
                counts=sum((c for d,c,w in scores),Counter())
                best=min((w for d,c,w in scores if w is not None),default=None)
                result[e]=[drop,counts,[str(best[0]),best[1]] if best else None]
            tmp=output.with_suffix('.next')
            tmp.write_text(json.dumps([m,p,result]))
            tmp.replace(output)
            print(output.read_text(),flush=True)


if __name__=='__main__':
    main()
