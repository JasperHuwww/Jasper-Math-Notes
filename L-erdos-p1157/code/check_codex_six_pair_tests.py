"""Finite accounting for intersections of triple partitions and repeated arrays."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng=Random(1157305)
stats=Counter()


def test(n,it):
    S=range(n)
    pairs=list(product(S,repeat=2))
    E={e:sum(e)%n for e in pairs if it==0 or rng.random()<.86}
    edges=list(E)
    D={p:int(it==0 or rng.random()<.84) for p in pairs}
    R={(s,e):int(it==0 or rng.random()<.9) for e in E for s in S}
    L={(s,e):int(it==0 or rng.random()<.9) for e in E for s in S}
    G={e:set(f for f in E if D[E[e],E[f]]*R[E[e],f]*L[E[f],e]) for e in E}
    assert sum(map(len,G.values()))==sum(D[s,k]*sum(E[f]==k and R[s,f] for f in E)*
                  sum(E[e]==s and L[k,e] for e in E) for s,k in pairs)
    rects=defaultdict(list)
    for a,t,y,z in product(S,repeat=4):
        cells={(a,t),(a,z),(y,t),(y,z)}
        if cells<=E.keys():
            w=(E[a,t],E[a,z],E[y,t],E[y,z])
            rects[w].append(cells)
    allrect=[r for rs in rects.values() for r in rs]
    for m in (1,2):
        incidents=Counter()
        common=Counter()
        for rs in rects.values():
            for copies in product(rs,repeat=m):
                first=set.union(*copies)
                second=set.intersection(*(G[e] for e in first))
                incidents.update(second)
                common[frozenset(second)]+=1
        assert sum(common.values())<=n**(m+3)
        for f in edges:
            counts=[sum(all(f in G[e] for e in r) for r in rs) for rs in rects.values()]
            assert incidents[f]==sum(v**m for v in counts)
            stats['neighbourhoods']+=1
        assert sum(incidents.values())==sum(len(k)*j for k,j in common.items())
        for l in (1,2):
            out=sum(j*sum(sum(r<=k for r in rs)**l for rs in rects.values())
                    for k,j in common.items())
            assert out<=n**(6+m+l)
            if it==0:
                assert out==n**(6+m+l)
            stats['paired counts']+=1
    # The maximum product sign test after omitting one mixed pair.
    q={(s,k):2*x-1 for (s,k),x in D.items()}
    norm=max(sum(abs(sum(r[s]*q[s,k] for s in S)) for k in S)
             for r in product((-1,1),repeat=n))
    for j in (0,1):
        for l in (0,1):
            alpha={k:rng.choice([-1,1]) for k in product(S,repeat=3)}
            beta={k:rng.choice([-1,1]) for k in product(S,repeat=3)}
            sums=Counter()
            for e in E:
                for f in E:
                    fixed=e[j],f[l]
                    sums[fixed]+=q[E[e],E[f]]*alpha[fixed+(e[1-j],)]*beta[fixed+(f[1-l],)]
            assert max(map(abs,sums.values()),default=0)<=norm
            stats['omissions']+=1
    stats['boards']+=1


def average(n):
    S=range(n)
    triple=list(product(S,repeat=3))
    colors={e:rng.randrange(2) for e in product(S,repeat=2)}
    C={a:rng.randrange(3) for a in triple}
    def atom(x,y,z):
        return colors[x,y],colors[x,z],colors[y,z]
    sums=defaultdict(Counter)
    for p in C:
        sums[atom(*p)][C[p]]+=1
    f={(x,y):rng.choice([-1,1]) for x,y in product(range(3),repeat=2)}
    for a,t,y,z in product(S,repeat=4):
        u=sums[atom(a,t,y)]
        v=sums[atom(a,t,z)]
        d=sum(u.values())*sum(v.values())
        s0=f[C[a,t,y],C[a,t,z]]*d
        s1=sum(u[i]*f[i,C[a,t,z]] for i in u)*sum(v.values())
        s2=sum(u[i]*v[j]*f[i,j] for i in u for j in v)
        assert abs(s2)<=d and s0-s2==(s0-s1)+(s1-s2)
        stats['probability tables']+=1
        stats['changed entries']+=int(s0!=s2)


for n in (2,3,4,5):
    for j in range(10):
        test(n,j)
        average(n)
print(dict(stats))
