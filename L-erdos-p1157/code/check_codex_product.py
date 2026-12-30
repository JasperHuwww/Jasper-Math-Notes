"""Finite bookkeeping for product-columns.md and intermediate-columns.md."""
from collections import Counter
from itertools import product
from random import Random


def six_cycle(counts):
    # Edges i have label i. Each endpoint mark row is + at its two incident labels.
    for seed in range(5000):
        rng=Random(1157+seed)
        marks=[[1 if s in (i,(i-1)%6) else rng.choice((-1,1))
                for s in range(6)] for i in range(6)]
        u=[[marks[i][s]*marks[(i+1)%6][s] for s in range(6)] for i in range(6)]
        values={(i,j):u[i][j]*u[j][i] for i in range(6) for j in range(i)}
        assert sum(v<0 for v in values.values())%2==0
        if all(v<0 for (i,j),v in values.items() if i-j in (1,5)):
            assert any(v>0 for (i,j),v in values.items() if i-j not in (1,5))
            counts['cycles with adjacent flips']+=1
        counts['six-cycle signs']+=1


def bias(counts):
    # Entries are F,H,w*g. No error is allowed on the union of the two marks.
    states=[(a,b,c) for a,b,c in product((-1,1),repeat=3)
            if (a==b==-1 or c==1)]
    for n in (2,4,6,8):
        for row in product(states,repeat=n):
            f,h,g=zip(*row)
            if sum(f)!=0 or sum(h)!=0:
                continue
            mu=sum(g)
            nu=sum(a*c for a,c in zip(f,g))
            assert mu>=sum(a!=b for a,b in zip(f,h))
            assert mu+nu==n
            assert mu*nu==sum(a*b*c for a,b in zip(f,g) for c in g)
            counts['balanced active masks']+=1


def packing(counts):
    rng=Random(1157)
    for n in range(2,38):
        for _ in range(20):
            w=[rng.choice((-1,1)) for _ in range(n)]
            cols=[[rng.choice((-1,1)) for _ in range(n)] for _ in range(n)]
            for a in range(1,n+1):
                keep=[x for x in cols if sum(s*t for s,t in zip(x,w))>=a]
                m=len(keep)
                if not m:
                    continue
                q=sum(2*n*sum(s*t for s,t in zip(x,y))>=a*a
                      for x in keep for y in keep)
                assert 2*q*n*n>=m*m*a*a
                counts['common-vector inequalities']+=1


if __name__=='__main__':
    counts=Counter()
    six_cycle(counts)
    bias(counts)
    packing(counts)
    print(dict(counts))
