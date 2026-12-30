"""Finite accounting for comparison-components. No limiting errors suppressed."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157279)
totals = Counter()


def neg(x):
    return tuple(-s for s in x)


def dist(x, y):
    return sum(abs(a-b) for a,b in zip(x,y))


def board(n, density, xor):
    I = range(n)
    out = list(I)
    rng.shuffle(out)
    P = {(i,x): out[(i ^ x) if xor else (i+x)%n]
         for i,x in product(I,repeat=2) if rng.random()<density}
    T = {(i,z):x for (i,x),z in P.items()}
    M = {(x,z):i for (i,x),z in P.items()}
    assert len(T)==len(M)==len(P)
    phi, psi = dict(P), dict(T)
    for i,x in product(I,repeat=2):
        phi.setdefault((i,x),rng.randrange(n))
        psi.setdefault((i,x),rng.randrange(n))
    F = lambda p,i: 2*((i,p) in P)-1
    H = lambda i,t: 2*((i,t) in T)-1
    X = [tuple(2*((p,z) in M)-1 for z in I) for p in I]
    Z = list(zip(*X))
    def V(i,g):
        return tuple(-F(p,i)*g[phi[i,p]] for p in I)
    def W(i,g):
        return tuple(-H(i,t)*g[psi[i,t]] for t in I)
    D = {(i,j) for i in I for j in I if i<j and rng.random()<.86}
    D |= {(j,i) for i,j in D}
    totals['boards']+=1
    totals['noninjective maps']+=sum(len({phi[i,x] for x in I})<n for i in I)

    for t,u in product(I,repeat=2):
        J = {k for k in I if (k,t) in T and (k,u) in T}
        L = {i:M[T[i,t],u] for i in I if (i,t) in T and (T[i,t],u) in M}
        assert len(set(L.values()))==len(L)
        masks = {i:{k for k in J if (i,k) in D and (l,k) in D}
                 for i,l in L.items()}
        A = {i:[W(l,V(i,g)) for g in X] for i,l in L.items()}
        B = {i:[V(l,W(i,g)) for g in Z] for i,l in L.items()}
        C = {i:[V(i,W(l,g)) for g in Z] for i,l in L.items()}
        errors,records={},[]
        for i,l in L.items():
            a = T[i,t]
            for k in masks[i]:
                x,p=T[k,t],T[k,u]
                chain = (A[i][x],W(l,V(i,W(k,Z[t]))),neg(W(l,V(k,W(i,Z[t])))),
                         neg(W(l,V(k,X[a]))), W(k,V(l,X[a])), W(k,Z[u]), X[p])
                assert dist(chain[0],chain[-1])<=sum(map(dist,chain,chain[1:]))
                totals['seed chains']+=1
                for v in I:
                    assert C[i][v][x]==F(x,i)*H(l,phi[i,x])*X[psi[l,phi[i,x]]][v]
                if (i,x) in P and (i,p) in P and P.get((l,p))==P[i,x]:
                    v,w=P[i,x],P[i,p]
                    if X[p][v]!=X[x][w]:
                        records.append((i,k,v,w))
                for (j,p0),z in P.items():
                    if j!=k:
                        continue
                    v0=V(i,X[p0])
                    b0=tuple(F(p0,i)*a0 for a0 in Z[phi[i,p0]])
                    chain=(B[i][z],V(l,W(i,V(k,X[p0]))),neg(V(l,W(k,v0))),
                           neg(V(l,W(k,b0))),V(k,W(l,b0)),V(k,A[i][p0]))
                    errors[i,k,p0] = dist(chain[0],chain[-1])
                    assert errors[i,k,p0]<=sum(map(dist,chain,chain[1:]))
                    totals['commutations']+=1
        for a,b in [(0,1),(0,2),(0,3),(1,2),(1,3)]:
            assert len({(r[a],r[b]) for r in records})==len(records)
        totals['records']+=len(records)
        counts=Counter(j for i,j,v,w in records)
        assert sum(counts[j]**2 for j in counts)<=sum(j in masks[o]
                       for i,j,v,w in records for o in L)
        for i,j,v,w in records:
            assert j in masks[i]
            for k in masks[i]:
                x,p=T[k,t],T[k,u]
                assert abs(X[p][v]-X[x][w])<= (
                    abs(X[p][v]-A[i][x][v])+abs(A[i][x][v]-C[i][v][x])
                    +abs(C[i][v][x]-X[x][w]))
        for i,o in product(L,repeat=2):
            K=masks[i]&masks[o]
            if not K or i==o:
                continue
            da=[dist(a,b) for a,b in zip(A[i],A[o])]
            db=[dist(a,b) for a,b in zip(B[i],B[o])]
            spread=0
            edges=[(p,k,z) for (k,p),z in P.items() if k in K]
            for p,k,z in edges:
                left=sum(abs(B[i][z][q]-B[o][z][q]) for q in I if (k,q) in P)
                right=sum(abs(A[i][p][s]-A[o][p][s]) for s in I if (k,s) in T)
                assert abs(left-right)<=errors[i,k,p]+errors[o,k,p]
                assert abs(da[p]-db[z])<= (abs(2*left-db[z])+abs(2*right-da[p])
                    +2*(errors[i,k,p]+errors[o,k,p]))
                spread+=abs(da[p]-db[z])
                totals['partial bijections']+=1
            q=rng.randrange(1,n+1)
            costs=[sum((da[p]<=r)!=(db[z]<=r) for p,k,z in edges)
                   for r in range(q,2*q)]
            assert sum(costs)<=spread
            assert min(costs)*q<=spread
            totals['thresholds']+=1
            U={p for p in I if da[p]<=2*q}
            U.symmetric_difference_update({rng.randrange(n)})
            strip=[k for k in masks[o] if T[k,t] in U]
            on_i=[(v,w) for ii,j,v,w in records if ii==i and j in masks[o]]
            lhs=rhs=0
            for k in strip:
                x,p=T[k,t],T[k,u]
                lhs+=sum(abs(X[x][w]-X[p][v]) for v,w in on_i)
                rhs+=da[x]+dist(A[o][x],X[p])+sum(abs(A[i][x][v]-C[i][v][x])
                                                 for v in I)
                totals['outside own mask']+=len(on_i)*(k not in masks[i])
            rhs+=sum(dist(C[i][v],Z[w]) for v,w in on_i)
            assert lhs<=rhs
    for _ in range(10):
        U={p for p in I if rng.randrange(2)}
        for w,v in product(I,repeat=2):
            both={i for i in I if T.get((i,w)) in U and T.get((i,v)) in U}
            cost=sum(X[T[i,w]][v]==X[T[i,v]][w]==1 for i in both)
            assert len(both)<=cost+2*sum(X[p][w]!=X[p][v] for p in U)
            totals['intersections']+=1


if __name__=="__main__":
    for n in range(3,9):
        for density in (.45,.64,.78,.9):
            for _ in range(2):
                board(n,density,n in [4,8] and _==1)
    assert min(totals.values())>0
    print(dict(totals))
