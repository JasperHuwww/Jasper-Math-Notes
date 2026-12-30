"""Exact finite bookkeeping for power-mask-removal. No asymptotic tests."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157270)
stats = Counter()


def rounding(P):
    """Enumerate both branches of alternating path/cycle rounding."""
    graph = defaultdict(list)
    for (a,c), w in P.items():
        if 0 < w < 1:
            graph[(0,a)].append((1,c))
            graph[(1,c)].append((0,a))
    if not graph:
        yield Q(1), {a:c for (a,c), w in P.items() if w}
        return
    start = min(graph, key=lambda x:len(graph[x]))
    path = [start]
    while True:
        new = [x for x in graph[path[-1]] if len(path)==1 or x != path[-2]]
        if not new:
            assert len(graph[start])==1 and path[0][0]==path[-1][0]==1
            stats["leaf splits"] += 1
            break
        if new[0] in path:
            path = path[path.index(new[0]):]+[new[0]]
            stats["cycle splits"] += 1
            break
        path.append(new[0])
    assert len(path) >= 3 and len(path) % 2 == 1
    alt = {tuple(v[1] for v in sorted((p,q))):(-1)**i
           for i,(p,q) in enumerate(zip(path,path[1:]))}
    def step(sign):
        return min(1-P[k] if sign*w>0 else P[k] for k,w in alt.items())
    t,h = step(1),step(-1)
    for d,prob in [(t,h/(h+t)),(-h,t/(h+t))]:
        M = P.copy()
        for k,r in alt.items():
            M[k] += d*r
        for weight,assignment in rounding(M):
            yield prob*weight,assignment


def decomposed(rows):
    P = {(i,j):Q(x,sum(row)) for i,row in enumerate(rows) if sum(row)
         for j,x in enumerate(row) if x}
    loads = Counter()
    for (i,j),w in P.items():
        loads[j] += w
    outs = list(rounding(P))
    assert sum(p for p,A in outs)==1
    mean = Counter()
    for p,A in outs:
        assert set(A)=={i for i,j in P}
        counts = Counter(A.values())
        for j,l in loads.items():
            assert l.__floor__()<=counts[j]<=l.__ceil__()
        for i,j in A.items():
            mean[i,j] += p
    assert mean==P
    stats["rounded outcomes"] += len(outs)
    return P,outs


def test_composition():
    n = 3
    grid = [[rng.randrange(4) if rng.random()<.7 else 0 for j in range(n)]
            for i in range(n)]
    P,D = decomposed(grid)
    R,E = decomposed(list(zip(*grid)))
    g = [[rng.choice([-1,1]) for j in range(n)] for i in range(n)]
    dist = {(i,k):sum(a!=b for a,b in zip(g[i],g[k]))
            for i,k in product(range(n),repeat=2)}
    predicted = sum(w*R.get((j,k),0)*dist[i,k]
                    for (i,j),w in P.items() for k in range(n))
    realized = sum(p*r*sum(dist[i,B[j]] for i,j in A.items())
                   for p,A in D for r,B in E)
    assert predicted==realized
    stats["compositions"] += 1
    stats["nonzero composition error"] += bool(predicted)


def thin(n):
    w = {(a,c):Q(rng.randrange(1,6),5*n)
         for a,c in product(range(n),repeat=2) if rng.randrange(3)}
    assert all(sum(x for k,x in w.items() if k[j]==i)<=1
               for i in range(n) for j in range(2))
    hits = Counter()
    for bits in product([0,1],repeat=len(w)):
        keep = {k for b,k in zip(bits,w) if b}
        prob = Q(1)
        for k,x in w.items():
            prob *= x/4 if k in keep else 1-x/4
        for (a,c) in keep:
            if sum(i==a or j==c for i,j in keep)==1:
                hits[a,c] += prob
        stats["coin outcomes"] += 1
    for k,x in w.items():
        assert x/8<=hits[k]<=x/4
        stats["survival bounds"] += 1
    return hits


def moment():
    probs = [h.get((0,0),0) for h in (thin(2) for _ in range(4))]
    m = sum(probs)
    m2 = Q(0)
    for bits in product([0,1],repeat=4):
        p = Q(1)
        for x,b in zip(probs,bits):
            p *= x if b else 1-x
        m2 += p*sum(bits)**2
    assert m2<=m*(1+m)
    stats["second moments"] += 1


if __name__=="__main__":
    for _ in range(200):
        moment()
        test_composition()
    print(sorted(stats.items()))
