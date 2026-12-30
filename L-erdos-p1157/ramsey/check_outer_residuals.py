"""Rational and finite-table checks for three residual calculations.

The column insertion tests check changes of variables with masks. The
positive-proportion implication uses removal, not a finite row test.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random
from check_missing_energy import systems, decompose
from check_pivot_transfer import projection


def prices(stats):
    phi = lambda x: 2*x-x*x
    for i in range(25):
        y = Q(i,24)
        for j,k in product(range(25),repeat=2):
            c,v = 2*y*Q(j,24),Q(k,24)
            assert y-phi(y+v)<=v
            assert y-phi(y-c-v)<=min(3*c+3*v,2*c+5*v)
            assert (2*y-phi(y+v)-phi(y-c-v))/2<=Q(5,2)*(c+v)
            stats["score price triples"]+=1


def pair_bounds(stats):
    # All type masses on the common denominator 32. The 00 change
    # can be twice its own mass. Extra changes on 10 and 01 are separate.
    for i in range(17):
        a = Q(i,16)
        m = (1-a)/2
        for e0,u,v in product(range(2*i+1),range(17-i),range(17-i)):
            r,s,t = Q(e0,32),Q(u,32),Q(v,32)
            q = r+s+t
            assert 0<=q<=1
            if q>=a:
                continue
            d = a+s+t-q*q
            c1,c2 = a-q+2*s, a-q+2*t
            low = (a-q)**2/(a+min(q,m)-q*q)
            high = (a-q)**2/(a-q*q)
            assert min(c1,c2)**2/d>=low
            assert (c1+c2)**2/(4*d)>=high>=low
            stats["conditional score bounds"]+=1
        lo,hi = Q(1),Q(1)
        for j in range(129):
            q = Q(j,128)
            low = (a-q)**2/(a+min(q,m)-q*q) if q<a else 0
            high = (a-q)**2/(a-q*q) if q<a else 0
            assert lo>=low>=0 and hi>=high>=0
            lo,hi = low,high
            stats["monotonicity points"]+=1


def masks(n,edges,stats,rng):
    P = {(x,b):z for x,b,z in edges}
    T = {(b,z):x for x,b,z in edges}
    G = {(x,z) for x,b,z in edges}
    X = range(n)
    g = [[2*int((p,v) in G)-1 for v in X] for p in X]
    dec = decompose(g)
    triangles = []
    for i,b,t in edges:
        for s in X:
            if (i,s) not in P or (s,t) not in T:
                continue
            a,c = T[s,t],P[i,s]
            if ((a,b) not in P and (b,c) not in T and (a,c) not in G
                and rng.randrange(4)):
                triangles.append((a,b,c,i,s,t))
    if not triangles:
        return
    labels = {s for s in X if rng.randrange(3)}
    for data in (triangles,[row for row in triangles if row[4] in labels]):
        multiplicities = Counter(row[:3] for row in data)
        for u in range(1,1+max(multiplicities.values(),default=0)):
            short = [row for row in data if multiplicities[row[:3]]<=u]
            grouped = defaultdict(list)
            for a,b,c,i,s,t in short:
                grouped[a,b].append((s,c,t))
            for (a,b),rows in grouped.items():
                assert len(rows)==len({s for s,c,t in rows})
                assert len(rows)==len({t for s,c,t in rows})
                assert max(Counter(c for s,c,t in rows).values())<=u
                stats["surviving column loads"]+=1
    # The second term of the product error can have unbounded first
    # factor. Check the full denominators before and after the projection.
    for r,q in [(1,n//2),(n-1,1)]:
        f = [[(2*int((p,s) in P)-1)*int(s in labels) for s in X] for p in X]
        h = [[(2*int((s,z) in T)-1)*int(s in labels) for s in X] for z in X]
        df,_ = projection(decompose(f),r)
        dh,_ = projection(decompose(h),q)
        for s in labels:
            left = [(1+df[p][s])/2 for p in X]
            right = [(1+dh[z][s])/2 for z in X]
            assert sum(v*v for v in left)<=n+1.e-6
            err = lambda z: int((s,z) in T)-right[z]
            second = sum((left[p]*err(z))**2 for p,b,z in edges)
            assert second<=sum(v*v for v in left)*sum(err(z)**2 for z in X)+1.e-6
            full = sum((int((p,s) in P and (s,z) in T)-left[p]*right[z])**2
                       for p,b,z in edges)
            bound = 2*n*sum((int((p,s) in P)-left[p])**2+err(p)**2 for p in X)
            assert full<=bound+1.e-6
            stats["marked product errors"]+=1
    for k in sorted({0,1,n//2,n-1}):
        D,op = projection(dec,k)
        R = [[x-y for x,y in zip(row,head)] for row,head in zip(g,D)]
        mask = {(p,v) for p,v in product(X,repeat=2) if abs(R[p][v])>.25}
        col = [sum(R[p][v]**2 for p in X) for v in X]
        for v in X:
            assert abs(sum(R[p][v]*g[p][v] for p in X)-col[v])<1.e-6
            assert col[v]/n<=.25+(sum((p,v) in mask for p in X)/n)**.5+1.e-6
            stats["column thresholds"]+=1
        for axis in (2,5):
            pairset = defaultdict(set)
            graph = defaultdict(set)
            records,glued = Counter(),Counter()
            for row in triangles:
                a,b,c,i,s,t = row
                v = row[axis]
                assert v not in pairset[b,s] and (b,s) not in graph[v]
                pairset[b,s].add(v)
                graph[v].add((b,s))
                for p in X:
                    if (p,b) in P and (p,v) in mask:
                        records[v,(p,s) in P,(s,P[p,b]) in T]+=1
            for v,links in graph.items():
                for p,b,z in edges:
                    if (p,v) in mask:
                        for s in X:
                            if (b,s) in links:
                                glued[v,(p,s) in P,(s,z) in T]+=1
            assert records==glued
            stats["column mask records"]+=sum(records.values())
            for (b,s),vs in pairset.items():
                for i,j in product([True,False],repeat=2):
                    ps = [p for p in X if (p,b) in P and ((p,s) in P)==i
                          and ((s,P[p,b]) in T)==j]
                    pairing = sum(R[p][v]*(g[p][v]-R[p][v]) for p in ps for v in vs)
                    assert abs(pairing)<=n*(k**.5)*op+1.e-5
                    stats["restricted head pairings"]+=1


if __name__=="__main__":
    rng,stats = Random(555),Counter()
    prices(stats)
    pair_bounds(stats)
    for n,edges in systems():
        masks(n,edges,stats,rng)
    print(dict(stats))

