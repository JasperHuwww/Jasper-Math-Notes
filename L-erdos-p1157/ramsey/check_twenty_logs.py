"""Check the size/degree coverage, parameters and layer totals of the 19-block search."""
from pathlib import Path
from collections import Counter
import re

base=Path(__file__).resolve().parent
seen=set()
totals=Counter()
largest=(0,None)
preamble,*records=(base/'twenty-five-checks.txt').read_text().split('branch ')
assert not preamble
for block in records:
    lines=iter(block.splitlines())
    m,d,p,h,l=map(int,next(lines).split())
    assert (m,d) not in seen and m==19 and 5<=d<=11
    assert (p,h,l)==(11,14,10)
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
assert seen=={(19,d) for d in range(5,12)}
assert {v for m,d in seen for v in (range(11,19) if d==11 else [d])}==set(range(5,19))
from run_twenty_five import core
assert core.key=='c7906ee9403ab84ee69eb8d90a56c4f6437cec24699f4162650ebab8390a7899'
for block in records:
    args=tuple(map(int,block.splitlines()[0].split()))
    assert (core.cache/('-'.join(map(str,args))+'.txt')).read_text()=='branch '+block
print('total',dict(totals))
print('peak layer',largest)

