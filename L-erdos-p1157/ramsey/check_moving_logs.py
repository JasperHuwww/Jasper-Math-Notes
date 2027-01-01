"""Check the size/degree coverage, parameters and layer totals of the moving search."""
from pathlib import Path
from collections import Counter
import re

base=Path(__file__).resolve().parent
seen=set()
totals=Counter()
largest=(0,None)
preamble,*records=(base/'moving-five-checks.txt').read_text().split('branch ')
assert not preamble
for block in records:
    lines=iter(block.splitlines())
    m,d,p,h,l=map(int,next(lines).split())
    assert (m,d) not in seen and 11<=m<=18 and 5<=d<m
    assert (p,h,l)==(3,5,1+m//2)
    seen.add((m,d))
    totals['branches']+=1
    parents=1
    for layer in range(3,m+1):
        match=re.fullmatch(r'(\d+) (\d+) layer (\d+) attempts (\d+) families (\d+) expanded (\d+) tested (\d+)',next(lines))
        M,D,L,n,k,o,t=map(int,match.groups())
        assert (M,D,L)==(m,d,layer)
        assert t>=parents and (layer==m or t==parents)
        assert 0<=k<=n and 0<=o<=parents
        assert parents or not any((o,t,n,k))
        if layer==3:
            assert n==18 and k==2
        totals.update(layers=1,keys=k,attempts=n,expanded=o,tested=t,terminal=t-parents)
        if k>largest[0]:
            largest=(k,(m,d,layer))
        parents=k
    assert parents==0 and next(lines)==f'finished {m} {d}'
    g=re.fullmatch(r'permutation caps (\d+)',next(lines))
    totals['caps']+=int(g[1])
    assert not list(lines)
assert seen=={(m,d) for m in range(11,19) for d in range(5,m)}
print('total',dict(totals))
print('peak layer',largest)
