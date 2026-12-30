"""Finite audit of the four negative angles and the common three types."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

from check_isolated_arcs import systems
from check_prism_obstruction import links
from check_prism_slopes import triangles

axes = range(3)
orders = tuple(permutations(axes))
planes = [(i,j,k) for i,j,k in orders if i<j]
rng = Random(839004)
stats = Counter()


def check(n,E,keep=1):
    E = set(E)
    at = links(E)
    D = Counter()
    neg = set()
    for e,g in permutations(E,2):
        for i,j,k in planes:
            if e[k]==g[k] and (i,j,e[i],g[j]) not in at and (i,j,g[i],e[j]) not in at:
                neg.add((e,g,k))
                D[e,k]+=1

    def cell(i,j,x,y):
        if (i,j,x,y) in at:
            k=3-i-j
            return tuple({i:x,j:y,k:at[i,j,x,y]}[p] for p in axes)

    def arm(w,h,i):
        return h[:i]+(w[i],)+h[i+1:]

    T=defaultdict(list)
    for w,h,A in triangles(E,n):
        if rng.random()<=keep:
            T[w].append(h)
    W = sum(len(A)**2 for A in T.values())
    failed=[]
    used=set()
    for w,A in T.items():
        for h,g in permutations(A,2):
            stats['records']+=1
            base = {arm(w,v,k) for v in (h,g) for k in axes}
            hits = [(i,j,k,cell(i,j,h[i],g[j])) for i,j,k in orders
                    if (i,j,h[i],g[j]) in at]
            if len(set(q[2] for q in hits))>=2:
                stats['multi_plane']+=1
                continue
            for i,j,k,e in hits:
                if i>j:
                    continue
                extra = [cell(p,k,w[p],e[k]) for p in (i,j)]
                if any(extra):
                    for z in extra:
                        if z:
                            C=base|{z,e}
                            assert len(C)==8 and sum(len(set(row)) for row in zip(*C))==11
                            stats['secondary']+=1
                    continue
                R,Q,P,S=arm(w,h,i),arm(w,g,i),arm(w,h,j),arm(w,g,j)
                for x,y,p in [(R,Q,i),(Q,e,j),(e,P,i),(P,S,j)]:
                    assert (x,y,p) in neg
                    stats['negative_chain']+=1
                for pos,triple in enumerate([(R,Q,e),(Q,e,P),(e,P,S),(R,Q,P),(P,S,Q)]):
                    key=i,j,pos,triple
                    assert key not in used
                    used.add(key)
                    stats['injections']+=1
                assert cell(i,j,P[i],Q[j])==e
                assert cell(i,k,Q[i],P[k])==R
                assert cell(j,k,P[j],Q[k])==S
                assert cell(i,j,P[i],R[j])[k]==cell(i,j,S[i],Q[j])[k]==w[k]
                failed.append((i,j,k,w,h,g,R,Q,e,P,S))
    for cutoff in sorted({1,2,max(3,n//3)}):
        for test in list(combinations(axes,2))+[(0,1,2)]:
            B=sum(v for (e,p),v in D.items() if p in test)
            K={e for e in E if any(D[e,p]>=cutoff for p in test)}
            assert len(K)*cutoff<=B
            loads=Counter((k,e[k]) for e in K for k in axes)
            H=[{x for x in range(n) if loads[k,x]>=cutoff} for k in axes]
            assert all(len(U)*cutoff**2<=B for U in H)
            def light(h):
                return [p for p in axes if h[p] not in H[p]]
            def typ(h):
                a=light(h)
                return a[0] if len(a)==1 and a[0] in test else test[0]
            exceptions=Counter()
            active=0
            for i,j,k,w,h,g,R,Q,e,P,S in failed:
                if i not in test or j not in test:
                    continue
                exc=(P not in K,Q not in K,P in K and h[i] not in H[i],
                     Q in K and g[j] not in H[j],P in K and h[k] not in H[k],
                     Q in K and g[k] not in H[k])
                for r,bad in enumerate(exc):
                    if bad:
                        exceptions[i,j,r]+=1
                        stats['exception_'+str(r)]+=1
                if any(exc):
                    continue
                if not light(h) or not light(g):
                    stats['all_heavy_contact']+=1
                    continue
                assert (typ(h),typ(g))==(j,i)
                active+=1
                stats['typed_hits']+=1
            assert all(v<=cutoff*B for v in exceptions.values())
            I,J,U=H
            Js=defaultdict(set)
            for x in range(n):
                Js[x]={y for y in J if at.get((0,1,x,y)) in U}
            assert sum(map(len,Js.values()))<=len(J)*len(U)
            keys=set()
            same=largest=0
            for w,A in T.items():
                ctr=Counter(typ(v) for v in A)
                same+=sum(q*q for q in ctr.values())
                largest+=max(ctr.values())**2
                heavy=[h for h in A if not light(h)]
                for h in heavy:
                    x=w[0]
                    assert h[0] in I and h[1] in Js[x]
                    key=x,h[0],h[1]
                    assert key not in keys
                    keys.add(key)
                for h,g in permutations(heavy,2):
                    if cell(0,1,h[0],g[1]) and cell(0,2,h[0],at[0,1,w[0],g[1]]):
                        C={arm(w,v,p) for v in (h,g) for p in axes}
                        C.update((cell(0,1,h[0],g[1]),cell(0,2,h[0],g[2])))
                        assert len(C)==8 and sum(len(set(row)) for row in zip(*C))==11
                        stats['off_diagonal']+=1
            assert len(keys)<=len(I)*len(J)*len(U)
            assert len(test)*same>=W and len(test)**2*largest>=W
            assert 2*active<=W-same
            stats['masks']+=1
    stats['boards']+=1


if __name__=='__main__':
    for n,E in systems():
        check(n,E)
    for n in (8,16):
        for trial in range(45):
            rate=(.12,.28,.46,.66)[trial%4]
            E={(i,j,i^j) for i,j in product(range(n),repeat=2) if (i or j)
               and ((trial%2 and (i==j or not i or not j)) or rng.random()<rate)}
            check(n,E,[1,.65,.90][trial%3])
    # The sparse model is needed to exercise a hit surviving all filters.
    model={(0,1,1),(0,2,2),(1,0,1),(2,0,2),(1,1,0),(2,2,0),(1,2,3),
           (1,3,4),(3,2,5),(4,4,1),(5,5,1),(6,6,2),(7,7,2)}
    for perm in orders:
        check(8,{tuple(e[p] for p in perm) for e in model})
    assert stats['typed_hits'] and all(stats['exception_'+str(i)] for i in range(6))
    print(dict(stats))

