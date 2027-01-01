"""Finite audit of the base walk and the physical crossing comparison."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random


def groups():
    for m in (1, 2, 3, 5):
        yield ("C%d" % m, [[(a+b)%m for b in range(m)] for a in range(m)])
    for d in (3, 4, 5):
        v=list(product(range(d), range(2)))
        yield ("D%d" % (2*d), [[v.index(((a+(-1)**b*c)%d,(b+e)%2))
                              for c,e in v] for a,b in v])
    for d in (3,4):
        v=list(permutations(range(d)))
        yield ("S%d" % d, [[v.index(tuple(a[x] for x in b)) for b in v] for a in v])


def base(G):
    m=len(G)
    H=range(m)
    k,r=divmod(sum(G[a][b]==G[b][a] for a,b in product(H,repeat=2)),m)
    assert r==0
    inv=[G[a].index(0) for a in H]
    paths=Counter((G[G[a][b]][c],G[G[c][b]][a]) for a,b,c in product(H,repeat=3))
    assert all(paths[a,a]==m*k for a in H)
    assert sum(paths[a,a] for a in H)*m**2==m**4*k
    compat=0
    for i,j,u,v in product(H,repeat=4):
        a,b,c,d=G[i][j],G[i][v],G[u][j],G[u][v]
        assert d==G[G[c][inv[a]]][b]
        x,y=G[inv[a]][b],G[inv[a]][c]
        assert (d==G[G[b][inv[a]]][c])==(G[x][y]==G[y][x])
        compat+=d==G[G[b][inv[a]]][c]
    assert compat==k*m**3
    return k,inv


def trace4(adj):
    paths=Counter((x,z) for x,t in adj.items() for y in t for z in adj[y])
    return sum(a*a for a in paths.values())


def verify(G,k,inv,h,prob,rng):
    m=len(G)
    n=m*h
    H=range(n)
    pairs=list(product(H,repeat=2))
    perm={(i,j):rng.sample(range(h),h) for i,j in product(range(m),repeat=2)}
    E={(x,y):h*G[x//h][y//h]+perm[x//h,y//h][(x+y)%h]
       for x,y in pairs if rng.random()<prob}
    N=Counter()
    for x,y in E:
        for u,v in E:
            if (x,v) in E and (u,y) in E:
                N[E[x,y],E[x,v],E[u,y],E[u,v]]+=1
    ordinary=sum(t*t for t in N.values())
    tr=sum(t*N[a,c,b,d] for (a,b,c,d),t in N.items())
    loss=0
    for w,t in N.items():
        a,b,c,d=(x//h for x in w)
        if G[G[b][inv[a]]][c]!=d:
            assert N[w[0],w[2],w[1],w[3]]==0
            loss+=t*t
    assert ordinary>=tr+loss
    B=m**3*h**4
    B0=k*m**2*h**4
    S=sum(N.values())
    for lam in (Q(S,B),Q(m,16),Q(m),Q(0)):
        surplus=ordinary-2*lam*S+lam**2*B
        assert surplus>=0
        # Exact comparison of the square roots in (8).
        if tr>lam*lam*B0:
            assert max(0,tr+lam*lam*B0-surplus)**2<=4*tr*lam*lam*B0
    adj={v:[] for v in pairs}
    for (x,y),z in E.items():
        for (u,v),w in E.items():
            if z==w:
                assert G[x//h][y//h]==G[u//h][v//h]
                adj[x,v].append((u,y))
    assert tr==trace4(adj)
    for signs in ({v:v in E for v in pairs}, {v:rng.randrange(2) for v in pairs}):
        keep={v for v in pairs if rng.random()<.93}
        A={x:[y for y in adj[x] if y in keep and signs[x]!=signs[y]] for x in keep}
        M=max(Counter((x//h,y//h,signs[x,y]) for x,y in keep).values(),default=1)
        L=sum(map(len,A.values()))
        R=2*m**4*k
        T=Q(m*k*L,M)
        main=Q(L**2,2*m*m*M)
        off=max(0,T*T/R-Q(m*L,M))
        assert tr>=trace4(A)>=main+Q(off**2,R)
        if L:
            assert Q(m*L,M)*R/T**2==Q(2*m**3*M,k*L)
    return int(loss>0)


if __name__=="__main__":
    rng=Random(11571312)
    total=noncomm=0
    for name,G in groups():
        k,inv=base(G)
        for h in (1,2,3):
            if len(G)*h>24: continue
            for prob in (.4,.6,.85,1):
                noncomm+=verify(G,k,inv,h,prob,rng)
                total+=1
        print(name,len(G),k)
    assert noncomm>0
    print("physical",total,"signed checks",2*total,"positive incompatible",noncomm)
