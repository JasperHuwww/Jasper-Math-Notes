"""Scalar certificates and finite identities for symmetric-head-charge.md."""
from collections import Counter
from fractions import Fraction as Q
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems
from check_pivot_transfer import projection

TOL = 1.e-8


def scalar(count):
    d, w = Q('.25001'), Q(1,2)
    assert 8*d > (1+d)**3 and 8*d > 2
    for row in [('.04','.2','.195','.2','.055'),
                ('.05','.25','.235','.2237','.015'),
                ('.054','.25','.24995','.2324','.00005')]:
        b,z,u,L,retained = map(Q,row)
        assert L**2 >= b and 0 < 2*u < w
        a = u*(1-b)/b
        x = (1-z)**2+z**2*(1-w)/u
        y = 2*(1-u)+z**2*(1+L)**2/(4*u)
        assert a > x+y and (a-x-y)**2 > 4*x*y
        assert d < w-u < 1-d and w-u-Q(1,4) == retained
        count["rational certificates"] += 1
    for i in range(41):
        b = Q(i,40)
        for j in range(i+1):
            q = Q(j,40)
            assert q*(1-q)+(b-q) == b-q*q
            assert b*(1-q)**2-(b-q*q)*(1-b) == (b-q)**2
            count["ratio comparisons"] += 1


def board(n,edges,count,rng):
    idx = range(n)
    P = [{} for _ in idx]
    T = [{} for _ in idx]
    cells = set()
    for p,b,z in edges:
        assert (p,z) not in cells and p not in P[b] and z not in T[b]
        P[b][p],T[b][z] = z,p
        cells.add((p,z))
    f = [[2*int(p in P[s])-1 for s in idx] for p in idx]
    h = [[2*int(z in T[s])-1 for s in idx] for z in idx]
    g = [[2*int((p,c) in cells)-1 for c in idx] for p in idx]
    df,dh,dg = map(decompose,(f,h,g))
    for k in sorted({1,n//2,n-1,n}):
        F,H = [projection(dec,k)[0] for dec in (df,dh)]
        l = rng.randint(k,n)
        G = projection(dg,l)[0]
        for i,b,t in edges:
            on = list(P[b].items())
            avg = lambda v:sum(v)/len(on)
            dot = lambda v,w:avg(x*y for x,y in zip(v,w))
            for s in idx:
                if i not in P[s] or t not in T[s] or not rng.randrange(4):
                    continue
                a,c = T[s][t],P[s][i]
                if a in P[b] or c in T[b] or (a,c) in cells:
                    continue
                xi = [g[p][c] for p,z in on]
                eta = [g[a][z] for p,z in on]
                U = [G[p][c] for p,z in on]
                D = [G[a][z] for p,z in on]
                W = [x*y for x,y in zip(xi,eta)]
                Y = [(u*y+d*x)/2 for x,y,u,d in zip(xi,eta,U,D)]
                V = [(f[p][s]+h[z][s])/2 for p,z in on]
                A = [(F[p][s]+H[z][s])/2 for p,z in on]
                WY = [w*y for w,y in zip(W,Y)]
                sq = (dot(U,U)+dot(D,D))/2
                assert dot(Y,Y) <= sq+TOL
                assert abs(avg(WY)-(dot(U,xi)+dot(D,eta))/2) < TOL
                # Keep all finite head residuals including the double replacement.
                dx,dy = [x-u for x,u in zip(xi,U)],[y-d for y,d in zip(eta,D)]
                assert abs(avg(W)-dot(U,D)-dot(dx,eta)-dot(U,dy)) < TOL
                residual = [(x*y0+y*x0)/2 for x,y,x0,y0 in zip(xi,eta,dx,dy)]
                assert abs(dot(A,W)-dot(A,Y)-dot(A,residual)) < TOL
                count["outer comparisons"] += 1
                neg = [j for j,w in enumerate(W) if w == -1]
                nz = len(neg)/len(on)
                first,second = avg(Y[j] for j in neg),avg(Y[j]**2 for j in neg)
                assert abs(first-(avg(Y)-avg(WY))/2) < TOL
                assert abs(second-avg((U[j]-D[j])**2/4 for j in neg)) < TOL
                assert second <= (sq-dot(U,D))/2+TOL
                defect = 2*avg(abs(Y[j]) for j in neg if V[j]==1)
                ell = dot(V,Y)
                assert abs(ell-dot(V,WY)-2*avg(V[j]*Y[j] for j in neg)) < TOL
                assert ell <= dot(V,WY)-first+sqrt(nz*second)+defect+TOL
                count["negative tests"] += 1
                count["negative probes"] += len(neg)
                count["forced sign defects"] += sum(V[j]==1 for j in neg)
                for z in (0.,.2,.25,1.):
                    C = [p-z*v for p,v in zip(A,V)]
                    varY = dot(Y,Y)-avg(Y)**2
                    assert abs(dot(C,C)-(dot(A,A)-2*z*dot(V,A)+z*z*dot(V,V))) < TOL
                    assert (dot(A,W)-dot(A,residual)-z*ell-avg(C)*avg(Y))**2 <= (
                        dot(C,C)*varY+TOL)
                    count["centered tests"] += 1


if __name__=="__main__":
    rng,count = Random(566),Counter()
    scalar(count)
    for n,edges in systems():
        board(n,edges,count,rng)
        count["boards"] += 1
    print(dict(count))

