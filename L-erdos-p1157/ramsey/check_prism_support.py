"""Finite accounting for the prism-support projections and degree slack."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, permutations
from random import Random

from check_isolated_arcs import systems,latin_hist


def cut_discrepancy(H,n):
    # Twice the unnormalized discrepancy, via the optimal column set
    # at each row subset.
    best = 0
    for mask in range(1<<n):
        vec = [sum(2*(t in H[i])-1 for i in range(n) if (mask>>i)&1)
               for t in range(n)]
        best = max(best,sum(max(0,x) for x in vec),-sum(min(0,x) for x in vec))
    return best


def test(n,E,stats):
    stats['systems'] += 1
    X = range(n)
    P,T,M = ([{} for _ in X] for _ in range(3))
    for x,i,t in E:
        P[i][x],T[i][t],M[t][x]=t,x,i
    Yhist = latin_hist(n,[(x,t,i) for x,i,t in E])
    Zhist = latin_hist(n,E)
    cut = cut_discrepancy(T,n)
    D,Z,L,W,V = (defaultdict(dict) for _ in range(5))
    for x,p in product(X,repeat=2):
        for v in M:
            if x in v and p in v:
                d = v[x],v[p]
                D[x,p][d] = P[d[0]][x]
                L[d][x,p] = P[d[0]][x]
        for j in X:
            if x in P[j] and p in P[j]:
                z=P[j][x],P[j][p]
                Z[x,p][z]=j
                W[z][x,p]=j
    for a in X:
        cols = [b for b in X if a in P[b]]
        for i,l in product(cols,repeat=2):
            V[i,l][P[i][a],P[l][a]]=a
    # An independent triangle enumeration, grouped by the outer triple.
    roots=Counter()
    for x,j,t in E:
        for i in X:
            if t not in T[i] or x not in P[i]:
                continue
            a,v = T[i][t],P[i][x]
            if a not in P[j] and v not in T[j] and a not in M[v]:
                roots[a,j,v]+=1
    total=sum(k*k for k in roots.values())
    stats['prisms']+=total
    local=[]
    for e in product(X,repeat=2):
        A={d:set() for d in D[e]}
        B={z:set() for z in Z[e]}
        for d,z in product(A,B):
            if z not in V[d]:
                continue
            a,j,v=V[d][z],Z[e][z],D[e][d]
            if a in P[j] or v in T[j] or a in M[v]:
                continue
            A[d].add(z)
            B[z].add(d)
            assert z[0] in T[d[0]]
        local.append((A,B))
    assert sum(len(a) for A,B in local for a in A.values())==total

    # An additional Cauchy bound. Sum mixed intersections only on L.
    common = defaultdict(set)
    for d,entry in V.items():
        for z in entry:
            common[z].add(d)
    m2 = sum(len(V[d].keys() & Z[e].keys())**2 for d in L for e in L[d])
    assert total**2 <= sum(map(len,L.values()))*m2
    projected = cap = 0
    for z,b in product(W,repeat=2):
        X0 = W[z].keys() & W[b].keys()
        Y0 = common[z] & common[b]
        if not X0 or not Y0:
            continue
        assert len(X0)==Zhist[z[0],b[0],z[1],b[1]]
        assert len(Y0)==Zhist[z[0],z[1],b[0],b[1]]
        left=sum(e in L[d] for e,d in product(X0,Y0))
        right=sum(e[0] in P[d[0]] for e,d in product(X0,Y0))
        assert left<=right
        projected+=left
        cap+=right
    assert projected==m2 and cap<=sum(k*k for k in Zhist.values())
    stats['projected_paths']+=projected
    for h in sorted({1,2,3,(n+1)//2}):
        tau = Fraction(n,7)  # tau n in the note
        HD=HZ=bad=lost=0
        lower = upper = slack = Fraction(0)
        for A,B in local:
            I={d:{b for b in A if len(L[d].keys() & L[b].keys())>=h} for d in A}
            J={z:{b for b in B if len(W[z].keys() & W[b].keys())>=h} for z in B}
            HD+=sum(map(len,I.values()))
            HZ+=sum(map(len,J.values()))
            for C,D0,sets,flip in [(B,A,J,False),(A,B,I,True)]:
                for v,N in C.items():
                    E0=sum(len(D0[u]-sets[v]) for u in N)
                    bad+=E0
                    L0=sum(len(D0[u]) for u in N)
                    U0=sum((t[0] in T[i[0]]) for i,t in
                           (product(sets[v],N) if flip else product(N,sets[v])))
                    assert L0<=E0+U0
                    assert 2*U0<=len(N)*len(sets[v])+cut
                    lower+=L0/(len(N)+tau)
                    upper+=(E0+U0)/(len(N)+tau)
                    lost+=len(N)*tau/(len(N)+tau)
                    slack+=sum(Fraction((len(D0[u])-len(N))**2,1)/
                               ((len(D0[u])+tau)*(len(N)+tau)) for u in N)
        assert HD == sum(k for k in Yhist.values() if k>=h)
        assert HZ == sum(k for k in Zhist.values() if k>=h)
        assert bad<=2*(h-1)*n**4
        assert lower+lost==2*total+slack/2
        assert lower<=upper<=Fraction(HD+HZ,2)+(bad+cut*n**3)/tau
        stats['thresholds']+=1
        stats['dropped_paths']+=bad
        stats['nonzero_slack']+=int(slack>0)
    # Weighted corner tests regrouped as synchronized lists.
    blocks=defaultdict(list)
    sums=Counter()
    for j,i in product(X,repeat=2):
        for x in P[j].keys() & P[i].keys():
            blocks[P[j][x],P[i][x]].append((j,i,x))
    for k in (0,1,2):
        lists=defaultdict(list)
        for entries in blocks.values():
            for copy in product(entries,repeat=k+1):
                lists[tuple((j,i) for j,i,x in copy)].append(copy[0][2])
        assert sum(map(len,lists.values()))<=n**(3+k)
        assert all(len(set(A))==len(A) for A in lists.values())
        mass=weight=0
        for keys,U in lists.items():
            j,i=keys[0]
            mass+=len(U)**2
            weight+=sum(p in M[P[i][x]] and P[j][x] in T[i] for x,p in product(U,repeat=2))
        assert mass==sum(v**(1+k) for v in Zhist.values())
        assert weight==sum(Zhist[P[j][x],P[i][x],P[j][p],P[i][p]]**k
                           for j,i in product(X,repeat=2)
                           for x,p in product(P[j].keys()&P[i].keys(),repeat=2)
                           if p in M[P[i][x]] and P[j][x] in T[i])
        stats['corners_'+str(k)]+=weight


if __name__=='__main__':
    counts=Counter()
    for n,E in systems():
        test(n,E,counts)
    rng=Random(1157217)
    for n in (5,7,8):
        for _ in range(6):
            E=[(x,i,x^i if n==8 else (x+i)%n)
               for x,i in product(range(n),repeat=2) if rng.random()<0.62]
            for perm in permutations(range(3)):
                test(n,[tuple(e[i] for i in perm) for e in E],counts)
    print(dict(counts))
