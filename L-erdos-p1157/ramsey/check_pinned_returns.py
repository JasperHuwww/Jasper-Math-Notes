"""Exact pinned fourth traces with arbitrary signed base weights."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from fractions import Fraction as Q
from check_crossed_name_trace import groups


def trial(G,h,rng,trials):
    m=len(G)
    n=m*h
    H=range(h)
    I=range(n)
    M=range(m)
    psi=[[[rng.choice((-1,1)) for j in M] for i in M] for _ in range(trials)]
    perms={(i,j):[rng.sample(H,h) for _ in range(3)] for i,j in product(M,repeat=2)}
    T=[]
    for x in I:
        row=[]
        for y in I:
            a,b,c=perms[x//h,y//h]
            row.append(G[x//h][y//h]*h+c[(a[x%h]+b[y%h])%h])
        T.append(row)
    data=defaultdict(Counter)
    weights={}
    for x,y,u,v in product(I,repeat=4):
        w=T[x][y],T[u][y],T[u][v],T[x][v]
        data[tuple(z//h for z in w),x//h][w]+=1
    assert len(data)==m**4
    scores=Counter()
    abs_err=negative=good=0
    for a,b,c in product(M,repeat=3):
        F=[]
        for i in M:
            j=G[i].index(a)
            u=next(r for r in M if G[r][j]==b)
            v=G[u].index(c)
            d=G[i][v]
            key=(a,b,c,d)
            if i:
                assert key==last
            last=key
            F.append(data[key,i])
            assert sum(F[-1].values())==h**4
            weights[i]=[p[i][j]*p[u][j]*p[u][v]*p[i][v] for p in psi]
        covariance=0
        for i,j in product(M,repeat=2):
            diff=sum(cnt*F[j][w] for w,cnt in F[i].items())-h**4
            good+=int(i!=j and len(set(key))==4)
            negative+=int(diff<0)
            abs_err+=abs(diff)
            covariance+=diff
            for t in range(trials):
                scores[t]+=weights[i][t]*weights[j][t]*diff
        assert covariance>=0
    # n*h^2 times the two-coordinate centred matrix, each entry found
    # by direct summation over the one shared physical label.
    for t,p in enumerate(psi):
        B=defaultdict(Counter)
        cols=defaultdict(Counter)
        for x,u in product(I,repeat=2):
            for y,v in product(I,repeat=2):
                z,z1=T[x][y],T[u][v]
                if z//h!=z1//h:
                    continue
                d=sum((h*(z==q)-1)*(h*(z1==q)-1) for q in range(z//h*h,z//h*h+h))
                d*=p[x//h][y//h]*p[u//h][v//h]
                B[x,u][y,v]=d
                cols[y,v][x,u]=d
        s=0
        for r in B.values():
            paths=Counter()
            for col,w in r.items():
                for j,v in cols[col].items():
                    paths[j]+=v*w
            s+=sum(v*v for v in paths.values())
        assert s==h**8*scores[t] and 0<=scores[t]<=abs_err
        U,V,J=([rng.choice((-1,1)) for _ in I] for _ in range(3))
        disc=Q(sum(U[x]*V[y]*p[x//h][y//h]*(h*J[T[x][y]]-
               sum(J[a] for a in range(T[x][y]//h*h,T[x][y]//h*h+h)))
               for x,y in product(I,repeat=2)),h*n*n)
        assert disc**8<=Q(scores[t],m**5*h**4)
    return m**5,good,negative,trials


if __name__=="__main__":
    rng=Random(11571338)
    gs=dict(groups())
    names=[("C2",2),("C2",3),("C3",3),("C3",4),("S3",2),("S3",3),("D8",2)]
    out=[trial(gs[k],h,rng,4) for k,h in names]
    print("lifts",len(names),"pinned pairs, good, negative covariances, signed traces",
          tuple(map(sum,zip(*out))))
