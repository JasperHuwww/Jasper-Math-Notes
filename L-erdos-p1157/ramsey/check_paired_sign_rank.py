"""Exact checks for paired-sign-rank.md. No matrix libraries required."""
from collections import defaultdict, Counter
from itertools import product, combinations
from fractions import Fraction


def crossing_graph(table, axes):
    adj=[{} for _ in table]
    for axis in axes:
        a,b=(axis+1)%3,(axis+2)%3
        loc={(e[a],e[b]):i for i,e in enumerate(table)}
        assert len(loc)==len(table)
        arms=defaultdict(list)
        for e in table:
            arms[e[axis]].append((e[a],e[b]))
        for s,entries in arms.items():
            for (x,y),(u,v) in combinations(entries,2):
                i,j=loc.get((x,v)),loc.get((u,y))
                if i is not None and j is not None:
                    key=(axis,s)
                    assert i!=j and key not in adj[i] and key not in adj[j]
                    adj[i][key]=j
                    adj[j][key]=i
    return adj


def components(adj):
    left=set(range(len(adj)))
    while left:
        part={left.pop()}
        todo=list(part)
        while todo:
            for j in adj[todo.pop()].values():
                if j not in part:
                    part.add(j)
                    left.remove(j)
                    todo.append(j)
        yield sorted(part)


def rank(rows):
    basis={}
    for row in rows:
        row=row[:]
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in basis:
                basis[j]=row
                break
            v=basis[j]
            row=[v[j]*x-row[j]*y for x,y in zip(row,v)]
    return len(basis)


def block(adj,ids,signs):
    pos={x:i for i,x in enumerate(ids)}
    mat=[]
    for i in ids:
        row=[0]*len(ids)
        for key,j in adj[i].items():
            row[pos[j]]+=signs[key]
        mat.append(row)
    return mat


def pairs(m):
    n=2*m
    table=[(x,y,x^y if x//2==y//2 else 2+n*x+y)
           for x in range(n) for y in range(n)]
    adj=crossing_graph(table,range(3))
    parts=list(components(adj))
    types=Counter()
    for ids in parts:
        assert len(ids)==4
        deg=len(set(adj[ids[0]].values()))
        assert all(len(set(adj[i].values()))==deg for i in ids)
        types[deg]+=1
        if deg==2:
            for a,b in product((-1,1),repeat=2):
                assert rank(block(adj,ids,{(2,0):a,(2,1):b}))==2
        else:
            assert deg==3
    assert types[2]==m*(m-1) and types[3]==m
    return types[2]


def additive():
    table=[(x,y,x^y if x!=y else 8+x) for x in range(8) for y in range(8)]
    adj=crossing_graph(table,[2])
    parts=list(components(adj))
    assert len(parts)==8 and all(len(ids)==8 for ids in parts)
    tau=0
    for ids in parts:
        edges=[(i,j) for i in ids for j in adj[i].values() if i<j]
        tau+=next(k for k in range(9) if any(
            all(i in cover or j in cover for i,j in edges)
            for cover in combinations(ids,k)))
    assert tau==49
    counts=Counter()
    for signs in product((-1,1),repeat=7):
        eps={(2,s+1):v for s,v in enumerate(signs)}
        counts[sum(rank(block(adj,ids,eps)) for ids in parts)]+=1
    avg=Fraction(sum(k*v for k,v in counts.items()),128)
    assert avg==Fraction(93,2)
    return tau,avg,sorted(counts.items())


if __name__=="__main__":
    print("four-cycles",sum(pairs(m) for m in range(1,11)))
    print("integral cover, mean rank, rank distribution",additive())
