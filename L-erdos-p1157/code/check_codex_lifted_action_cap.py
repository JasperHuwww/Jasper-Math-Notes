"""Exact tests on noncommutative bases with unrelated and incomplete fibres."""

from collections import defaultdict
from itertools import product, permutations
from random import Random


def trial(rng,b,c):
    G=list(permutations(range(3)))
    idx={x:i for i,x in enumerate(G)}
    op=[[idx[tuple(x[i] for i in y)] for y in G] for x in G]
    inv=[a.index(0) for a in op]
    def label(x,y):
        return op[x][inv[y]]
    def sample(k):
        return rng.sample(range(k),k)
    cells={}
    rows,cols={},{}
    where=defaultdict(list)
    size=defaultdict(int)
    for x,y in product(range(6),repeat=2):
        u,v,w=sample(b),sample(b),sample(c)
        for r,s in product(range(b),repeat=2):
            if rng.randrange(7)==0:
                continue
            l=w[(u[r]+v[s])%b]
            z=label(x,y)
            assert (x,y,r,l) not in rows and (x,y,s,l) not in cols
            rows[x,y,r,l]=s
            cols[x,y,s,l]=r
            cells[x,y,r,s]=(z,l)
            where[z,l].append((x,y,r,s))
            size[x,y,l]+=1
    direct=0
    for occ in where.values():
        for (u,y,rr,s),(x,v,r,ss) in product(occ,repeat=2):
            direct+=int((x,y,r,s) in cells and (u,v,rr,ss) in cells)
    via=exchanges=misses=factor=0
    for x,y,t,l in product(range(6),range(6),range(6),range(c)):
        u,v=op[x][inv[t]],op[y][t]
        assert label(u,y)==label(x,v)
        valid=0
        for r,s in product(range(b),repeat=2):
            rr=cols.get((u,y,s,l))
            ss=rows.get((x,v,r,l))
            if rr is None or ss is None:
                misses+=1
                continue
            valid+=1
            assert cols[op[u][t],v,ss,l]==r
            assert rows[u,op[v][inv[t]],rr,l]==s
            assert cells[u,y,rr,s]==cells[x,v,r,ss]
            exchanges+=1
            via+=int((x,y,r,s) in cells and (u,v,rr,ss) in cells)
        assert valid==size[u,y,l]*size[x,v,l]
        factor+=1
    assert via==direct
    return via,exchanges,misses,factor


if __name__=="__main__":
    rng=Random(633)
    out=[trial(rng,b,b+k) for b in range(1,7) for k in range(4) for _ in range(3)]
    print(len(out),"scores, exchanges, missing pairs, factorization",
          [sum(col) for col in zip(*out)])
