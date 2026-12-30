"""Finite audit of central-residuals.md.

Use numerical Jacobi projections for the singular estimates. Check all
relabelled probe identities with their finite remainders. No board is
assumed to satisfy the limiting sign, cut or angular hypotheses.
"""
from collections import Counter, defaultdict
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems
from check_pivot_transfer import projection

TOL = 3.e-6


def check_board(n,edges,stats,rng):
    X = range(n)
    P = {(p,b):z for p,b,z in edges}
    T = {(b,z):p for p,b,z in edges}
    cells = {(p,z) for p,b,z in edges}
    assert len(edges)==len(P)==len(T)==len(cells)
    F = [[2*int((p,s) in P)-1 for s in X] for p in X]
    H = [[2*int((s,z) in T)-1 for s in X] for z in X]
    G = [[2*int((p,z) in cells)-1 for z in X] for p in X]
    A = [[p for p in X if (p,b) in P] for b in X]
    B = [set(P[p,b] for p in A[b]) for b in X]
    decf,dech = decompose(F),decompose(H)
    info = {}
    groups = defaultdict(list)
    for p,b,z in edges:
        for s in X:
            if (s,z) not in T or (p,s) not in P:
                continue
            j,u = T[s,z],P[p,s]
            info[b,s,p] = (j,z,u)
            if (j,b) not in P and (j,u) not in cells and (b,u) not in T:
                if rng.randrange(4):
                    groups[j,b,u].append(s)
    stats["boards"]+=1
    stats["own tips"]+=len(groups)
    for k in sorted({0,1,n//2,n-1,n}):
        D,opR = projection(decf,k)
        L,opS = projection(dech,k)
        R = [[x-y for x,y in zip(row,head)] for row,head in zip(F,D)]
        S = [[x-y for x,y in zip(row,head)] for row,head in zip(H,L)]
        e,flips,mass,proper = {},{},{},{}
        for b in X:
            xsum = sum(R[p][b]**2 for p in X)
            ysum = sum(S[z][b]**2 for z in X)
            actual = sum(R[p][b]+S[P[p,b]][b] for p in A[b])
            rem = sum(R[p][b]+S[p][b] for p in X)
            assert abs(2*actual-rem-xsum-ysum)<TOL
            stats["own label identities"]+=1
            rerr = [0.]*4
            for s in X:
                tuples = [(R[p][s],S[P[p,b]][s],D[p][s],L[P[p,b]][s]) for p in A[b]]
                e[b,s] = sum(r*v for r,v,d,l in tuples)
                mass[b,s] = sum(r*r+v*v for r,v,d,l in tuples)
                proper[b,s] = sum((r+v)**2 for r,v,d,l in tuples)
                for i,(l,r) in enumerate([(0,2),(0,3),(1,2),(1,3)]):
                    rerr[i]+=abs(sum(vals[l]*vals[r] for vals in tuples))
                # e = 2*sum on common symbols - bare tail - pairing with head.
                common = sum(R[T[b,z]][s] for z in B[b]&B[s])
                bare = sum(R[p][s] for p in A[b])
                loss = sum(r*l for r,v,d,l in tuples)
                assert abs(e[b,s]-2*common+bare+loss)<TOL
                flips[b,s]=(common,bare,loss)
            for i,err in enumerate(rerr):
                bound = sqrt(k)*n*(opR if i<2 else opS)
                assert err<=bound+TOL
                stats["rank and operator tests"]+=1
        for b,s in product(X,repeat=2):
            angle = sum(R[T[b,z]][s]+R[T[s,z]][b] for z in B[b]&B[s])
            residual = 2*angle-sum(sum(flips[i,j][1:]) for i,j in [(b,s),(s,b)])
            assert abs(e[b,s]+e[s,b]-residual)<TOL
            reverse = sum((R[j][b]-S[P[j,s]][b])**2 for j in A[s])
            assert abs(proper[b,s]-reverse-mass[b,s]+mass[s,b]-2*residual)<TOL
            stats["skew remainders"]+=1
            used = [set() for _ in range(4)]
            for p in A[b]:
                if (b,s,p) not in info:
                    continue
                j,z,u = info[b,s,p]
                for marks,v in zip(used,(j,z,u,p)):
                    assert v not in marks
                    marks.add(v)
                vals = (R[p][b]-S[u][b], S[z][b]-R[j][b],
                        S[u][b]+S[z][s], R[j][b]+R[p][s],
                        -R[p][s]-S[z][s])
                own = R[p][b]+S[z][b]
                assert abs(own-sum(vals))<TOL
                assert own**2<=5*sum(v*v for v in vals)+TOL
                stats["central identities"]+=1
                stats["distinct central labels"]+=int(b!=s)
        for (a,b,c),labels in groups.items():
            assert len(set(labels))==len(labels)
            W = {p:G[p][c]*G[a][P[p,b]] for p in A[b]}
            for r,op,left in [(R,opR,True),(S,opS,False)]:
                sq = sum(sum(r[p if left else P[p,b]][s]*y for p,y in W.items())**2
                         for s in labels)
                assert sq<=op**2*len(W)+TOL
                stats["tip Bessel tests"]+=1
            for sign in (-1,1):
                for s in labels:
                    t = P[a,s]
                    for p in A[b]:
                        i,j = F[p][s],H[P[p,b]][s]
                        base = i if G[p][t]==sign else j
                        assert 2*base==i+j+sign*(i-j)*G[p][t]
                        stats["baseline entries"]+=1
                        stats["failed baseline inclusions"]+=int(base==1 and W[p]==-1)


if __name__=="__main__":
    rng,stats = Random(551),Counter()
    for n,edges in systems():
        check_board(n,edges,stats,rng)
    print(dict(stats))
    assert stats["distinct central labels"] and stats["tip Bessel tests"]

