"""Finite exact checks for odd-spectrum.md."""
from fractions import Fraction as Q
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random


def run(tab,n,rng,stats):
    ids=range(n)
    pairs=list(product(ids,repeat=2))
    P={(b,x):z for x,b,z in tab}
    T={(b,z):x for x,b,z in tab}
    M={(x,z):b for x,b,z in tab}
    F=set(P)
    edges={v:[(r,M[a,P[b,r]]) for r in ids if (b,r) in F and (a,P[b,r]) in M]
           for v in pairs for a,b in [v]}
    def move(f,domain):
        return {v:sum(f[w] for w in edges[v] if w in domain) if v in domain else 0
                for v in pairs}
    blocks={x:rng.randrange(1+n//2) for x in ids}
    C={x:[u for u in ids if blocks[x]==blocks[u]] for x in ids}
    W={(x,z):Q(sum((y,z) in M for y in C[x]),len(C[x])) for x,z in pairs}
    D={(a,b):sum(W[a,z] for z in ids if (b,z) in T)/n for a,b in pairs}
    alpha=Q(1,3)
    marginal=Counter()
    expenses=Counter()
    endpoint=Counter()
    for p,t in pairs:
        groups=defaultdict(list)
        for b in ids:
            if (b,p) in P and (b,t) in T:
                groups[blocks[T[b,t]]].append(b)
        for li in groups.values():
            if len(li)<alpha*len(C[T[li[0],t]]):
                continue
            for b,s in product(li,repeat=2):
                r,a,z,w=T[b,t],T[s,t],P[b,p],P[s,p]
                val=Q(1,n**3*len(li))
                assert D[a,b]==D[r,b] and W[a,z]*W[r,w]==W[r,z]*W[a,w]
                marginal[a,b]+=val
                endpoint[a,b]+=val*W[a,z]*W[r,w]
                expenses[r,b]+=val*W[a,z]*W[r,w]
                stats['weighted edges']+=1
    for v in pairs:
        assert marginal[v]*n*n*alpha<=1 and expenses[v]*n*n<=D[v]
        assert endpoint[v]*n*n*alpha<=D[v]
        stats['degree caps']+=1
    full=set(pairs)
    # Exact unnormalized path sums for every initial row.
    def word(tup,p):
        u=p
        for i,t in enumerate(tup):
            u=T.get((u,t)) if i%2 else M.get((u,t))
            if u is None:
                break
        return u
    families=[{(a,b):int((b,p) in P and (a,P[b,p]) in M) for a,b in pairs}
              for p in ids]
    counts={}
    for p,f in enumerate(families):
        init={v:int(v[0]==p) for v in pairs}
        assert move(init,full)==f
    layer=families
    for j in range(3,10):
        layer=[move(f,full) for f in layer]
        if not j%2:
            continue
        hits=sum(sum(f[v]*g[v] for v in pairs) for f,g in zip(families,layer))
        counts[j]=Q(hits,n**(j+1))
        if n**(j+1)>100000:
            continue
        ok=0
        for tup in product(ids,repeat=j):
            for p in ids:
                ok+=(word(tup,p) is not None and word(tup[::-1],p) is not None)
        assert hits==ok
        stats['word starts']+=n**(j+1)
    for k in range(1,n+1):
        core=set(pairs)
        while True:
            new={v for v in core if len(core.intersection(edges[v]))>=k}
            if new==core:
                break
            core=new
        stats['proper nonempty cores']+=bool(core and core!=full)
        b=Q(k,n)
        assert sum(len(edges[v]) for v in full-core)<=2*k*n*n
        for i,j in product(counts,repeat=2):
            if j<i:
                continue
            assert counts[j]>=b**(j-i)*max(0,counts[i]-2*b)**2
            stats['extensions']+=1
        f={v:Q(rng.randrange(11),10) for v in pairs}
        g=move(f,full)
        u={v:f[v]*g[v] if v in core else Q(0) for v in pairs}
        ori=f
        for ell in range(4):
            lhs=sum(g[v]*ori[v] for v in pairs)*n**3
            rhs=sum(u.values())**2
            assert lhs>=rhs
            if ell==0:
                mass=sum(u.values())
            assert sum(u.values())>=k**ell*mass
            ori=move(move(ori,full),full)
            u=move(u,core)
            stats['even extensions']+=1
    stats['tables']+=1


def main():
    stats=Counter()
    assert Q(97,150)**2 - Q(3,8) > Q(1,32)
    rng=Random(386)
    for n in range(2,7):
        cyclic=[(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)]
        base=[cyclic]
        if n==6:
            perms=list(permutations(range(3)))
            base.append([(i,j,perms.index(tuple(p[t] for t in q))) for i,p in enumerate(perms)
                         for j,q in enumerate(perms)])
        for cells in base:
            for i in range(9):
                run([e for e in cells if rng.randrange(10)>=i],n,rng,stats)
    print(dict(stats))


if __name__=="__main__":
    main()
