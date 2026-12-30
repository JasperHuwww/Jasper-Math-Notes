"""Finite compact models and exact angular counting identities, no limit tests."""
from collections import Counter
from itertools import product
from random import Random


def involutions(n, rng, stats):
    # Angular moves in a cyclic quotient, including nonsymmetric kernels.
    ids = range(n)
    pairs = list(product(ids,repeat=2))
    match = [[(t-x)%n for x in ids] for t in ids]
    def move(pair,t):
        x,i=pair
        return match[t][i],match[t][x]
    def step(v):
        return {p:sum(v[move(p,t)] for t in ids) for p in pairs}
    def dot(u,v):
        return sum(u[p]*v[p] for p in pairs)
    # Choose subsets, then an invariant with the entire rectangle removed.
    d = set(rng.sample(list(ids),rng.randint(1,max(1,n//3))))
    b = set(rng.sample(list(ids),rng.randint(1,max(1,n//3))))
    off = {(u-v)%n for u in d for v in b}
    seed = [rng.randint(1,7)*int(k not in off) for k in ids]
    k = {(x,i):seed[(x-i)%n] for x,i in pairs}
    mark = {(x,i):int(x in d and i in b) for x,i in pairs}
    first = step(mark)
    second=step(first)
    assert dot(k,mark)==dot(k,second)==0
    assert dot(mark,second)==dot(first,first)>=sum(mark.values())**2
    for p in pairs:
        assert sorted(move(p,t)[0] for t in ids)==list(ids)
        assert sorted(move(p,t)[1] for t in ids)==list(ids)
        stats["two-axis marginals"]+=1
    for t in ids:
        a = [[k[x,match[t][y]] for y in ids] for x in ids]
        for x,y in pairs:
            assert a[x][y]==a[y][x]
            dx=sum((k[x,i]-k[y,i])**2 for i in ids)
            dy=sum((k[p,match[t][x]]-k[p,match[t][y]])**2 for p in ids)
            assert dx==dy
            stats["matched row distances"]+=1
    stats["open-set returns"]+=1
    stats["nonsymmetric kernels"]+=int(any(k[p,q]!=k[q,p] for p,q in pairs))


def partial(n,rng,stats):
    ids=range(n)
    pairs=list(product(ids,repeat=2))
    r,s = [rng.sample(list(ids),n) for _ in range(2)]
    match=[[(x,i) for x,i in pairs if (r[x]+s[i])%n==t and rng.randrange(2)] for t in ids]
    k={p:rng.randrange(9) for p in pairs}
    source=Counter()
    square=mass=pair=0
    for m in match:
        for (x,i),(y,j) in product(m,repeat=2):
            square+=(k[x,j]-k[y,i])**2
            mass+=k[x,j]**2
            pair+=k[x,j]*k[y,i]
            source[x,j]+=1
            stats["cross load tests"]+=1
    assert square==2*(mass-pair)
    assert max(source.values(),default=0)<=n
    stats["partial hosts"]+=1


if __name__=="__main__":
    rng=Random(1157258)
    stats=Counter()
    for n in range(4,17):
        for run in range(15):
            involutions(n,rng,stats)
            partial(n,rng,stats)
    print(dict(stats))
