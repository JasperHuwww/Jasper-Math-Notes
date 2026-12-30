"""Exact finite loads and numerical covariance checks for correlated-six and swap-colours §8."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random
from math import sqrt

from check_codex_signed_six_spectrum import eig, gram, dot


def grid(tab):
    sym={(a,b):z for a,b,z in tab}
    col={(a,z):b for a,b,z in tab}
    row={(b,z):a for a,b,z in tab}
    assert len(tab)==len(col)==len(row)==len(sym)
    adj=defaultdict(dict)
    for (a,z),s in col.items():
        for (b,t),r in row.items():
            if t==z:
                adj[a,b][z]=(r,s)
    return sym,col,row,adj


def check(tab,n,rng,stats):
    stats["boards"]+=1
    ids=range(n)
    pairs=list(product(ids,repeat=2))
    E,M,T,full=grid(tab)
    U,M0,T0,adj=grid([e for e in tab if rng.randrange(8)])
    ambient=Counter((i,j) for li in full.values() for i,j in product(li.values(),repeat=2))
    small=Counter((i,j) for li in adj.values() for i,j in product(li.values(),repeat=2))
    assert all(v<=ambient[k]<=n for k,v in small.items())
    # Numerators at common denominator 4, including every finite mixed error.
    H={v:rng.randrange(1,4) for v in pairs}
    f={(a,b):[4*int((p,b) in E and (a,E[p,b]) in M) for p in ids] for a,b in pairs}
    h={(a,b):[H[a,E[p,b]] if (p,b) in E else 0 for p in ids] for a,b in pairs}
    R={v:[x-y for x,y in zip(f[v],h[v])] for v in pairs}
    for l in [1,2]:
        seen=set()
        cost=0
        for v in pairs:
            def apply(w,bs):
                nonlocal cost
                key=(v[0],v[1])+bs
                assert key not in seen
                seen.add(key)
                assert dot(f[v],f[w])==dot(h[v],h[w])+dot(R[v],R[w])+dot(R[v],h[w])+dot(h[v],R[w])
                cost+=abs(dot(R[v],h[w]))
                stats["path mixed identities"]+=1
            for u in full[v].values():
                if l==1:
                    apply(u,(u[1],))
                else:
                    for w in full[u].values():
                        apply(w,(u[1],w[1]))
        D=[[4*int((i,z) in M)-H[i,z] for z in ids] for i in ids]
        HH=[[H[i,z] for z in ids] for i in ids]
        op=sqrt(max(eig(gram(D))))
        nuc=sum(sqrt(max(0,t)) for t in eig(gram(HH)))
        assert cost<=n**(l+1)*op*nuc+1e-5
    # True and auxiliary signed vectors. The latter stress the diagonal lift.
    for Q in (R,{v:[rng.choice([-1,1])] for v in pairs}):
        marks=set()
        arcs=set()
        for q in pairs:
            for x,w in adj[q].items():
                if w not in U or w==q or dot(Q[q],Q[w])>=0:
                    continue
                a,b=w
                arcs.add((x,a,q[0]))
                assert (a,x) in M0 and M0[a,x]==q[1] and M0[q[0],x]==b
                marks.add((x,q))
        faces=defaultdict(set)
        load=Counter()
        for (t,x),d in M0.items():
            for u,v in pairs:
                qs=((t,v),(u,v),(u,d))
                if all((x,q) in marks for q in qs):
                    c=T0[v,x]
                    assert {(x,c,t),(x,c,u),(x,t,u)}<=arcs
                    faces[u,v].add((x,t,d))
                    stats["transitive triples"]+=1
                    for i,q in enumerate(qs):
                        load[i,q,x]+=1
        assert sum(map(len,faces.values()))==sum(
            (x,c,t) in arcs and (x,c,u) in arcs and (x,t,u) in arcs
            for x,c,t,u in product(ids,repeat=4))
        assert max(load.values(),default=0)<=n
        hit=Counter()
        for (u,v),tri in faces.items():
            xt={(x,t) for x,t,d in tri}
            xd={(x,d) for x,t,d in tri}
            assert len(tri)==len(xt)==len(xd)
            for x,t,d in tri:
                for y in ids:
                    if (y,t) not in xt or (y,d) not in xd:
                        continue
                    good=True
                    for i,q in enumerate(((t,v),(u,v),(u,d))):
                        assert (x,q) in marks and (y,q) in marks
                        hit[i,q,x,y]+=1
                        a,b=adj[q][x],adj[q][y]
                        assert a in U and b in U and 1<=small[a,b]<=ambient[a,b]
                        assert dot(Q[a],Q[q])*dot(Q[b],Q[q])>0
                        good&=dot(Q[a],Q[b])>0
                    stats["three-slot lifts"]+=1
                    stats["new signed lifts"]+=good and y!=x
        assert max(hit.values(),default=0)<=n

    # Uniform pair vs weighted path scaling, no asymptotic assumptions.
    Y=[[x/(4*n**1.5) if v in U else 0. for x in R[v]] for v in pairs]
    eigs=eig(gram(list(zip(*Y))))
    assert sum(eigs)<=1+1e-8
    for j in range(n+1):
        assert sum(t*t for t in eigs[j:])<=1/(j+1)+1e-7
        stats["spectral tails"]+=1
    for l in [1,2,3,4]:
        occ=Counter()
        for start in pairs:
            partial=[(start, start in E)]
            for _ in range(l):
                partial=[(w,seen or w in E) for v,seen in partial for w in full[v].values()]
            for end,seen in partial:
                if seen:
                    occ[start,end]+=rng.randrange(5)
        for side in [0,1]:
            count=Counter()
            for k,v in occ.items():
                count[k[side]]+=v
            assert all(v<=4*len(full[w])*n**(l-1) for w,v in count.items())
        score=lambda v,w:dot(R[v],R[w])**2
        total=sum(score(i,j) for i,j in product(pairs,repeat=2))
        for rank in [1,2,n]:
            contrib=0
            for (v,w),load in occ.items():
                if load*n*n<=4*n**l*rank:
                    contrib+=load*score(v,w)
            assert contrib*n*n<=4*n**l*rank*total
            stats["filtered endpoint charges"]+=1


def main():
    stats=Counter()
    rng=Random(390)
    for n in range(2,8):
        bases=[[(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)]]
        if n==6:
            perms=list(permutations(range(3)))
            bases.append([(i,j,perms.index(tuple(p[t] for t in q)))
                          for i,p in enumerate(perms) for j,q in enumerate(perms)])
        for cells in bases:
            for cut in [0,0,1,2,3,5,7,9]:
                check([c for c in cells if rng.randrange(10)>=cut],n,rng,stats)
    assert stats["new signed lifts"]>0
    print(dict(stats))


if __name__=="__main__":
    main()
