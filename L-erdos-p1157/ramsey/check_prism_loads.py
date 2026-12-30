"""Finite tests of the two arm bounds, tip selection, and angle multiplicities."""
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from random import Random
from math import isqrt, sqrt, fsum

from check_isolated_arcs import systems
from check_prism_obstruction import links
from check_prism_slopes import triangles

rng = Random(812391)
stats = Counter()
axes = range(3)
perms = tuple(permutations(axes))


def check(E,n,keep):
    E = set(E)
    at = links(E)

    def edge(i,j,a,b):
        if (i,j,a,b) in at:
            values = {i:a,j:b,3-i-j:at[i,j,a,b]}
            return tuple(values[z] for z in axes)

    def arm(w,h,i):
        return h[:i]+(w[i],)+h[i+1:]

    D = Counter()
    positives = defaultdict(Counter)
    for k,i,j in perms:
        if i>j:
            continue
        by = defaultdict(list)
        for e in E:
            by[e[k]].append(e)
        for row in by.values():
            for e,h in permutations(row,2):
                u,v = edge(i,j,e[i],h[j]),edge(i,j,h[i],e[j])
                if not u and not v:
                    D[e,k]+=1
                if u and v:
                    positives[frozenset((e,h,u,v))][k]+=1
    for A,c in positives.items():
        size = sum(len(set(row)) for row in zip(*A))
        assert len(A)==4 and size in (6,7)
        assert sorted(c.values())==([4,4,4] if size==6 else [2])
        stats['positive_sets_'+str(size)]+=1
    T = defaultdict(list)
    for w,h,_ in triangles(E,n):
        if rng.random()<=keep:
            T[w].append(h)
    weights = {w:rng.randrange(17) for w in T}  # numerator with denominator 16
    first = sum(map(len,T.values()))
    J = fsum(len(A)**1.5 for A in T.values())
    W = sum(len(A)**2 for A in T.values())
    if first:
        L = (J/first)**2
        assert first*L <= W+1e-8
        for theta in (.05,.25,.5,.9):
            vol = fsum(min(1,theta*sqrt(L/len(A)))*len(A)**2 for A in T.values())
            assert theta*(1-theta/4)*L*first-1e-8<=vol<=theta*L*first+1e-8
            stats['clipped']+=1
    for i,j,k in perms:
        U = Counter()
        V = Counter()
        C2 = {e:D[e,i]*D[e,j] for e in E}
        for e in E:
            a = sum((i,j,e[i],b) in at and (j,k,b,e[k]) in at for b in range(n))
            U[e]=a
            t = sum((i,j,b,e[j]) in at and (i,k,b,e[k]) in at for b in range(n))
            V[e]=t
        cap = [Counter(),Counter()]
        occ = [Counter(),Counter()]
        misses = [defaultdict(list),defaultdict(list)]
        for w,A in T.items():
            m = len(A)
            b = weights[w]
            hits = set()
            for h in A:
                for s,p in enumerate((arm(w,h,j),arm(w,h,i))):
                    occ[s][p]+=1
                    cap[s][p]+=(m-1)*b*b
            for h,g in permutations(A,2):
                e = edge(i,j,h[i],g[j])
                if not e:
                    continue
                hits.add((h,g))
                if any((u,v,l[u],r[v]) in at for u,v in ((i,k),(j,k))
                       for l,r in ((h,g),(g,h))):
                    continue
                if any((u,k,w[u],e[k]) in at for u in (i,j)):
                    continue
                p,q = arm(w,h,j),arm(w,g,i)
                misses[0][p].append((m,b))
                misses[1][q].append((m,b))
                stats['failures']+=1
                stats['weighted_numerator']+=b
            r = isqrt(b*m*m//16)
            assert 16*r*r<=b*m*m<16*(r+1)**2
            assert 16*r*(r-1)<=b*m*(m-1)
            if hits:
                # The actual selected set minimizes the ordered count.
                best = min(sum((x,y) in hits for x,y in permutations(B,2))
                           for B in combinations(A,r))
                assert 16*best<=b*len(hits)
                stats['nonempty_hit_lists']+=1
                if 1<r<m:
                    stats['nontrivial_minima']+=1
        for s,bounds in enumerate((U,V)):
            for e,v in occ[s].items():
                assert v<=bounds[e]<=n
                stats['arm_counts']+=1
            for e,items in misses[s].items():
                assert len(items)<=C2[e]
                assert sum(b for m,b in items)**2 <= C2[e]*cap[s][e]
                assert fsum(1/sqrt(m-1) for m,b in items)**2 <= C2[e]*occ[s][e]+1e-8
                stats['occupied_arm_tests']+=1
            loads = Counter()
            for w,A in T.items():
                for h in A:
                    loads[arm(w,h,(j,i)[s])]+=len(A)-1
            assert sum(v*v for v in loads.values())<=n*sum(len(A)*(len(A)-1)**2 for A in T.values())
            stats['third_moments']+=1
    stats['boards']+=1


if __name__=='__main__':
    for n,E in systems():
        check(E,n,1)
    for n in (8,16):
        for trial in range(32):
            rate=(.16,.33,.51,.73)[trial%4]
            E={(i,j,i^j) for i,j in product(range(n),repeat=2) if (i or j)
               and ((trial%2 and (i==j or not i or not j)) or rng.random()<rate)}
            check(E,n,[.55,1,.85][trial%3])
    for n in (4,8,16):
        # Sparse table with a large tip. Only a few crosses are filled.
        E={(i,j,i^j) for i,j in product(range(n),repeat=2)
           if (i or j) and (i==j or not i or not j or (i==1 and j>1))}
        check(E,n,1)
    assert stats['failures'] and stats['weighted_numerator'] and stats['nontrivial_minima']
    print(dict(stats))
