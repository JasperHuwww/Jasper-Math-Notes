"""Integer comparison of side-truncated Gram sums with the two masked words."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random
from math import factorial
from check_crossed_name_trace import groups


def transpose(A):
    B=defaultdict(Counter)
    for i,r in A.items():
        for j,t in r.items():
            B[j][i]=t
    return B


def truncated(A,h,m):
    B=transpose(A)
    out=0
    mass=0
    for p,r in A.items():
        paths=Counter()
        for d,w in r.items():
            for a,v in B[d].items():
                paths[a]+=w*v
        s=tuple(x//h for x in p)
        for q,z in paths.items():
            if s!=tuple(x//h for x in q):
                out+=z*z
            else:
                mass+=abs(z)
    # A has been multiplied by n*h.
    assert mass<=4*m*m*h**3*(m*h*h)**2
    return out


def trial(G,h,rng):
    inv=[b.index(0) for b in G]
    m=len(G)
    n=m*h
    H=range(h)
    I=range(n)
    M=range(m)
    k=sum(G[a][b]==G[b][a] for a,b in product(M,repeat=2))//m
    mask={(a,b):rng.choice((1,1,1,0)) for a,b in product(M,repeat=2)}
    perm={(a,b):[rng.sample(H,h) for _ in range(3)] for a,b in product(M,repeat=2)}
    T=[]
    for x in I:
        r=[]
        for y in I:
            a,b,c=perm[x//h,y//h]
            r.append(G[x//h][y//h]*h+c[(a[x%h]+b[y%h])%h])
        T.append(r)
    W=[[mask[x//h,y//h]*rng.choice((-1,1)) for y in I] for x in I]
    mp=[[r.index(z) for r in T] for z in I]
    ip=[[r.index(y) for y in I] for r in mp]
    root=Counter()
    aux=Counter()
    for x,y,u,v in product(I,repeat=4):
        root[T[x][y],T[u][y],T[u][v],T[x][v]]+=1
        aux[T[x][y],T[x][v],T[u][v],T[u][y]]+=W[x][y]*W[x][v]*W[u][v]*W[u][y]
    expect=[0,0]
    for w,cnt in aux.items():
        a,b,c,d=[z//h for z in w]
        if G[G[b][inv[a]]][d]!=c:
            continue
        v=(root[w]-m)*cnt**2
        if a!=b: expect[0]+=v
        if a!=d: expect[1]+=v
    A={}
    u={p:rng.choice((-1,1)) for p in product(I,repeat=3)}
    v={p:rng.choice((-1,1)) for p in product(I,repeat=3)}
    score=0
    for p in product(I,repeat=3):
        x,l,r=p
        row=Counter()
        for z in I:
            a,b,y=ip[z][l],ip[z][r],mp[z][x]
            t=W[a][l]*W[b][r]
            if not t:
                continue
            for j in H:
                c=y//h*h+j
                row[c,a,b]+=t*(h*(c==y)-1)
        A[p]=row
        score+=sum(u[p]*w*v[d] for d,w in row.items())
    T0=truncated(A,h,m)
    T1=truncated(transpose(A),h,m)
    assert [T0,T1]==[t*h**4 for t in expect]
    # Compare (score/(n^4 h))^2 <= 4/k + sqrt(min(T0,T1)/((n h)^4 m k)).
    den=(n**4*h)**2
    diff=max(0,score**2*k-4*den)
    assert diff**2*m*k*(n*h)**4<=min(T0,T1)*(den*k)**2
    return T0!=T1


def derangements(h,rng):
    H=range(h)
    a,b,c=(rng.sample(H,h) for _ in range(3))
    T=[[c[(a[x]+b[y])%h] for y in H] for x in H]
    R=[[t.index(z) for t in T] for z in H]
    L=[[t.index(y) for y in H] for t in R]
    for axis in (0,2):
        tab=Counter()
        for p in permutations(H):
            inv=[p.index(x) for x in H]
            for x,i,j in product(H,repeat=3):
                if i==j:continue
                if axis==0:
                    y=inv[L[j][R[i][p[x]]]]
                else:
                    y=L[p[j]][R[p[i]][x]]
                assert y!=x
                tab[x,i,j,y]+=1
        assert len(tab)==h*h*(h-1)**2
        assert set(tab.values())=={factorial(h)//(h-1)}
    return 2*h*h*(h-1)**2


if __name__=="__main__":
    rng=Random(11571345)
    gs=dict(groups())
    names=[("C2",2),("C3",2),("C2",3),("C3",3),("C5",2),("S3",2),("D8",2)]
    out=[trial(gs[k],h,rng) for k,h in names]
    print("traces",2*len(out),"unequal sides",sum(out),
          "uniform derangement atoms",sum(derangements(h,rng) for h in range(2,7)))
