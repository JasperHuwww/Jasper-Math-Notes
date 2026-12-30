"""Exact tests for the local estimates and double transport in swap-colours.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random


def run(tab,n,rng,stats):
    ids=range(n)
    pairs=list(product(ids,repeat=2))
    col={(x,t):y for x,y,t in tab}
    sym={(x,y):t for x,y,t in tab}
    row={(y,t):x for x,y,t in tab}
    assert len(tab)==len(col)==len(sym)==len(row)
    stats['tables']+=1
    adj={(a,b):[(r,col[a,sym[r,b]]) for r in ids if (r,b) in sym and (a,sym[r,b]) in col]
         for a,b in pairs}
    D={v:Q(len(adj[v]),n) for v in pairs}
    W={v:Q(rng.randrange(1,5),4) if v in sym else Q(0) for v in pairs}
    H={(a,z):Q(int((a,z) in col)+rng.randrange(4),4) for a,z in pairs}
    base=defaultdict(list)
    for a,z in pairs:
        base[a%2,z%2].append(H[a,z])
    approx={v:sum(l)/len(l) for v,l in base.items()}
    for a,z in pairs:
        H[a,z]=(H[a,z]+3*approx[a%2,z%2])/4

    def lift(U):
        return {v:[U[a,sym[p,b]] if (p,b) in sym else Q(0) for p in ids]
                for v in pairs for a,b in [v]}
    def step(A):
        return {v:[sum((A[w][p] for w in li),Q(0))/len(li) if li else Q(0) for p in ids]
                for v,li in adj.items()}
    def dot(u,v):
        return sum(a*b for a,b in zip(u,v))/n
    def bracket(A,B):
        return sum(D[v]*dot(A[v],B[v]) for v in pairs)/n**2
    def combine(A,B,sgn):
        return {v:[(x+sgn*y)/2 for x,y in zip(A[v],B[v])] for v in pairs}
    def times(A,M):
        return {v:[x*M[v] for x in A[v]] for v in pairs}

    h=lift(H)
    f=lift({(a,z):Q(int((a,z) in col)) for a,z in pairs})
    raw=step(h)
    lower=bracket(times(f,W),raw)
    for _ in range(3):
        assert bracket(times(f,W),raw)>=lower**2
        stats['local returns']+=1
        raw=step(step(raw))
    alpha=Q(1,4)
    cond=diag=energy=err=err_cap=Q(0)
    minsize=n
    wt=Q(1,2)
    for s in ids:
        groups=defaultdict(list)
        for a in ids:
            if (a,s) in sym:
                groups[a%2,sym[a,s]%2].append(a)
        for I in groups.values():
            minsize=min(minsize,len(I))
            mu=Q(1,n**3*len(I))
            for a,p in product(I,repeat=2):
                t=sym[a,s]
                t1=sym[p,s]
                bound=sum(abs(H[a,z]-H[p,z])+abs(H[z,t]-H[z,t1]) for z in ids)
                err_cap+=bound*mu
                bothcost=Q(0)
                for b in ids:
                    def good(i):
                        return ((i,b) in sym and W[i,b]>=wt and (b,sym[i,s]) in row
                                and H[i,sym[i,b]]>alpha
                                and H[row[b,sym[i,s]],sym[i,s]]>alpha)
                    diag+=mu*good(a)
                    if good(a) and good(p):
                        cond+=mu
                        r=row[b,t]
                        v,w=(a,b),(r,s)
                        assert w in adj[v]
                        d1=abs(H[a,sym[p,b]]-H[p,sym[p,b]])
                        d2=abs(H[r,t1]-H[r,t])
                        bothcost+=d1+d2
                        err+=(d1+d2)*mu
                        energy+=mu*h[v][p]*h[w][p]
                        assert h[v][p]*h[w][p]>=alpha**2-alpha*(d1+d2)
                        stats['resampled pairs']+=1
                        stats['distinct rows']+=a!=p
                assert bothcost<=bound
    assert cond>=diag**2 and err<=err_cap
    assert bracket(times(h,W),step(h))>=wt*minsize*energy/n
    assert energy>=cond*alpha**2-alpha*err

    R={v:[x-y for x,y in zip(f[v],h[v])] for v in pairs}
    U=R
    m=rng.choice((1,2,3))
    for _ in range(m):
        U=combine(U,step(step(U)),1)
    V=step(U)
    Z=combine(U,V,-1)
    normgap=bracket(U,U)-bracket(V,V)
    assert m*normgap<=2*(bracket(U,R)-bracket(U,U))
    def dist(u,v,sign):
        return sum((x-sign*y)**2 for x,y in zip(u,v))/n
    assert sum(dist(U[v],V[w],1) for v in pairs for w in adj[v])==n**3*normgap
    assert sum(dist(Z[v],Z[w],-1) for v in pairs for w in adj[v])<=n**3*normgap

    # Integrate the switch on ordered pairs sharing either source axis.
    for direction,A,B in ((0,U,V),(1,V,U)):
        lhs=rhs=after=control=budget=signed=Q(0)
        seen=set()
        for v in pairs:
            for t in ids:
                v1=(v[0],t) if direction==0 else (t,v[1])
                prod=dot(A[v],A[v1])**2
                lhs+=D[v]*D[v1]*prod/n**3
                control+=D[v]*D[v1]*dot(B[v],B[v1])**2/n**3
                for w,w1 in product(adj[v],adj[v1]):
                    if w[direction]!=w1[direction]:
                        continue
                    key=(v[direction],w,w1)
                    assert key not in seen
                    seen.add(key)
                    rhs+=prod/n**4
                    target=dot(B[w],B[w1])**2
                    after+=target/n**4
                    signed+=abs(prod-target)/n**4
                    budget+=Q(min(D[w],D[w1])<Q(1,2),n**4)
                    stats['common moves']+=1
                    stats['off diagonal']+=v!=v1
        assert lhs<=rhs and abs(rhs-after)<=signed and signed**2<=16*normgap
        assert after<=budget+4*control
        stats['strict Jensen']+=lhs<rhs


def main():
    stats=Counter()
    rng=Random(389)
    for n in range(2,7):
        bases=[[(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)]]
        if n==6:
            perms=list(permutations(range(3)))
            bases.append([(i,j,perms.index(tuple(p[t] for t in q)))
                          for i,p in enumerate(perms) for j,q in enumerate(perms)])
        for cells in bases:
            for j in range(10):
                run([cell for cell in cells if rng.randrange(9)>=j],n,rng,stats)
    print(dict(stats))


if __name__=="__main__":
    main()
