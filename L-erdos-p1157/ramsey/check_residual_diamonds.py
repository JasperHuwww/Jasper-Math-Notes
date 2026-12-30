"""Finite audit of the two residual tests and the common-row switch."""
from collections import Counter
from itertools import product
from random import Random
from math import sqrt

from check_missing_energy import decompose, systems, norm2
from check_pivot_transfer import projection
from check_isolated_arcs import latin_hist
from check_signed_discrepancy import head

TOL = 1.e-6


def check(n, E, rng, stats):
    X = range(n)
    pairs = list(product(X,repeat=2))
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for i,b,t in E:
        assert i not in P[b] and t not in T[b] and g[i][t]<0
        P[b][i],T[b][t],g[i][t]=t,i,1
    f = [[2*int(p in P[s])-1 for s in X] for p in X]
    h = [[2*int(z in T[s])-1 for s in X] for z in X]
    def v(s,i,b):
        return f[i][b]*h[P[s][i]][b]
    def w(s,z,b):
        return v(s,T[s][z],b)
    tri, byab = {}, {}
    mult = Counter()
    for b,s in pairs:
        for i in P[b].keys() & P[s].keys():
            t,c = P[b][i],P[s][i]
            if t not in T[s] or c in T[b]:
                continue
            a = T[s][t]
            if a in P[b] or g[a][c]>0:
                continue
            tri[b,s,i] = (a,t,c)
            assert s not in byab.setdefault((a,b),{})
            byab[a,b][s] = (i,t,c)
            mult[a,b,c] += 1
    Gdec = decompose(g)
    D,op = projection(Gdec,max(1,n//3))
    R = [[g[p][z]-D[p][z] for z in X] for p in X]
    assert abs(norm2(R)-sum(g[p][z]*R[p][z] for p,z in pairs))<TOL
    assert abs(head(R,1)-op**2)<TOL
    J = [[int(abs(R[p][z])>.2) for z in X] for p in X]
    rank = max(n//4,1)
    F,_ = projection(decompose(f),rank)
    H,_ = projection(decompose(h),rank)
    # Mark only the two edges at the central row in the prism estimate.
    S = {s for s in X if rng.random()<.85}
    E0 = [e for e in E if e[1] in S and rng.random()<.85]
    mask = set(E0)
    m0 = Counter((a,b,c) for (b,s,i),(a,t,c) in tri.items()
                 if (i,b,t) in mask and (i,s,c) in mask)
    marked_mass = sum(v*v for v in m0.values())
    N0 = sum(v*v for v in latin_hist(n,E0).values())
    NE = sum(v*v for v in latin_hist(n,E).values())
    wnorm = sum(v*v for v in Counter(b for i,b,t in E0).values())
    assert marked_mass**4<=wnorm**2*N0*NE
    stats['marked_prism_mass'] += marked_mass
    Ap,_ = projection(decompose([[int(s in S and p in P[s]) for s in X]
                                 for p in X]),rank)
    Bp,_ = projection(decompose([[int(s in S and z in T[s]) for s in X]
                                 for z in X]),rank)
    error = cost = total = 0.
    for b in X:
        test = [[0.]*n for _ in X]
        for p,z in P[b].items():
            for s in S:
                test[p][s] = Ap[p][s]*Bp[z][s]
                error += (test[p][s]-int(p in P[s] and z in T[s]))**2
                total += test[p][s]**2
        assert norm2(test)<=head(test,rank**2)+TOL
        stats['cross_rank_checks'] += 1
    for s in S:
        cost += sum((Ap[p][s]-int(p in P[s]))**2 for p in X)
        cost += sum((Bp[z][s]-int(z in T[s]))**2 for z in X)
    assert total<=n**3+TOL and error<=2*n*cost+TOL
    for l in (1,2,3):
        for (a,b),table in byab.items():
            small, V, big, Wf, Wh, Rt, W, Vfull = [
                [[0.]*n for _ in X] for _ in range(8)]
            aerr = merr = smallsum = bigsum1 = bigsum2 = 0.
            for s,(i,t,c) in table.items():
                for p,z in P[b].items():
                    A,B = f[p][s],h[z][s]
                    val = g[p][c]*g[a][z]
                    if mult[a,b,c]<=l:
                        small[p][s] = R[p][c]*g[a][z]
                        V[p][s] = (F[p][s]+H[z][s])/2
                        smallsum += (A==B)*R[p][c]*g[p][c]
                        aerr += 2*(A==B)*(val!=A)*abs(R[p][c])
                        Vfull[p][s] = (A+B)/2
                    if mult[a,b,c]>=l:
                        W[p][s] = val
                        big[p][s] = (A!=B)*g[p][t]
                        Rt[p][s] = R[p][t]
                        Wf[p][s] = F[p][s]*val
                        Wh[p][s] = H[z][s]*val
                        expected = A if A==B else -g[p][t]*A
                        assert A*expected==(A==B)-big[p][s]
                        assert B*expected==(A==B)+big[p][s]
                        merr += (expected!=val)*abs(R[p][t])*2
                        bigsum1 += R[p][t]*(A*val-(A==B)+big[p][s])
                        bigsum2 += R[p][t]*(B*val-(A==B)-big[p][s])
                        stats['mixed_tests'] += 1
            assert abs(sum(small[p][s]*Vfull[p][s] for p,s in pairs)-smallsum)<=aerr+TOL
            assert max(abs(bigsum1),abs(bigsum2))<=merr+TOL
            assert head(small,1)<=l*op**2+TOL and head(Rt,1)<=op**2+TOL
            for A,B,r,t in [(V,small,2*rank,l),
                            (Wf,Rt,rank*(n//l),1),(Wh,Rt,rank*(n//l),1)]:
                assert norm2(A)<=head(A,r)+TOL
                assert abs(sum(A[i][j]*B[i][j] for i,j in pairs))<=sqrt(r*t*norm2(A))*op+TOL
                stats['rank_bounds'] += 1
            assert norm2(W)<=head(W,n//l)+TOL
            assert norm2(big)<=head(big,n)+TOL
    opposite, keys1, keys2 = Counter(), set(), set()
    for b,s in pairs:
        common = P[s].keys() & P[b].keys()
        for i in common:
            if v(s,i,b)!=-v(b,i,s):
                stats['common_row_errors'] += 1
            if (b,s,i) not in tri:
                continue
            a,t,c = tri[b,s,i]
            assert v(s,i,b)<0
            for y in common:
                u = P[s][y]
                if v(s,y,b)<0:
                    if v(b,y,s)<0:
                        continue
                    assert v(b,y,s)>0 and y in P[b]
                    assert abs(R[i][u])<=abs(R[y][c])+abs(R[i][u]+R[y][c])+TOL
                    stats['small_switches'] += 1
                else:
                    p = T[b][u]
                    if p in P[s]:
                        continue
                    assert v(b,p,s)<0 and P[b][p]==u
                    assert abs(R[i][u])<=abs(R[p][t])+abs(R[i][u]+R[p][t])+TOL
                    assert (a,b,s,p) not in keys1
                    keys1.add((a,b,s,p))
                    stats['large_switches'] += 1
                    if (s,b,y) in tri:
                        assert tri[s,b,y]==(p,u,P[b][y])
                        assert v(s,i,b)<0
                        assert (p,s,b,i) not in keys2
                        keys2.add((p,s,b,i))
                        opposite[b,s] += 1
        for i in P[s]:
            rows = [y for y in P[s] if J[i][P[s][y]]]
            cols = [z for z in T[s] if J[i][z]]
            for sign in (-1,1):
                e = sum((2*int(y in P[b])-1)*(v(s,y,b)!=sign) for y in rows)
                assert 2*e==sum(f[y][b]-sign*h[P[s][y]][b] for y in rows)
                e = sum((2*int(z in T[b])-1)*(w(s,z,b)!=sign) for z in cols)
                assert 2*e==sum(h[z][b]-sign*f[T[s][z]][b] for z in cols)
                stats['mask_identities'] += 2
            if i not in common:
                continue
            for z in T[s].keys() & T[b].keys():
                if not J[i][z]:
                    continue
                sign = rng.choice([-1,1])
                assert (w(s,z,b)!=sign)<=((w(b,z,s)!=-sign)+(w(s,z,b)==w(b,z,s)))
                stats['common_symbols'] += 1
    size = Counter((b,s) for b,s,i in tri)
    assert sum(opposite.values())==sum(size[b,s]*size[s,b] for b,s in pairs)
    stats['opposite_pairs'] += sum(opposite.values())
    stats['boards'] += 1


if __name__=='__main__':
    rng = Random(489131)
    stats = Counter()
    for n,E in systems():
        check(n,E,rng,stats)
    print(dict(stats))
