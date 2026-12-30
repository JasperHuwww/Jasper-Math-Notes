"""Integer checks for two-end-overlap.md and compact-helpers.md."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random
from check_codex_five_swaps import Table
from check_codex_signed_lists import binary_sign, boards

stats = Counter()

def test(T):
    n=T.m
    X=range(n)
    Y=range(n,2*n)
    I=list(product(X,X))
    # Direct common-tip histogram from the middle cell of each triangle.
    tip=Counter()
    for (r,t),b in T.t.items():
        for a in X:
            x,y=T.d.get((t,a)),T.d.get((r,a))
            if x is not None and y is not None:
                tip[x,y,b]+=1
    P=sum(v*v for v in tip.values())
    # The unnormalized switch on all positions, even holes.
    switch={e: {(T.d[y,a],T.d[x,a]) for a in X
                    if (y,a) in T.d and (x,a) in T.d}
                for e in product(X,Y) for x,y in [e]}
    joint=weighted=0
    for e,near in switch.items():
        assert all(e in switch[z] for z in near)
        counts=Counter(p for z in near for p in switch[z])
        joint+=sum(v*v for v in counts.values())
        if e in T.t:
            weighted+=sum(v for p,v in counts.items() if T.t.get(p)==T.t[e])
    assert P==weighted and P**2 <= sum(v*v for v in Counter(T.t.values()).values())*joint
    grids=Counter()
    Q={i:{x:T.trace(x,i) for x in range(2*n)} for i in I}
    cc=0
    successes=0
    for i in I:
        a,h=i
        for j in I:
            s,k=j
            R={x for x in X if Q[i][x] is not None and Q[i][x]==Q[j][x]}
            C={y for y in Y if Q[i][y] is not None and Q[i][y]==Q[j][y]}
            cc+=len(R)*len(C)
            hit={x for x in R if T.d[x,s] in C}
            assert len(hit)>=len(R)+len(C)-n
            for x in hit:
                y=T.d[x,s]
                assert y==T.trace(x,(a,h,k))==T.trace(x,(k,h,a))
                p,d=Q[i][x],Q[k,h][x]
                assert x==T.trace(p,(h,a))==T.trace(d,(h,k))
                assert y==T.d[p,k]==T.d[d,a]
                successes+=1
                if len({a,h,k})<3:
                    continue
                edges=frozenset([(x,T.d[x,a]),(p,T.d[x,a]),(p,y),
                                 (x,T.d[x,k]),(d,T.d[x,k]),(d,y)])
                assert len(edges)==6
                grids[edges]+=1
    assert cc==joint
    # Independently walk the XY six-cycles, and test the opposite labels.
    raw=Counter()
    ext=Counter()
    for x,a,h,k in product(X,repeat=4):
        if len({a,h,k})<3:
            continue
        r=x
        path=[]
        for l in (a,h,k,a,h,k):
            u=T.d.get((r,l))
            if u is None:
                break
            path.append((min(r,u),max(r,u)))
            r=u
        if len(path)==6 and r==x:
            E=frozenset(path)
            raw[E]+=1
            if (x,path[2][1]) in T.t:
                ext[E]+=1
    assert raw and set(raw.values())=={6} or not raw
    assert ext==grids
    stats["boards"]+=1
    stats["grids"]+=len(raw)
    stats["missing closing cells"]+=sum(raw.values())-sum(ext.values())
    stats["root tests"]+=successes
    stats["Gram entries"]+=n**4

def helpers(T,F):
    X=range(T.m)
    Y=range(T.m,2*T.m)
    G=[{b for b in X if all(T.swap(t,a,b) for t in X)} for a in X]
    def path(t,w):
        f=1
        for a in w:
            u=T.d[t,a]
            f*=F[min(u,t),max(u,t)]
            t=u
        return t,f
    M={e for e in T.t if sum(e)%3}
    seen=set()
    for x,a,h,c in product(X,repeat=4):
        y=T.trace(x,(a,h,c))
        s=T.t[x,y]
        W=(a,h,c,s)
        D=set.intersection(*(G[i] for i in W))
        if not D:
            continue
        alpha=path(x,W)[1]
        if (W,alpha) in seen:
            continue
        seen.add((W,alpha))
        S={r for r in X if path(r,W)==(r,alpha)}
        C={l for l in Y if path(l,W)==(l,alpha)}
        for b in D:
            assert {T.d[r,b] for r in S}==C
        for r in X:
            v=sum((r,l) in M and T.t[r,l] in D for l in C)
            assert not v or r in S
            stats["positive weights"]+=int(v>0)
        for t in S:
            l=T.d[t,s]
            lp,mult=path(l,W[::-1])
            assert lp==T.trace(t,(c,h,a))
            for r in S:
                z,u=r,l
                for i in W[::-1]:
                    if T.d[z,i]==u:
                        break
                    z,u=T.d[z,i],T.d[u,i]
                else:
                    assert F[r,l]*F[r,lp]==alpha*mult
                    stats["sign comparisons"]+=1
    stats["signed boards"]+=1
    stats["helper keys"]+=len(seen)

def local():
    for A,B in product(combinations(range(4),2),repeat=2):
        for i,j in product(range(2),repeat=2):
            u,v=A[i]==B[j],A[1-i]==B[1-j]
            d=len(set(A)&set(B))
            assert (d==2 and u==v) or (d<=1 and not (u and v))
            if d==0:
                assert not (u or v)
            stats["choice pairs"]+=1
    X=range(6)
    for A,B in product(combinations(X,3),repeat=2):
        for p in permutations(X):
            # One distinguished matching carries both tests to their negatives.
            U={p[i] for i in X if i not in A}
            V={p[i] for i in X if i not in B}
            both=sum(((i in A)!=(j in U)) and ((i in B)!=(j in V)) for i,j in product(X,X))
            assert 4*both==36+(6-2*len(set(A)^set(B)))**2
            stats["simultaneous tests"]+=1

if __name__=="__main__":
    rng=Random(582)
    for n in range(1,10):
        for it in range(12):
            T=Table(n,{(x,n+y):(x+y)%n for x,y in product(range(n),repeat=2)
                       if not it or rng.randrange(6)>it%4})
            test(T)
    for n in (4,8):
        F=binary_sign(n)
        for T in boards(n,F):
            helpers(T,F)
            test(T)
    assert min(stats.values()) and stats["missing closing cells"]>0
    local()
    print(dict(stats))
