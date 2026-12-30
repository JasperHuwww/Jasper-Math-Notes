"""Numerical finite remainders for two-way-switch.md and exact scalar tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems
from check_pivot_transfer import projection

TOL = 1.e-6


def exact(count):
    def gain(x,y):
        w = (x+y)/2
        return w if w==1 else w+(x-y)**2/(16*(1-w))
    grid = [Q(i,20) for i in range(21)]
    for x,y in product(grid,repeat=2):
        w,d = (x+y)/2,(x-y)/4
        lam = d/(1-w) if w!=1 else Q(0)
        assert abs(lam)<=Q(1,2)
        assert w<=gain(x,y)==w+2*lam*d-lam**2*(1-w)<=1
        assert gain(x,y)<=gain(min(1,x+Q(1,20)),y)
        assert gain(x,y)<=gain(x,min(1,y+Q(1,20)))
        count["exact gains"]+=1
        for a in grid:
            t = a-Q(1,2)
            assert gain(x,y)>=w+2*t*d-t*t*(1-w)
            count["affine checks"]+=1
    for u,v in product(grid,repeat=2):
        if not v<u:
            continue
        rho = Q(3,8)
        q = rho*rho*(u-v)**2/(32*(1-v*v))
        assert (rho*(u*u-u*v))**2 == 32*u*u*(1-v*v)*q
        count["score coefficients"]+=1


def board(n,edges,count,rng):
    idx = range(n)
    P = [{} for _ in idx]
    T = [{} for _ in idx]
    cells = set()
    for p,b,z in edges:
        assert (p,z) not in cells and p not in P[b] and z not in T[b]
        P[b][p],T[b][z] = z,p
        cells.add((p,z))
    g = [[2*int((p,c) in cells)-1 for c in idx] for p in idx]
    f = [[2*int(p in P[s])-1 for s in idx] for p in idx]
    h = [[2*int(z in T[s])-1 for s in idx] for z in idx]
    df,dh,dg = map(decompose,(f,h,g))
    for k in sorted({1,n//2,n-1,n}):
        D,H = [projection(dec,k)[0] for dec in (df,dh)]
        l = rng.randint(k,n)
        G,op = projection(dg,l)
        rows = [sum((g[p][z]-G[p][z])**2 for z in idx) for p in idx]
        cols = [sum((g[p][z]-G[p][z])**2 for p in idx) for z in idx]
        assert max(rows+cols)<=n+TOL
        for b,s in product(idx,repeat=2):
            on = P[b]
            selected = []
            for i,t in on.items():
                if i not in P[s] or t not in T[s]:
                    continue
                a,c = T[s][t],P[s][i]
                if a in on or c in T[b] or (a,c) in cells or not rng.randrange(4):
                    continue
                selected.append((a,c,i,t))
            if not selected:
                continue
            assert all(len(set(col))==len(selected) for col in zip(*selected))
            tag = {p:(int(p in P[s]),int(z in T[s])) for p,z in on.items()}
            pi = {}
            for p in on:
                if tag[p]!=(1,0) or P[s][p] not in T[b]:
                    continue
                j = T[b][P[s][p]]
                if tag[j]==(0,1):
                    assert p not in pi and j not in pi
                    pi[p],pi[j] = j,p
            V = {p:(f[p][s]+h[z][s])/2 for p,z in on.items()}
            Z = {p:(f[p][s]-h[z][s])/2 for p,z in on.items()}
            L = {p:(D[p][s]+H[z][s])/2 for p,z in on.items()}
            R = {p:(D[p][s]-H[z][s])/2 for p,z in on.items()}
            lam = rng.choice([-.5,0.,.125,.5])
            M = rng.choice([.25,.75,2.])
            trunc = lambda x:x if abs(x)<=M else 0.
            LM = {p:trunc(L[p]) for p in on}
            RM = {p:trunc(R[p]+lam*L[p]) for p in on}
            u1 = u2 = diff = 0.
            weights = {p:rng.uniform(-1,1) if tag[p]==(0,1) else 0 for p in on}
            rem1,rem2 = Counter(),Counter()
            for a,c,i,t in selected:
                W = {p:g[p][c]*g[a][z] for p,z in on.items()}
                Kc = {p:G[p][c]*g[p][c] for p in on}
                Ka = {p:G[a][z]*g[a][z] for p,z in on.items()}
                Kt = {p:G[p][t]*g[p][t] for p in on}
                K = {p:Ka[p] if tag[p]==(0,1) else Kc[p] for p in on}
                for p,z in on.items():
                    diff += weights[p]*W[p]*(Kc[p]-Ka[p])
                    u1 += weights[p]*G[p][c]*(g[a][z]-G[a][z])
                    u2 += weights[p]*G[a][z]*(g[p][c]-G[p][c])
                    rem1[p] += (1-K[p])**2
                    rem2[p] += (1-Kt[p])**2
                    if tag[p]==(0,1) and p in pi:
                        j = pi[p]
                        assert z==P[s][j]
                        error = (G[a][z]+G[j][t])*g[a][z]-G[j][t]*(g[a][z]+g[j][t])
                        assert abs(K[p]-Kt[j]-error)<TOL
                        count["reverse transfers"]+=1
                        count["reverse sign defects"]+=int(g[a][z]==g[j][t])
                for sigma in (-1,1):
                    X = {p:sigma*g[p][t] for p in on}
                    W0 = {p:V[p]+X[p]*Z[p] for p in on}
                    lhs = rhs = discarded = flip = cross = norm = upper = 0.
                    for p in on:
                        low = LM[p]*W0[p]
                        high = RM[p]*X[p]*W0[p]
                        lhs += low*K[p]+high*Kt[p]
                        if V[p]:
                            rhs += low*Kc[p]
                            discarded += RM[p]*V[p]*sigma*G[p][t]
                            norm += low**2
                            upper += L[p]**2
                        elif p in pi:
                            j = pi[p]
                            coeff = LM[j]*X[j]*Z[j]+RM[p]*Z[p]
                            rhs += coeff*Kt[p]
                            flip += low*(K[p]-Kt[j])
                            cross += 2*LM[j]*X[j]*Z[j]*RM[p]*Z[p]
                            norm += coeff**2
                            upper += L[p]**2+(R[p]+lam*L[p])**2
                        else:
                            discarded += low*K[p]+high*Kt[p]
                            count["unpaired probes"]+=1
                        left = (L[p]+X[p]*R[p])*W0[p]
                        residual = L[p]*(1-K[p])+X[p]*R[p]*(1-Kt[p])
                        right = (L[p]*K[p]+R[p]*X[p]*Kt[p])*W0[p]
                        right += (W0[p]-W[p])*residual+W[p]*residual
                        assert abs(left-right)<TOL
                        assert (R[p]+lam*L[p])**2*(V[p]**2) >= (
                             2*lam*(R[p]+lam*L[p])*V[p]-lam**2*V[p]**2-TOL)
                        count["score expansions"]+=1
                    assert abs(lhs-rhs-discarded-flip)<TOL
                    assert norm<=upper+cross+TOL
                    count["paired expansions"]+=1
            assert abs(diff-u1+u2)<TOL
            assert max(abs(u1),abs(u2))<=sqrt(l)*op*n*n+TOL
            count["masked rank rectangles"]+=1
            for p,z in on.items():
                assert rem1[p]<=(cols[z] if tag[p]==(0,1) else rows[p])+TOL
                assert rem2[p]<=rows[p]+TOL
                count["residual pairs"]+=1


if __name__=="__main__":
    rng,count = Random(567),Counter()
    exact(count)
    for n,edges in systems():
        board(n,edges,count,rng)
        count["boards"]+=1
    print(dict(count))

