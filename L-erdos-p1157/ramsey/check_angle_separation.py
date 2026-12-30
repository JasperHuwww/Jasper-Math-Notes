"""Finite audit of the two loads, random marks and edge roles."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random
from fractions import Fraction

from check_isolated_arcs import systems, latin_hist


def role_pair(vertices,P,roots,h,roles,stats):
    if not vertices:
        return
    m=len(vertices)
    U=range(m)
    T,A={},{}
    for r,s in product(U,repeat=2):
        x,j,t=vertices[r]
        a,i,u=vertices[s]
        assert t==u
        T[r,s]=2*int(a in P[j])
        A[r,s]=2*int(a in P[j] and (x,i,P[j][a]) in roots and
                      len(roots[x,i,P[j][a]])>=h and
                      (a,j,t) in roots[x,i,P[j][a]])
        assert A[r,s]<=T[r,s]
    out=[sum(A[r,s] for s in U) for r in U]
    inc=[sum(A[r,s] for r in U) for s in U]
    for r,e in enumerate(vertices):
        assert out[r]==2*roles[e][0] and inc[r]==2*roles[e][1]
    # Keep the error of replacing T by the constant 1 explicitly.
    # D1+D2 is the number of failed shortcut tests with weight eight.
    residual=0
    d1=d2=gap=bound=0
    for u,v,z in product(U,repeat=3):
        av,az,zb=A[u,v],A[u,z],A[z,v]
        tv,tz,tt=T[u,v],T[u,z],T[z,v]
        d1+=av*(tz-az)*(tt-zb)
        d2+=(tv-av)*az*zb
        residual+=av*(tz*tt-1-az*(tt-1)-(tz-1)*zb)+(tv-1)*az*zb
        gap+=tv*az*zb*abs(out[z]-inc[z])
        bound+=av*az*zb*(abs(out[u]-inc[z])+abs(out[z]-inc[v])
                          +abs(out[u]-inc[v]))+(tv-av)*az*zb*2*m
    stat=sum(3*(a-b)**2+(a+b-m)**2 for a,b in zip(out,inc))
    assert m**3-stat==4*(d1+d2-residual)
    assert gap<=bound
    stats['pivot_graphs']+=1
    stats['shortcut_tests']+=m**3
    stats['nonzero_replacement']+=int(residual!=0)
    stats['shortcut_errors']+=(d1+d2)//8


def audit(n,E,stats,rng):
    X=range(n)
    P,T,M=([{} for i in X] for _ in range(3))
    for x,i,t in E:
        P[i][x],T[i][t],M[t][x]=t,x,i
    H=latin_hist(n,E)
    roots=defaultdict(list)
    for x,j,t in E:
        for i in X:
            if x not in P[i] or t not in T[i]:
                continue
            a,v=T[i][t],P[i][x]
            if a not in P[j] and v not in T[j] and a not in M[v]:
                roots[a,j,v].append((x,i,t))
                # All three complementary pairs are missing, so all three
                # orientations are good.
    loads=defaultdict(set)
    for (x,b,c),L in roots.items():
        for (r,j,t),(s,i,v) in product(L,repeat=2):
            assert P[j][r]==P[i][s]==c
            assert P[b][r]==P[j][x] and P[b][s]==P[i][x]
            key=(x,j,i)
            assert (r,s) not in loads[key]
            loads[key].add((r,s))
    assert sum(map(len,loads.values()))==sum(len(L)**2 for L in roots.values())
    gram=Counter()
    for L0 in roots.values():
        S={j for r,j,t in L0}
        assert len(S)==len(L0)
        gram.update(product(S,repeat=2))
    for j,i in product(X,repeat=2):
        assert gram[j,i]==sum(len(loads[x,j,i]) for x in X)
        assert gram[j,i]<=n*n
        stats['gram_pairs']+=1
    mark_rng=Random(n*1157219+len(E))
    for _ in range(3):
        S={j for j in X if mark_rng.randrange(3)}
        m2=sum(sum(j in S and i in S for x,i,t in L0)**2
               for (a,j,v),L0 in roots.items())
        assert m2<=sum(gram[j,i] for j,i in product(S,repeat=2))
        stats['gram_restrictions']+=1
    # Compare discrepancy and equal crosses with both error types retained.
    for j,i in product(X,repeat=2):
        if j==i:
            continue
        for t in T[j].keys() & T[i].keys():
            x,a=T[j][t],T[i][t]
            if x not in P[i] or a in P[j]:
                continue
            v=P[i][x]
            for p in P[i].keys() & P[j].keys():
                bit=(p in M[v])
                cross=(x in M[P[i][p]])
                other=(a in M[P[j][p]])
                assert int(bit!=other)<=int(cross==other)+int(bit==cross)
                stats['gram_flips']+=1
    pools={(j,i):{(r,T[i][c]) for r,c in P[j].items() if c in T[i]}
           for j,i in product(X,repeat=2)}
    for (x,j,i),L in loads.items():
        assert L<=pools[j,i]
        assert len({M[P[j][x]][r] for r,s in L})==len(L)
    W=defaultdict(set)
    for j in X:
        for r,s in product(P[j],repeat=2):
            W[P[j][r],P[j][s]].add((r,s))
    assert sum(len(L) for L in W.values())<=n**3
    for h in sorted({1,2,max(1,n//3)}):
        roles=defaultdict(Counter)
        ang=defaultdict(set)
        match=defaultdict(dict)
        for R,L in roots.items():
            a,j,v=R
            if len(roots[R])<h:
                continue
            for x,i,t in L:
                edges=((a,i,t),(x,j,t),(x,i,v))
                for axis,edge in enumerate(edges):
                    roles[edge][axis]+=1
                    for k in range(3):
                        if k==axis:
                            continue
                        other=edges[3-axis-k]
                        assert edge[k]==other[k]
                        assert other not in ang[edge,k]
                        ang[edge,k].add(other)
                match[x,i,j]=R
        assert sum(len(C) for C in ang.values())==6*len(match)
        for t in X:
            role_pair([(x,j,t) for x,j in M[t].items()],P,roots,h,roles,stats)
        count=Counter()
        for edge in E:
            for k in range(3):
                assert len(ang[edge,k])==sum(roles[edge].values())-roles[edge][k]
            s=[min(n,4*roles[edge][k]) for k in range(3)]
            u,v,w=s
            assert (u+v+w)*n*n-(u*v+v*w+w*u)*n == (
                    n**3-u*v*w-(n-u)*(n-v)*(n-w))
            spread=(u-v)**2+(u-w)**2+(v-w)**2
            deviation=(2*(u+v+w)-3*n)**2
            pairs=(u+v-n)**2+(u+w-n)**2+(v+w-n)**2
            assert 3*pairs==spread+deviation
            assert 12*((u+v+w)*n-u*v-v*w-w*u)==9*n*n+2*spread-deviation
            stats['role_tests']+=1
        for R,L in roots.items():
            if len(roots[R])<h:
                continue
            x,b,c=R
            for (r,j,t),(s,i,v) in product(L,repeat=2):
                count[x,j,t,b]+=int((x,i,v) not in ang[(x,j,t),0])
                assert v in T[b]
                if (x,i,v) in ang[(x,j,t),0]:
                    stats['high_angle_in_pair']+=1
        for (x,j,t,b),z in count.items():
            assert z<=sum(v in T[b] and (x,i,v) not in ang[(x,j,t),0]
                          for i in X for v in [P[i].get(x)] if v is not None)
        for g in (1,2):
            lists=defaultdict(dict)
            for key,R in match.items():
                x,i,j=key
                if len(loads[x,j,i])>=g:
                    lists[R][i]=x
            image=set()
            for R,index in lists.items():
                a,j,v=R
                assert len(set(index.values()))==len(index)
                for i,x in index.items():
                    assert T[i][P[j][x]]==a and P[i][x]==v
                    for l,p in index.items():
                        if p not in P[i] or len(loads[p,j,i])<g or (p,i,j) not in match:
                            continue
                        key=x,p,j,i
                        assert key not in image
                        image.add(key)
                        t,u,w=P[j][x],P[j][p],P[i][p]
                        q=H[t,v,u,w]
                        common=loads[x,j,i] & loads[p,j,i]
                        assert common<=W[t,v]&W[u,w]
                        joint=Fraction(len(common),len(pools[j,i]))
                        assert joint<=Fraction(len(W[t,v]&W[u,w]),g)
                        stats['marked_recombinations']+=int(x!=p and bool(common))
                        stats['probability_tests']+=1
                        stats['q_nontrivial']+=int(q>1)
        stats['cases']+=1
    # Lists of edges marked on all three positions. Matchings in the mark
    # contain each pair at most n times before duplication.
    D={edge for edge in E if rng.randrange(5)}
    DH={(j,t) for x,j,t in D}
    marks=Counter()
    for (x,b,c),L in roots.items():
        L0=[(j,t) for r,j,t in L if {(x,j,t),(r,b,t),(r,j,c)}<=D]
        marks.update(L0)
        for (j,t),(i,v) in product(L0,repeat=2):
            if (i,t) in DH:
                a=T[i][t]
                assert {(a,i,t),(x,j,t),(x,i,v)}<=D
                stats['marked_crosses']+=1
    assert max(marks.values(),default=0)<=n
    stats['systems']+=1


if __name__=='__main__':
    stats=Counter()
    rng=Random(1157218)
    for n,E in systems():
        audit(n,E,stats,rng)
    for n in (6,7,8,11,16):
        for trial in range(12):
            E=[(x,i,x^i if n in (8,16) else (x+i)%n)
               for x,i in product(range(n),repeat=2) if rng.random()<0.5]
            for perm in permutations(range(3)):
                audit(n,[tuple(e[i] for i in perm) for e in E],stats,rng)
    print(dict(stats))
