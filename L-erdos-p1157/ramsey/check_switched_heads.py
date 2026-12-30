"""Audit of the projected 10-to-01 switch and its two squares."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_missing_energy import decompose, systems
from check_pivot_transfer import projection

TOL = 1.e-6


def exact(count):
    for i,j,k in product(range(-8,9),repeat=3):
        v,a,b = Q(i,5),Q(j,5),Q(k,5)
        assert (v-a)**2+(v-b)**2==v*v-2*a*b+(v-a-b)**2
        count["two squares"] += 1
    for i in range(41):
        w = Q(i,40)
        r = w/(2-w)
        assert (1+r)**2*w-2*r*r==2*r
        for j in range(41):
            s = Q(j,40)
            assert (1+s)**2*w-2*s*s<=2*r
            assert (1+s)**2*w-2*s*s+min(s*s,(1-s)**2)/2<=2
            count["scalar bounds"]+=1
    w,lam = Q(1,2),Q(3,8)
    assert ((1+lam)**2*w-2*lam**2+lam**2/6)/2==Q(11,32)
    for K,lam,X1,X2,P,R in product((Q(-2),Q(1,3),Q(3,2)),
            (Q(0),Q(3,8),Q(1)),(-1,1),(-1,1),range(-2,3),range(-2,3)):
        # On 10 the first W is X1. On 01 the second W is -X2.
        W1,W2 = X1,-X2
        e1 = W1*K-lam*W1-(1+lam)*P
        e2 = X2*W2*K+lam*X2*W2-(1+lam)*R
        v,a,b = K-lam,(1+lam)*P*X1,-(1+lam)*R-2*lam
        assert e1*W1==v-a and e2*X2*W2==v-b
        count["mixed sign pairs"]+=1


def board(n,edges,rng,count):
    idx = range(n)
    P = [{} for _ in idx]
    T = [{} for _ in idx]
    cells = set()
    for p,b,z in edges:
        assert (p,z) not in cells and p not in P[b] and z not in T[b]
        P[b][p],T[b][z] = z,p
        cells.add((p,z))
    g = [[2*int((p,z) in cells)-1 for z in idx] for p in idx]
    f = [[2*int(p in P[s])-1 for s in idx] for p in idx]
    h = [[2*int(z in T[s])-1 for s in idx] for z in idx]
    dg,df,dh = map(decompose,(g,f,h))
    for k in sorted({1,n//2,n-1,n}):
        D,E,H = [projection(dec,k)[0] for dec in (dg,df,dh)]
        for b,s in product(idx,repeat=2):
            masks = {(i,j):set() for i,j in product((0,1),repeat=2)}
            for p,z in P[b].items():
                masks[int(p in P[s]),int(z in T[s])].add(p)
            forward = {p:T[b][P[s][p]] for p in masks[1,0] if
                       P[s][p] in T[b] and T[b][P[s][p]] in masks[0,1]}
            back = {v:T[s][P[b][v]] for v in masks[0,1] if
                    P[b][v] in T[s] and T[s][P[b][v]] in masks[1,0]}
            assert {q:p for p,q in forward.items()}==back
            count["paired masks"]+=1
            for i,t in P[b].items():
                if i not in P[s] or t not in T[s]:
                    continue
                a,c = T[s][t],P[s][i]
                if a in P[b] or c in T[b] or (a,c) in cells or not rng.randrange(4):
                    continue
                KC = {p:D[p][c]*g[p][c] for p in P[b]}
                KT = {p:D[p][t]*g[p][t] for p in P[b]}
                # Record the signed flip defect, without assuming
                # that any of these small boards has perfect flips.
                for p,q in forward.items():
                    u = P[s][p]
                    assert P[b][q]==u
                    diff = ((D[p][c]+D[i][u])*g[p][c]-D[i][u]*(g[p][c]+g[i][u])
                          -(D[q][t]+D[i][u])*g[q][t]+D[i][u]*(g[q][t]+g[i][u]))
                    assert abs(KC[p]-KT[q]-diff)<TOL
                    count["paired transfers"]+=1
                    count["sign flip defects"]+=int(g[p][c]!=g[q][t])
                E10,E01 = masks[1,0],masks[0,1]
                for J in [KC,KT]:
                    diff = sum(J[p] for p in E10)-sum(J[p] for p in E01)
                    assert abs(diff-sum(J[p]*((p in P[s])-(z in T[s]))
                                        for p,z in P[b].items()))<TOL
                    count["single masks"]+=1
                cross = sum(f[p][s]*h[z][s]*(KC[p]-KT[p]) for p,z in P[b].items())
                assert abs(cross-(sum(KC.values())-sum(KT.values())
                      -2*sum(KC[p]-KT[p] for p in E10|E01)))<TOL
                for sigma in (-1,1):
                    lam = 3/8
                    lhs = sq = dotCN = dotCU = normC = 0.
                    for p,z in P[b].items():
                        W = g[p][c]*g[a][z]
                        X = sigma*g[p][t]
                        F0,H0 = f[p][s],h[z][s]
                        W0 = F0 if X==1 else H0
                        P0,R0 = (E[p][s]+H[z][s])/2,(E[p][s]-H[z][s])/2
                        N1,N2 = F0*H0*W,-F0*H0*X*W
                        U1,U2 = D[p][c]*g[a][z],sigma*D[p][t]*W
                        assert abs(N1*U1+N2*U2-F0*H0*(KC[p]-KT[p]))<TOL
                        assert F0*H0*W0==(F0+H0-X*(F0-H0))/2
                        dotCN += P0*N1+R0*N2
                        dotCU += P0*U1+R0*U2
                        normC += P0**2+R0**2
                        sq += U1**2+U2**2
                        lhs += ((U1+lam*N1-(1+lam)*P0)**2
                               +(U2+lam*N2-(1+lam)*R0)**2)
                        count["direct sum probes"]+=1
                    expected = (sq+2*lam*cross+2*lam**2*len(P[b])
                               +(1+lam)**2*normC-2*(1+lam)*(dotCU+lam*dotCN))
                    assert abs(lhs-expected)<TOL
                    count["direct sum expansions"]+=1


if __name__=="__main__":
    rng,count = Random(565),Counter()
    exact(count)
    for n,edges in systems():
        board(n,edges,rng,count)
        count["boards"]+=1
    print(dict(count))

