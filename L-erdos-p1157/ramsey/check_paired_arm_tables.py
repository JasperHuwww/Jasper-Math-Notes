"""Small independent checks on the two-table arguments. Standard library only."""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random

from check_sublist_centres import split


def mean_product(cols):
    return sum(a*b*c*d for a,b,c,d in zip(*cols))/len(cols[0])


def chars(n):
    return [[1-2*(bin(a&p).count("1")%2) for p in range(n)] for a in range(n)]


def linear(t):
    z=0
    bit=1
    while t:
        x=t&1
        y=(t>>1)&1
        z+=bit*(y+2*(x^y))
        t>>=2
        bit*=4
    return z


def pairs(n,D,P,Q,U,V,stats,full=False):
    N=range(n)
    rows=[[set() for _ in N] for _ in range(2)]
    cols=[[set() for _ in N] for _ in range(2)]
    for (s,t),x in D.items():
        for j,e in enumerate(x):
            assert e not in rows[j][s] and e not in cols[j][t]
            rows[j][s].add(e)
            cols[j][t].add(e)
    pair_degree=Counter(D.values())
    def score(B,j,s,t):
        return sum(a*b*c for a,b,c in zip(P[s],Q[t],B[D[s,t][j]]))/n
    values=[(score(U,0,s,t),score(V,1,s,t)) for s,t in D]
    joint=sum(u*v for u,v in values)/n**2
    if full:
        assert all(min(u,v)>=.5 for u,v in values)
        assert max(pair_degree.values())==1
    all_pairs=Counter()
    for s,t in D:
        all_pairs[s,t]=sum(P[s][p]*P[s][q]*Q[t][p]*Q[t][q]*
                           U[D[s,t][0]][p]*V[D[s,t][1]][q]
                           for p,q in product(N,repeat=2))
    assert abs(sum(all_pairs.values())/n**4-joint)<1e-10
    signed=0
    mass=0
    mult=Counter()
    data=[]
    for s,t in D:
        for i,j in product(N,repeat=2):
            pos=((s,t),(s,j),(i,t),(i,j))
            if not all(x in D for x in pos):
                continue
            a,c=zip(*(D[x] for x in pos))
            q=mean_product([U[x] for x in a])*mean_product([V[x] for x in c])
            signed+=q
            mass+=1
            if len(data)<3:
                prod=sum(U[a[0]][p]*U[a[1]][p]*U[a[2]][p]*U[a[3]][p]*
                         V[c[0]][r]*V[c[1]][r]*V[c[2]][r]*V[c[3]][r]
                         for p,r in product(N,repeat=2))
                assert abs(prod/n**2-q)<1e-10
            mult[a,c]+=1
            data.append((s,t,i,j,a,c,q))
    assert signed/n**4+1e-10>=joint**4
    for (a,c),num in mult.items():
        assert num<=min(pair_degree[x] for x in zip(a,c))
    if full:
        assert signed==n**4 and len(mult)==n**4
    for l,r in product((0,1),repeat=2):
        def allowed(s,t,i,j):
            return D[s,t][l] in cols[l][j] and D[s,t][r] in rows[r][i]
        kept=[(a,c,q) for s,t,i,j,a,c,q in data if allowed(s,t,i,j)]
        ma,mc=Counter(a for a,c,q in kept),Counter(c for a,c,q in kept)
        if full:
            assert len(kept)==n**4 and all(v==n for v in list(ma.values())+list(mc.values()))
        proper=[(a,c) for a,c,q in kept if len(set(a))==len(set(c))==4]
        fa,fc=Counter(a for a,c in proper),Counter(c for a,c in proper)
        if full:
            assert proper and all(v==n for v in list(fa.values())+list(fc.values()))
        for M,F in ((ma,fa),(mc,fc)):
            assert sum(v for u,v in F.items() if 2*v<M[u])<=len(kept)-len(proper)
        for threshold in (1,2,4,n):
            HA={a for a,v in ma.items() if v>=threshold}
            HC={c for c,v in mc.items() if v>=threshold}
            both=[(a,c) for a,c,q in kept if a in HA and c in HC]
            stats['thresholds']+=1
            stats['both heavy']+=len(both)>0
            stats['different partners']+=sum(1 for a,c in both if mult[a,c]==1 and threshold>1)
        stats['proper internal']+=len(proper)
    stats['rectangles']+=mass
    stats['grids']+=1


def clips(rng,n,stats,fixture=False):
    M=1
    zeta=.015
    N=range(n)
    if fixture:
        # A clipped residual can need a second projection.
        tau=.5
        B=[[1 if c=="+" else -1 for c in row] for row in
           ("+-+-++++","+-+--+-+","--+-+++-","-++-----",
            "+--+++-+","-----++-","---+-+--","++--+-++")]
    else:
        tau=rng.choice([.28,.35,.425])
        B=[[rng.choice([-1,1]) for _ in N] for _ in N]
    original=[row[:] for row in B]
    cost=0
    loss=0
    def energy(A):
        return sum(x*x for row in A for x in row)/n**2
    for iteration in range(1+int(1/zeta**2)):
        hi,columns=split(B,tau)
        delta=sum(x*x for x in hi)/n
        L=list(map(list,zip(*columns)))
        assert abs(energy(B)-energy(L)-delta)<1e-9
        if delta<=zeta**2:
            break
        C=[[max(-M,min(M,x)) for x in row] for row in L]
        charge=sum(abs(x-y) for v,w in zip(C,L) for x,y in zip(v,w))/n**2
        clip=energy(L)-energy(C)
        assert 2*M*charge<=clip+1e-9
        cost+=charge
        loss+=clip
        B=C
        stats['removals']+=1
        stats['actual clips']+=charge>1e-9
    else:
        raise AssertionError("energy not decreasing")
    if fixture:
        assert iteration>=2
        stats['fixture steps']=iteration
    assert 2*M*cost<=loss+1e-8 and loss<=energy(original)-energy(B)+1e-8
    # Compare one fourth moment factor with the residual on actual arrays.
    q=0
    for y,z,w in product(N,repeat=3):
        q=max(q,sum(mean_product([L[x],B[y],B[z],B[w]])**2 for x in N)/n)
    assert q<=M**6*tau**2+1e-8
    stats['spectral tests']+=n**3


def latin_grids(rng,n,stats):
    E={(x,j,(x+j)%n) for x,j in product(range(n),repeat=2) if rng.random()<.54}
    T={(j,z):x for x,j,z in E}
    F={(x,j):z for x,j,z in E}
    G={(x,z) for x,j,z in E}
    for b in range(n):
        D={}
        for a,s,t in E:
            if (b,t) not in T or (a,b) in F:
                continue
            r=T[b,t]
            if (r,s) not in F:
                continue
            c=F[r,s]
            if (a,c) in G or (b,c) in T:
                continue
            D[s,t]=a,c
        if not D:
            continue
        def rand():
            return [[rng.choice([-1,1]) for j in range(n)] for i in range(n)]
        P=[[int((p,s) in F)-int((s,F[p,b]) in T) if (p,b) in F else 0
            for p in range(n)] for s in range(n)]
        Q=[[2*int((p,t) in G)-1 for p in range(n)] for t in range(n)]
        pairs(n,D,P,Q,rand(),rand(),stats)
        for (s,t),(a,c) in D.items():
            for (s1,t1),(a1,c1) in D.items():
                if s!=s1 or t==t1:
                    continue
                r,r1=T[b,t],T[b,t1]
                diamond=((a,t1) in G)!=((r,c1) in G)
                skew=((r,c1) in G)!=((r1,c) in G)
                assert not (diamond and skew) or (((a,t1) in G)==((r1,c) in G))
                stats['same-colour pairs']+=1
                stats['diamond and skew']+=diamond and skew


if __name__=="__main__":
    rng=Random(1157414)
    stats=Counter()
    for n in (4,16):
        N=range(n)
        assert len({linear(t) for t in N})==len({linear(t)^t for t in N})==n
        D={(s,t):(s^t,s^linear(t)) for s,t in product(N,repeat=2)}
        P=chars(n)
        Q=[[(P[t][p]+P[linear(t)][p])/2 for p in N] for t in N]
        pairs(n,D,P,Q,P,P,stats,True)
        for rep in range(4):
            part={x:v for x,v in D.items() if rng.random()<(.4+.11*rep)}
            pairs(n,part,P,Q,P,P,stats)
    for n in range(4,10):
        for rep in range(6):
            clips(rng,n,stats)
    for n in range(6,16):
        for rep in range(5):
            latin_grids(rng,n,stats)
    clips(rng,8,stats,True)
    print(stats)

