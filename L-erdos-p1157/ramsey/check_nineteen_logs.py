"""Independent accounting of the 76 required (size, maximum degree) records."""
from pathlib import Path
from collections import Counter
import re

base=Path(__file__).resolve().parent
rates={11:(1,4,7),12:(1,3,9),13:(1,2,9),14:(1,2,9),15:(2,4,9),
       16:(2,1,9),17:(2,2,9),18:(5,2,9)}
seen=set()
totals=Counter()
for file in ['eighteen-five-low','eighteen-five-high','nineteen-five-checks']:
    subtotal=Counter()
    for block in (base/(file+'.txt')).read_text().split('branch ')[1:]:
        lines=iter(block.splitlines())
        m,d,p,h,l=map(int,next(lines).split())
        if file.startswith('eighteen') and m!=16:
            continue
        assert (m==16)==file.startswith('eighteen')
        assert (m,d) not in seen and 5<=d<m
        capped=m!=16 or d>=14
        assert capped==(file!='eighteen-five-low')
        assert (p,h-(2 if m==16 and capped else 0),l)==rates[m]
        seen.add((m,d))
        subtotal['branches']+=1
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
            subtotal.update(layers=1,keys=k,attempts=n,expanded=o,tested=t,terminal=t-parents)
            parents=k
        assert parents==0 and next(lines)==f'finished {m} {d}'
        if capped:
            g=re.fullmatch(r'permutation caps (\d+)',next(lines))
            subtotal['caps']+=int(g[1])
        assert not list(lines)
    print(file,dict(subtotal))
    totals.update(subtotal)
assert seen=={(m,d) for m in range(11,19) for d in range(5,m)}
print('total',dict(totals))
