"""Finite accounting checks for opposite-cuts.md and incident-signs.md."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def local(stats):
    for bits in product(range(2),repeat=3):
        cut=[bits[i]*(1-bits[(i+1)%3]) for i in range(3)]
        rev=[bits[(i+1)%3]*(1-bits[i]) for i in range(3)]
        for s in product((-1,1),repeat=3):
            h=[int(s[i]==s[i-1]) for i in range(3)]
            mono=int(len(set(s))==1)
            assert sum(h)==1+2*mono
            assert sum(a*b for a,b in zip(rev,h))<=mono+sum(a*(1-b) for a,b in zip(cut,h))
            for x,y in product(range(5),repeat=2):
                assert x*y<=4*x*(1-h[0])+4*y*(1-h[1])+16*mono
                stats["cycle cases"]+=1


def board(n,P,rng,stats):
    stats["boards"]+=1
    H={(b,t):r for (r,b),t in P.items()}
    G={(r,t):b for (r,b),t in P.items()}
    assert len(P)==len(G)==len(H)
    g=lambda i,z:2*int((i,z) in G)-1
    pairs=defaultdict(list)
    arcs={}
    sym_arcs={}
    for (r,b),t in P.items():
        for s in range(n):
            if (r,s) not in P or (s,t) not in H:
                continue
            c=P[r,s]
            a=H[s,t]
            if (a,b) in P or (a,c) in G or (b,c) in H:
                continue
            assert (r,t,c) not in arcs
            tau=(a,s,t,r,b,c)
            pairs[b,s].append(tau)
            arcs[r,t,c]=tau
            sym_arcs[t,r,a]=tau
    stats["arcs"]+=len(arcs)
    used1=set()
    used2=set()
    cycles=set()
    for (b,s),F in pairs.items():
        R=pairs.get((s,b),[])
        assert len({tau[3] for tau in F})==len(F)
        assert len({rho[2] for rho in R})==len(R)
        for tau,rho in product(F,R):
            a,_,t,r,_,c=tau
            k,_,u,i,_,w=rho
            stats["pairs"]+=1
            assert (tau,k) not in used1 and (rho,r) not in used2
            used1.add((tau,k))
            used2.add((rho,r))
            if g(r,u)==1:
                continue
            stats["negative bit"]+=1
            if g(a,u)!=-g(i,t) or g(r,w)!=-g(i,t) or g(i,c)!=1:
                stats["flip loss"]+=1
                continue
            if (i,w,c) not in arcs or (i,c,u) not in arcs:
                stats["closer loss"]+=1
                continue
            assert (i,u,w,c) not in cycles
            cycles.add((i,u,w,c))
            assert arcs[i,u,w]==rho
            assert H[G[i,w],u]==k and H[G[i,u],c]==r
            assert (G[i,w],c) not in H and (G[i,c],w) in H
            success=(g(k,c)==g(r,w))
            assert success==(g(k,c)==g(a,u))
            stats["reverse agreement" if success else "forward loss"]+=1
            if g(k,t)==1 and (t,k,r) in sym_arcs and (t,a,k) in sym_arcs:
                assert sym_arcs[t,r,a]==tau
                assert P[r,G[a,t]]==c and P[k,G[r,t]]==u
                stats["joint agreement" if success else "joint failure"]+=1
    for _ in range(5):
        S={x for x in P if rng.getrandbits(1)}
        forward=Counter()
        reverse=Counter()
        for a,s,t,r,b,c in arcs.values():
            if (r,b) in S and (r,s) not in S:
                forward[b,s]+=1
            if (r,b) not in S and (r,s) in S:
                reverse[s,b]+=1
        for b,s in set(forward)|set(reverse):
            plus=minus=defects=0
            for r in range(n):
                if (r,b) not in S or (r,s) in S or (r,s) not in P:
                    continue
                t,c=P[r,b],P[r,s]
                plus+=int((s,t) in H)
                minus+=int((s,t) not in H)
                defects+=int((r,t,c) not in arcs and (r,c,t) not in arcs)
            assert plus-forward[b,s]>=0 and minus-reverse[b,s]>=0
            assert plus+minus==forward[b,s]+reverse[b,s]+defects
            stats["mixed strata"]+=1
        D={arc:rng.randrange(5) for arc in arcs}
        X=Counter()
        Y=Counter()
        for (r,t,c),d in D.items():
            X[r,t]+=d
            Y[r,c]+=d
        src={i for i in G if X[i]>=Y[i]}
        cost=sum(d for (r,t,c),d in D.items() if (r,t) not in src or (r,c) in src)
        loss=sum(min(X[i],Y[i]) for i in G)
        assert cost<=loss and loss**2<=len(G)*sum(X[i]*Y[i] for i in G)
        stats["fractional cuts"]+=1


def main():
    stats=Counter()
    rng=Random(1157493)
    local(stats)
    for n in range(6,23):
        for _ in range(16):
            cells=list(product(range(n),repeat=2))
            rng.shuffle(cells)
            P={}
            rows=defaultdict(set)
            cols=defaultdict(set)
            for x,b in cells[:int(.56*n*n)]:
                options=sorted(set(range(n))-rows[x]-cols[b])
                if options:
                    z=rng.choice(options)
                    rows[x].add(z)
                    cols[b].add(z)
                    P[x,b]=z
            board(n,P,rng,stats)
    print("Random",dict(stats))
    # Planted local tests. The last optional edge flips the common product.
    P={(0,1):0,(1,0):0,(1,1):1,(2,0):2,(3,1):2,(3,0):3,
       (3,2):1,(4,2):3,(2,3):0,(0,3):4,(0,4):2,(1,5):3}
    for success in [False,True]:
        if success:
            P[2,6]=1
        key="joint agreement" if success else "joint failure"
        count=stats[key]
        board(7,P,rng,stats)
        assert stats[key]>count
    assert min(stats["reverse agreement"],stats["forward loss"])>0
    print(dict(stats))


if __name__=="__main__":
    main()
