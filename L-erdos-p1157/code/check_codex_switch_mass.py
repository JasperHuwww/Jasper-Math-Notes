"""Finite audit of the marked path roles and sign estimates. No removal computation."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random
from fractions import Fraction as Q

stats=Counter()
rng=Random(592)

def audit(n,T,arm):
    X=range(n)
    pairs=list(product(X,X))
    inv={(x,s):y for (x,y),s in T.items()}
    co={(y,s):x for (x,y),s in T.items()}
    f={(a,x):arm.get((x,inv.get((x,a))),0) for a,x in pairs}
    g={(a,y):arm.get((co.get((y,a)),y),0) for a,y in pairs}
    u={(a,x):int((x,a) in inv and not f[a,x]) for a,x in pairs}
    v={(a,y):int((y,a) in co and not g[a,y]) for a,y in pairs}
    p=[sum(f[a,x]**2 for x in X) for a in X]
    t=[sum(u[a,x] for x in X) for a in X]
    s=[sum(f[a,x] for x in X) for a in X]
    s2=sum(i*i for i in s)
    assert all(sum(g[a,y] for y in X)==s[a] for a in X)
    F={(x,y):sum(f[a,x]*g[a,y] for a in X) for x,y in pairs}
    B={(x,y):sum(u[a,x]*v[a,y] for a in X) for x,y in pairs}
    C={(a,x,y):int(f[a,x]*g[a,y]==-1 or u[a,x]*v[a,y]) for a in X for x,y in pairs}
    D={(x,y):sum(C[a,x,y] for a in X) for x,y in pairs}
    assert all(2*D[i]<=n-F[i]+B[i] and abs(F[i])+B[i]<=n for i in pairs)
    H=sum(x*x for x in F.values())
    assert 2*H<=n*(n*sum(p)+s2)
    assert 9*H<=4*n**4+5*s2*n
    assert 5*H<=2*n**4+4*s2*n
    assert 2*sum(D.values())==sum(i*i for i in p)-s2+2*sum(i*i for i in t)
    assert sum(F.values())==s2
    bins=[[e for e in T if T[e]==b] for b in X]
    holes=[e for e in pairs if e not in T]
    rng.shuffle(holes)
    for L in bins:
        while len(L)<n:
            L.append(holes.pop())
    w={(a,b):sum(1+f[a,x]*g[a,y] for x,y in bins[b]) for a,b in pairs}
    d=[sum(w[a,b]-w[b,a] for a in range(n)) for b in range(n)]
    assert n*sum((w[a,b]-w[b,a])**2 for a,b in pairs)>=2*sum(i*i for i in d)
    for a,b in pairs:
        left=sum(f[a,x]*f[b,x] for x in X)
        right=sum(g[a,y]*g[b,y] for y in X)
        assert 4*left*right<=min(w[a,b]**2,w[b,a]**2)
        assert 4*left*right<=n*sum((f[a,x]+g[a,y])**2 for x,y in bins[b])
        if n<=4:
            holesx=[x for x in X if not f[a,x]]
            holesy=[y for y in X if not g[a,y]]
            cum=0
            for z in product((-1,1),repeat=len(holesx)+len(holesy)):
                fa={x:f[a,x] for x in X}
                ga={y:g[a,y] for y in X}
                fa.update(zip(holesx,z))
                ga.update(zip(holesy,z[len(holesx):]))
                r=sum(fa[x]*f[b,x] for x in X)
                l=sum(ga[y]*g[b,y] for y in X)
                assert r*l<=sum(fa[x]==ga[y] for x,y in bins[b])**2
                cum+=r*l
                stats['random extensions']+=1
            assert cum==left*right*(1<<(len(holesx)+len(holesy)))
    # Retain all permitted switches or any symmetric subfamily.
    adj=defaultdict(set)
    for (a,x,y),ok in C.items():
        if not ok:
            continue
        i,j=(x,y),(co[y,a],inv[x,a])
        assert (i!=j or u[a,x]*v[a,y]) and C[a,j[0],j[1]] and (co[j[1],a],inv[j[0],a])==i
        adj[i].add(j)
    assert all(len(adj[i])==D[i] for i in pairs)
    for step in (0,1):
        if step:
            for i in pairs:
                for j in list(adj[i]):
                    if i<j and rng.randrange(3)==0:
                        adj[i].remove(j)
                        adj[j].remove(i)
        overlap=0
        for i in pairs:
            count=Counter(k for j in adj[i] for k in adj[j])
            assert max(count.values(),default=0)<=len(adj[i])
            overlap+=sum(c*c for c in count.values())
        mixed=sum(len(adj[i])*len(adj[j]) for i in pairs for j in adj[i])
        assert overlap<=mixed<=sum(len(adj[i])**3 for i in pairs)
        stats['symmetric restrictions']+=1
    if max(t)*2<=n:
        G=[a for a in X if t[a]*6<=n]
        for b in set(X)-set(G):
            assert 8*sum(C[b,x,y] for x,y in pairs)<=3*n*n
        Y=sum(i*i for i in D.values())
        assert 32*Y<=13*n**4
        assert Q(sum(i**3 for i in D.values()),n**5)<=Q(3,8)+Q(250,14283)
        if 2*len(G)>=n:
            r=Q(len(G),n)
            cube=sum(sum(C[a,x,y] for a in G)**3 for x,y in pairs)
            assert Q(cube,n*n*len(G)**3)<=Q(25,128)+5/(32*r)+(Q(1,4)-5/(32*r))*Q(sum(t[a] for a in G),n*len(G))+(20/r-63)/128*Q(sum(s[a]**2 for a in G),n*n*len(G))
        if G:
            W=sum(sum(C[a,x,y] for a in G)**2 for x,y in pairs)
            assert 8*W<=2*n*n*len(G)**2+n**3*len(G)+8*len(G)*sum(t[i]**2 for i in G)-n*n*sum(t[i] for i in G)+(n-4*len(G))*sum(s[i]**2 for i in G)
        stats['splits']+=1
    if not sum(t):
        assert 200*sum(i**3 for i in D.values())<=61*n**5-27*s2*n*n
        assert 20*sum(i*i for i in D.values())<=7*n**4-6*s2*n
        assert 36*sum(i*i for i in D.values())<=13*(n**4-s2*n)
    stats['sign boards']+=1

def marked(n,T):
    # T(x,y)=z. Freeze r and choose the output maps by frequent values.
    inv={(x,z):y for (x,y),z in T.items()}
    co={(y,z):x for (x,y),z in T.items()}
    W=defaultdict(list)
    for (x,y),z in T.items():
        for b,t in product(range(n),repeat=2):
            d,r,s=T.get((b,y)),T.get((x,t)),T.get((b,t))
            if None in (d,r,s) or (x,d) not in inv:
                continue
            c=inv[x,d]
            W[r].append((s,b,x,c,y,d,z))
    for r,rows in W.items():
        count=Counter((s,c,y) for s,b,x,c,y,d,z in rows)
        cost=Counter((s,d,z) for s,b,x,c,y,d,z in rows)
        H={(s,c):max(range(n),key=lambda j:count[s,c,j]) for s,b,x,c,y,d,z in rows}
        J={(s,d):max(range(n),key=lambda j:cost[s,d,j]) for s,b,x,c,y,d,z in rows}
        valid=[q for q in rows if H[q[0],q[3]]==q[4] and J[q[0],q[5]]==q[6]]
        for k in range(1,7):
            assert max(Counter((q[0],q[k]) for q in valid).values(),default=0)<=n
        for a,b in ((3,4),(5,6)):
            assert max(Counter((q[a],q[b]) for q in valid).values(),default=0)<=n
        for s,b,x,c,y,d,z in valid:
            t=inv[b,s]
            assert x==co[t,r]
            assert d==T[b,y]==T[x,c] and z==T[x,y]
            assert T[b,H[s,c]]==d and J[s,d]==z
            stats["marked cores"]+=1

if __name__=="__main__":
    for n in range(1,13):
        for it in range(45):
            T={(x,y):(x+y)%n for x,y in product(range(n),repeat=2) if it%3 or rng.randrange(3)}
            arm={e:rng.choice((-1,1)) for e in T}
            if it%4:
                for a in range(n):
                    edges=[e for e in T if T[e]==a]
                    limit=len(edges) if it%4==1 else min(len(edges),n//2)
                    for e in rng.sample(edges,rng.randint(0,limit)):
                        arm[e]=0
            audit(n,T,arm)
            if it<6:
                marked(n,T)
    for j in range(1001):
        a=Q(j,1000)
        if a<Q(1,4):
            bound=Q(3,8)+a*a/8
        else:
            bound=Q(3,8)+a*(1-a)/8+a*max(0,a/6-Q(1,8))/6
        assert bound<=Q(13,32)
    assert Q(3,128)+Q(1,144)<Q(1,32)
    for a,b,c in [(20,23,128),(50,53,384)]:
        g=Q(2*a,3*b)
        assert (a*g*g-b*g**3)/c<=Q(250,14283)
    assert Q(25,64)<Q(3,8)+Q(250,14283)<Q(393,1000)
    print(dict(stats))
