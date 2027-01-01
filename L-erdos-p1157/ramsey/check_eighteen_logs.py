"""Audit branch coverage, applied coefficients and exact layer accounting."""
from pathlib import Path
from collections import Counter
import re
here=Path(__file__).resolve().parent
runs={}
prices={11:(1,3,7),12:(1,2,9),13:(1,1,9),14:(1,1,9),15:(2,2,9),16:(2,1,9),17:(5,1,9)}
hist=Counter()
totals=Counter()
for kind in ['low','high']:
    lines=iter((here/('eighteen-five-'+kind+'.txt')).read_text().splitlines())
    for line in lines:
        assert line.startswith('branch ')
        m,d,p,h,l=map(int,line.split()[1:])
        assert (m,d) not in runs and 5<=d<m
        high=m>=16 and d>=14
        assert high==(kind=='high')
        P,H,L=prices[m]
        assert p==P and h>=H and l==L
        assert h==H+(2 if high and m==16 else 1 if high else 0)
        size=1
        for i in range(3,m+1):
            prev=size
            match=re.fullmatch(r'(\d+) (\d+) layer (\d+) attempts (\d+) families (\d+) expanded (\d+) tested (\d+)',next(lines))
            M,D,I,n,k,o,t=map(int,match.groups())
            assert (M,D,I)==(m,d,i)
            assert t>=size and (i==m or t==size)
            assert 0<=k<=n and 0<=o<=size
            if i==3:
                assert n==18 and k==2
            if not size:
                assert not any((o,t,n,k))
            size=k
            totals.update(layers=1,keys=k,attempts=n,expanded=o,tested=t)
            if i==m:
                totals['terminal calls']+=t-prev
        assert not size
        assert next(lines)==f'finished {m} {d}'
        if high:
            word,key,c=next(lines).split()
            assert word=='permutation' and key=='caps' and int(c)>0
            totals['caps']+=int(c)
        runs[m,d]=(p,h,l)
        hist[m]+=1
assert set(runs)=={(m,d) for m in range(11,18) for d in range(5,m)}
print(len(runs),dict(hist),dict(totals))
