"""Exact finite tests for light-chains.md. No removal or asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def paths(grid,d):
    result=[(v,) for v in grid]
    for _ in range(d):
        result=[p+(w,) for p in result for w in grid[p[-1]]]
    return result


def test(tab,n,rng,stats):
    stats["boards"]+=1
    F={(a,b):z for a,b,z in tab}
    M={(a,z):b for a,b,z in tab}
    T={(b,z):a for a,b,z in tab}
    ids=range(n)
    pairs=list(product(ids,repeat=2))
    moves={v:{x:(T[v[1],x],M[v[0],x]) for x in ids
              if (v[1],x) in T and (v[0],x) in M} for v in pairs}
    graph={v:{w:x for x,w in moves[v].items()} for v in pairs}
    assert all(len(adj)==len(moves[v]) and all(graph[w][v]==x for w,x in adj.items())
               for v,adj in graph.items())
    # Both orientations of the marked transitive corners.
    for x in ids:
        for i,t,u in permutations([a for a in ids if (a,x) in M],3):
            forward={(i,M[t,x]),(i,M[u,x]),(t,M[u,x])}
            if not forward<=F.keys():
                continue
            for b in (0,1):
                source,end=(i,u) if b else (u,i)
                v,d=M[source,x],M[t,x]
                slots={(t,v),(end,v),(end,d)}
                assert (slots if b==0 else {moves[q][x] for q in slots})==forward
                stats["corner orientations"]+=1

    # Numerators relative to the complete count. W is a squared Gram product.
    d=4
    walks=paths(graph,d)
    m=Counter((p[0],p[-1]) for p in paths(graph,2))
    N=[Counter((p[0],p[-1]) for p in paths(graph,s)) for s in range(d+1)]
    R={v:[rng.choice([-1,1]) if v in F else 0 for _ in ids] for v in pairs}
    # A test orthogonal splitting, no optimality used in the exterior estimates.
    W={(v,w):dot(R[v],R[w])**2 for v,w in product(pairs,repeat=2)}
    tail={(v,w):dot(R[v][1:],R[w][1:])**2 for v,w in product(pairs,repeat=2)}
    cost0=sum(R[v][0]**2 for v in pairs)
    # Include the uncut case for a nonempty core at these small orders.
    bound=n if len(tab)==n*n else max(1,(2*n)//3)
    family=[p for p in walks if all(m[p[i],p[i+2]]<=bound for i in range(d-1))
            and all(p[i] in F for i in range(0,d+1,2)) and rng.randrange(7)]
    stats["walks"]+=len(walks)
    stats["selected"]+=len(family)
    if bound<n:
        stats["selected below full scale"]+=len(family)
    intervals=[(i,j) for i in range(d) for j in range(i+2,d+1)]
    def key(p,i,j):
        return p[:i+1]+p[j:]
    for i,j in intervals:
        s=j-i
        keys=defaultdict(set)
        for p in family:
            keys[p[i],p[j]].add(p[i:j+1])
        assert all(len(v)<=bound*n**(s-2) for v in keys.values())
        WA,WB=Counter(),Counter()
        for p in walks:
            ends=p[0],p[-1]
            WA[p[i],p[j]]+=W[ends]
            WB[p[i],p[j]]+=tail[ends]
        # Independent calculation from unrestricted exterior path sums.
        lifted=dict(tail)
        for _ in range(i):
            lifted={(v,w):sum(lifted[a,w] for a in graph[v]) for v,w in product(pairs,repeat=2)}
        for _ in range(d-j):
            lifted={(v,w):sum(lifted[v,a] for a in graph[w]) for v,w in product(pairs,repeat=2)}
        assert sum(x*x for x in lifted.values())<=n**(2*(d-s))*sum(x*x for x in tail.values())
        assert sum(abs(WA[k]-WB[k]) for k in WA)<=2*cost0*n**(d+1)
        for (v,w),h in lifted.items():
            assert WB[v,w]==N[s][v,w]*h
            assert h<=n**(d-s+2)
            stats["exterior entries"]+=1
        for t in (Q(1,8),Q(1,3)):
            low={(v,w) for (v,w),h in lifted.items() if h<=n**(d-s+2)*t}
            paid=sum(W[p[0],p[-1]] for p in family if (p[i],p[j]) in low)
            assert paid<=n**(d+4)*t+2*cost0*n**(d+1)
            stats["weighted losses"]+=1
    # Delete whole exterior classes with cascading updates.
    old=len(family)
    charge=0
    threshold={ij:Q(n**(ij[1]-ij[0]-2)*3,2) for ij in intervals}
    seen=set()
    changed=True
    while changed:
        changed=False
        for i,j in intervals:
            sizes=Counter(key(p,i,j) for p in family)
            small={k for k,s in sizes.items() if s<threshold[i,j]}
            if small:
                changed=True
                keys={(i,j,k) for k in small}
                assert not keys&seen
                seen.update(keys)
                charge+=threshold[i,j]*len(small)
                family=[p for p in family if key(p,i,j) not in small]
    assert old-len(family)<=charge
    stats["removed classes"]+=len(seen)
    for L in range(2,d+1):
        prefixes={p[:L+1] for p in family}
        for i,j in intervals:
            if j<=L:
                c=Counter(key(p,i,j) for p in prefixes)
                assert all(a>=threshold[i,j] for a in c.values())
                stats["surviving prefix keys"]+=len(c)
    # A fixed pair of endpoints with one extra datum loses a factor n in the word.
    for s in range(2,d+1):
        by=Counter()
        for p in paths(graph,s):
            ends=p[0],p[-1]
            for i in range(s):
                by[ends,"letter",i,graph[p[i]][p[i+1]]]+=1
            for i in range(1,s):
                for a in (0,1):
                    by[ends,a,i,p[i][a]]+=1
        assert max(by.values(),default=0)<=n**(s-2)
        stats["one extra datum"]+=len(by)


def main():
    stats=Counter()
    rng=Random(393)
    for n in range(3,7):
        bases=[{(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)}]
        if n==6:
            perms=list(permutations(range(3)))
            bases.append({(a,b,perms.index(tuple(p[t] for t in q)))
                          for a,p in enumerate(perms) for b,q in enumerate(perms)})
        for base in bases:
            for c in [0,1,1,2,2,3]:
                test({e for e in base if rng.randrange(8)>=c},n,rng,stats)
    assert stats["surviving prefix keys"]>0
    print(dict(stats))


if __name__=="__main__":
    main()
