"""Finite accounting for negative walks, both prism moves, and the degree bounds."""
from itertools import product, permutations, combinations_with_replacement
from collections import Counter, defaultdict
from random import Random
from fractions import Fraction as Q

rng=Random(600)
stats=Counter()

def test_paths(n,T):
    # Greedily take moves of each sign and restrict arcs already used.
    perms=list(permutations(range(n)))
    poses=list(T)
    arcs=defaultdict(list)
    used=set()
    candidates=list(product([-1,1],perms,perms))
    rng.shuffle(candidates)
    for sign,f,g in candidates:
        def image(q):
            a,d=q
            return (f[a],g[d]) if sign==1 else (f[d],g[a])
        domain={q:image(q) for q in poses if image(q)!=q and
                T.get(image(q))==T[q] and (sign,q,image(q)) not in used}
        for q,p in domain.items():
            used.add((sign,q,p))
            arcs[q].append((p,sign,(sign,f,g)))
    mark=set(rng.sample(poses,(len(poses)+1)//2))
    for ell in (2,3,4,5):
        cases=defaultdict(list)
        for q in mark:
            paths=[(q,1,())]
            for _ in range(ell-1):
                paths=[(p,sign*s,idx+(i,)) for r,sign,idx in paths for p,s,i in arcs[r]]
            for p,sign,idx in paths:
                for p2,s,i in arcs[q]:
                    if p2!=p or sign*s!=-1:
                        continue
                    a,d=q
                    x,j=p
                    b,c=(idx[-1],i) if sign==1 else (i,idx[-1])
                    cases[(idx[:-1],sign)].append((a,d,x,j,T[q],b,c))
                    stats["walks"]+=1
        for rows in cases.values():
            assert len(set(rows))==len(rows)
            assert all((a,d) in mark and T[x,j]==T[a,d]==v for a,d,x,j,v,b,c in rows)
            # All six projected relations and the four degree-three vertices.
            for i,j,k in ((0,1,4),(2,3,4),(0,2,5),(1,3,5),(1,2,6),(0,3,6)):
                assert max(Counter((z[i],z[j]) for z in rows).values())<=n
                if k==4:
                    continue
                out={(z[i],z[k]):z[j] for z in rows}
                back={(z[j],z[k]):z[i] for z in rows}
                assert all(out[z[i],z[k]]==z[j] and back[z[j],z[k]]==z[i] for z in rows)
                for lim in [1,2,3]:
                    freq=Counter((z[i],z[k]) for z in rows)
                    filtered={tuple(z[l] for l in (i,j,k)) for z in rows if freq[z[i],z[k]]>=lim}
                    assert max(Counter((u,v) for u,v,w in filtered).values(),default=0)*lim<=n
                    stats["trims"]+=1

def test_prisms(n,T):
    rc=[(x,y,z) for (x,y),z in T.items()]
    for perm in permutations(range(3)):
        L={(q[perm[0]],q[perm[1]]):q[perm[2]] for q in rc}
        row={(x,a):y for (x,y),a in L.items()}
        col={(y,a):x for (x,y),a in L.items()}
        tips=defaultdict(list)
        for (r,t),b in L.items():
            for a in range(n):
                if (r,a) in row and (t,a) in col:
                    x,y=col[t,a],row[r,a]
                    tips[x,y,b].append((r,t,a))
        neg=defaultdict(set)
        pos=defaultdict(set)
        N=set()
        P=set()
        for (x,y,b),vals in tips.items():
            for (r,t,a),(R,U,h) in product(vals,repeat=2):
                assert (col[t,L[R,U]],row[R,L[x,U]])==(r,y)
                assert (col[row[r,a],h],row[col[t,a],h])==(R,U)
                neg[x,t,r,y].add((R,U))
                pos[r,t,R,U].add((a,h))
                assert ((x,t),(R,U)) not in N and ((r,t),(a,h)) not in P
                N.add(((x,t),(R,U)))
                P.add(((r,t),(a,h)))
                stats["ordered prisms"]+=1
        assert max(map(len,neg.values()),default=0)<=n
        assert max(map(len,pos.values()),default=0)<=n

def scalar():
    def g(x):
        return (1-x)*(x-Q(1,2))*abs(x-Q(1,2))
    for i,j,k in combinations_with_replacement(range(33),3):
        a,b,c=Q(i,32),Q(j,32),Q(k,32)
        d=Q(3,4)-(a+b)*(1-c)-c*(1-b)-g(a)-g(b)-g(c)
        assert d>=0 and ((d==0)==(a==b==c==Q(1,2)))
        stats['scalar']+=1
    for i,j in combinations_with_replacement(range(97),2):
        a,b=Q(i,96),Q(j,96)
        z=max(0,a-Q(1,3))*(1-b)+max(0,b-Q(1,3))*(1-a)+2*(1-b)/3+g(a)+g(b)
        assert z<=Q(1,2) and ((z==Q(1,2))==(a==b==Q(1,2)))
        stats['two degree prices']+=1
    # Match the incident signs on each side of a fixed t after transporting
    # through its matching. Every row must admit n/2 possible partners.
    for n in [2,4,6,8,10]:
        for v in product([-1,0,1],repeat=n):
            if all(x==0 for x in v):
                continue
            if all(2*v.count(-x)>=n for x in set(v)):
                assert v.count(1)==v.count(-1)==n//2
                stats['balanced matching partitions']+=1
    for n in range(1,21):
        for i,j,k in product(range(n+1),repeat=3):
            if i+j+k>n or 2*k>n:
                continue
            cups=[Q(i,i+j)]*i+[Q(j,i+j)]*j if i+j else []
            cups+=[Q(1,2)]*k
            assert sum(map(g,cups))==0
            assert all(Q(l,n)<=c and Q(r,n)<=1-c for l,r,c in
                       zip([i]*i+[j]*j+[k]*k,[j]*i+[i]*j+[k]*k,cups))
            stats["signed and residual sizes"]+=1

def charts(G,mul):
    inv={a:next(b for b in G if mul(a,b)==G[0]) for a in G}
    # Coordinates (row, column, symbol); four unrelated symbol permutations
    # are not needed. A shift within one symbol fibre already spoils closure.
    for twist in (False,True):
        T={}
        for i,j,x,y in product(range(2),range(2),G,G):
            if i==j==0:
                z=mul(x,y)
                if twist:
                    z=mul(z,G[1])
            elif i==j==1:
                z=mul(y,x)
            elif i:
                z=mul(x,inv[y])
            else:
                z=mul(inv[y],x)
            T[(i,x),(j,y)]=(i^j,z)
        X=list(product(range(2),G))
        inv1={(x,z):y for (x,y),z in T.items()}
        inv2={(y,z):x for (x,y),z in T.items()}
        n=len(G)
        assert len(inv1)==len(inv2)==len(T)
        for i,j in product(range(2),repeat=2):
            R=[(i,x) for x in G]
            C=[(j,x) for x in G]
            B=[(i^j,x) for x in G]
            A=[(1^i^j,x) for x in G]
            # Always check the prediction with one fixed anchor and the
            # two transports, even when the prediction has errors.
            h=A[0]
            pred={(inv2[y,h],inv1[x,h]):T[x,y] for x,y in product(R,C)}
            errs=pred_miss=joint_err=0
            for x,y,a in product(R,C,A):
                p,q=inv2[y,a],inv1[x,a]
                b=T[x,y]
                errs+=pred[p,q]!=b
                pred_miss+=pred[p,q]!=T[p,q]
                u,v=inv2[q,h],inv1[p,h]
                assert pred[p,q]==T[u,v]
                joint_err+=T[u,v]!=b
                assert (inv1[u,b]==v)==(T[u,v]==b)
                stats["transport positions"]+=1
            assert joint_err==errs
            if not twist:
                assert not errs and not pred_miss
            if twist and not errs and pred_miss:
                stats["predictions differing from actual"]+=pred_miss
            if not errs:
                b0=B[0]
                def t(a,x):
                    return inv2[inv1[x,a],h]
                def s(b,x):
                    return inv2[inv1[x,b],b0]
                for x,a,b in product(R,A,B):
                    assert s(b,t(a,x))==t(a,s(b,x))
                    stats["commuting chart tests"]+=1

for n in range(1,10):
    for it in range(15):
        T={(x,y):(x+y)%n for x,y in product(range(n),repeat=2) if it%3 or rng.randrange(3)}
        if n<=4:
            test_paths(n,T)
        test_prisms(n,T)
        stats["boards"]+=1
scalar()
for n in range(2,7):
    charts(list(range(n)),lambda x,y:(x+y)%n)
charts(list(permutations(range(3))),lambda x,y:tuple(x[j] for j in y))
assert stats["predictions differing from actual"]
print(dict(stats))
