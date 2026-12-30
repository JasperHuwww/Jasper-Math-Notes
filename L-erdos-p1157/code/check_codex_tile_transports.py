"""Exact checks for tile-transports.md. Only uses the standard library."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

rnd = Random(1157327)
stats = Counter()


def anchors(n,r,m,E,k,part):
    # Return all positive moves fixing part. quotient class of x*z=y is
    # class x + class z = class y on every unthinned board.
    a,b,c = (0,1,2) if part==1 else (1,0,2)
    L = {(e[a],e[c]):e[b] for e in E}
    X = {(s,z):x for (x,z),s in L.items()}
    Z = {(s,x):z for (x,z),s in L.items()}
    T = Counter()
    W = defaultdict(list)
    H = {(k[x],k[z]):k[s] for (x,z),s in L.items()}
    for (u,v),(up,vp) in product(L,repeat=2):
        if L[u,v]!=L[up,vp]:
            continue
        row = {x:X[L[x,v],vp] for x in range(n) if (L.get((x,v)),vp) in X}
        col = {z:Z[L[u,z],up] for z in range(n) if (L.get((u,z)),up) in Z}
        assert len(set(row.values()))==len(row)
        assert len(set(col.values()))==len(col)
        P = {}
        for e in E:
            if e[a] not in row or e[c] not in col:
                continue
            d = list(e)
            d[a],d[c]=row[e[a]],col[e[c]]
            f = tuple(d)
            if f in E:
                P[e]=f
                T[e,f]+=1
        for i,j in product(range(r),repeat=2):
            if (i,k[v]) in H and H[i,k[v]]==H.get((j,k[vp])):
                W[i,j].append((P,row,col,v,vp))
                assert all(k[xp]==j for x,xp in row.items() if k[x]==i)
    assert max(map(len,W.values()),default=0)<=n*n*m
    assert all(T[e,f]==T[f,e] for e,f in T)
    S = Counter()
    for (e,f),t in T.items():
        S[e]+=t
    stats["eligible anchors"]+=sum(map(len,W.values()))
    return T,W,S


def word(A):
    V = {(x,z):y for x,y,z in A}
    P = set(x for x,z in V)
    Q = set(z for x,z in V)
    return Counter(tuple(V[e] for e in D)
                   for x,y,s,t in product(P,P,Q,Q)
                   for D in [[(x,s),(y,s),(y,t),(x,t)]]
                   if all(e in V for e in D))


def family(E,k,n,m,S):
    B = defaultdict(set)
    for e in E:
        B[tuple(k[v] for v in e)].add(e)
    groups = defaultdict(list)
    for (i,j,l),A in B.items():
        groups[j].append((word(A),sum(S[e] for e in A)))
    for A in groups.values():
        for _ in range(4):
            w = [rnd.randrange(5)+1 for a in A]
            T = Counter()
            for u,(q,v) in zip(w,A):
                for l in q:
                    T[l]+=u*q[l]
            d = min(v for q,v in A)
            assert sum(t*t for t in T.values())*(n**3*m*m)**8>=m**5*d**8*sum(w)**2
            stats["mixed bounds"]+=1


def trial(E,r,m,k,A,B,mul,inv):
    I,J = rnd.randrange(r),rnd.randrange(r)
    choose = lambda D: rnd.choice(D) if D else ({},{},{},0,0)
    # Condition on nonempty sampling intervals to test nontrivial lifts.
    aa = [choose(A[i,I]) for i in range(r)]
    bb = [choose(B[j,J]) for j in range(r)]
    pairs = defaultdict(dict)
    w = Counter()
    for e in E:
        x,y,z=e
        i,j,l=k[x],k[y],k[z]
        P,row,col,v,vp=aa[i]
        Q,lab,right,t,tp=bb[j]
        if e not in P or P[e] not in Q:
            continue
        f = Q[P[e]]
        assert (row[x],lab[y],right[col[z]])==f
        assert k[f[0]]==I and k[f[1]]==J
        a,b = mul(v,inv(vp)),mul(inv(t),tp)
        assert f==(mul(x,a),mul(y,b),mul(mul(inv(a),z),b))
        stats['wrong order detected']+=int(mul(mul(z,inv(a)),b)!=f[2])
        assert (i,j) not in pairs[f]
        pairs[f][i,j]=e
        w[z,f[2]]+=1
    charged = Counter()
    for f,D in pairs.items():
        for (i,j),(i1,j1) in product(D,repeat=2):
            if i==i1 or j==j1 or (i,j1) not in D or (i1,j) not in D:
                continue
            a,b,c,d=D[i,j],D[i,j1],D[i1,j],D[i1,j1]
            if k[a[2]]!=k[d[2]]:
                continue
            assert a[0]==b[0] and c[0]==d[0] and a[1]==c[1] and b[1]==d[1]
            stats["quotient boxes"]+=1
            if a[2]==d[2]:
                sig = frozenset((a,b,c,d))
                assert len(sig)==4 and sum(len({q[h] for q in sig}) for h in range(3))<=7
                charged[sig]+=1
                stats["exact boxes"]+=1
            else:
                stats["different diagonal"]+=1
    assert max(charged.values(),default=0)<=24
    n=r*m
    for s in set(k):
        assert sum(t for (z,v),t in w.items() if k[z]==s)<=r*m*m
    source = sum(max((w[z,v] for v in range(n)),default=0) for z in range(n))
    target = sum(max((w[z,v] for z in range(n) if k[z]==s),default=0)
                 for s in range(r) for v in range(n))
    for L in range(1,m+1):
        assert L*source<=L*L*target+r*r*m*m
        stats["predictor inequalities"]+=1


def board(r,m,noncomm,density):
    n=r*m
    if noncomm:
        group = list(permutations(range(3)))
        def mul(x,y):
            return group.index(tuple(group[x][i] for i in group[y]))
        k = [sum(a>b for h,a in enumerate(e) for b in e[h+1:])%2 for e in group]
    else:
        def mul(x,y):
            return (x+y)%n
        k = [x%r for x in range(n)]
    def inv(x):
        return next(y for y in range(n) if mul(x,y)==0)
    E = {(x,mul(x,z),z) for x,z in product(range(n),repeat=2) if rnd.random()<density}
    P,A,S = anchors(n,r,m,E,k,1)
    Q,B,T = anchors(n,r,m,E,k,0)
    assert S==T
    G = Counter()
    for (i,j),moves in A.items():
        for a in moves:
            G.update((e,f) for e,f in a[0].items() if k[e[0]]==i)
    assert G==P
    H = Counter()
    for (i,j),moves in B.items():
        for a in moves:
            H.update((e,f) for e,f in a[0].items() if k[e[1]]==i)
    assert H==Q
    total=weighted=0
    w = {e:rnd.randrange(5) for e in E}
    for (e,f),u in G.items():
        for (v,g),t in H.items():
            if v==f:
                total+=u*t
                weighted+=w[e]*u*t
    assert total==sum(s*s for s in S.values())
    assert weighted==sum(w[e]*u*S[f] for (e,f),u in P.items())
    # Numerator before dividing by the choices of two targets and anchor slots.
    assert total*n*n>=sum(S.values())**2
    assert total<=len(E)*r*r*(n*n*m)**2
    family(E,k,n,m,S)
    for _ in range(24):
        trial(E,r,m,k,A,B,mul,inv)
    stats['boards']+=1


if __name__=="__main__":
    for r,m,nc in [(2,2,False),(3,2,False),(2,3,True),(4,2,False)]:
        for density in [1,.94,.8,.68]:
            for _ in range(3):
                board(r,m,nc,density)
    assert stats['wrong order detected']>0 and stats['different diagonal']>0
    print(dict(stats))
