"""Finite audit of the two path directions, masks, costs and projections."""
from collections import Counter, defaultdict
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems, norm2
from check_signed_discrepancy import head

TOL = 1.e-6


def projection(dec, k):
    K, basis, coeff = dec
    X = range(len(K))
    order = sorted(X,key=lambda i:-K[i][i])
    D = [[sum(basis[idx][i]*coeff[idx][j] for idx in order[:k])
          for j in X] for i in X]
    assert abs(norm2(D)-sum(K[i][i] for i in order[:k])) < TOL
    return D, sqrt(max(0.,max((K[i][i] for i in order[k:]),default=0.)))


def audit(n,E,stats,rng):
    X = range(n)
    pairs = list(product(X,repeat=2))
    P,T,Y = [[{} for _ in X] for _ in range(3)]
    for a,s,t in E:
        assert a not in P[s] and t not in T[s] and t not in Y[a]
        P[s][a],T[s][t],Y[a][t] = t,a,s
    f = [[2*int(p in P[s])-1 for s in X] for p in X]
    h = [[2*int(z in T[s])-1 for z in X] for s in X]
    g = [[2*int(z in Y[p])-1 for z in X] for p in X]
    U = [[[f[p][s]*g[p][P[s][a]] if a in P[s] else 0
           for s in X] for p in X] for a in X]
    bias = [[2*sum(row) for row in A] for A in U]
    w = {(a,s):rng.randrange(2) for a,s,t in E}
    triangles = {}
    failed,minus = set(),set()
    mult = Counter()
    for b,s in pairs:
        for r,t in P[b].items():
            if r not in P[s] or t not in T[s]:
                continue
            a,c = T[s][t],P[s][r]
            if a in P[b] or c in T[b] or c in Y[a]:
                continue
            assert (a,b,s) not in triangles
            triangles[a,b,s] = (r,t,c)
            mult[a,b,c] += 1
            for p,z in P[b].items():
                W = g[p][c]*g[a][z]
                ref = f[p][s] if g[p][t] < 0 else h[s][z]
                if ref!=W:
                    failed.add((a,b,s,p))
                    if g[p][t]<0:
                        minus.add((a,b,s,p))
                expected = g[p][t] if f[p][s]==h[s][z] else -1
                assert (W*U[a][p][s]!=expected)==(ref!=W)
                stats['outer_tests'] += 1

    paths = defaultdict(list)
    forward,reverse,seen = Counter(),Counter(),set()
    flips_u = flips_j = wrong = invalid = 0
    recovered = set()
    for a,j,u in E:
        for p,z in P[j].items():
            if u in Y[p]:
                continue
            for s in X:
                if a not in P[s] or u not in T[s]:
                    continue
                x = T[s][u]
                assert (x,z,j,u) not in seen
                seen.add((x,z,j,u))
                paths[a,j].append((p,s,x,z))
                forward[a,p,s] += 1
                reverse[x,z] += 1
                err = U[a][p][s] != g[x][z]
                wrong += err
                # Three possible angle failures of this triangle.
                holes = (x not in P[j],P[s][a] not in T[j],P[s][a] not in Y[x])
                if all(holes):
                    assert triangles[x,j,s]==(a,u,P[s][a])
                    assert err==((x,j,s,p) in minus)
                    if err:
                        recovered.add((x,j,s,p))
                else:
                    invalid += 1
                    assert (f[x][j]==f[a][s] or h[j][P[s][a]]==h[s][u]
                            or g[x][P[s][a]]==g[a][u])
    assert recovered==minus and wrong<=invalid+len(minus)
    # Reverse enumeration uses no forward path data.
    back = set()
    for x,z in pairs:
        exact = alt = marked = dual = du = dj = expansion = 0
        for u,s in Y[x].items():
            for j in X:
                if u not in T[j] or z not in T[j]:
                    continue
                a,p = T[j][u],T[j][z]
                first,second = (a in P[s]),(u not in Y[p])
                if first and second:
                    back.add((x,z,j,u))
                exact += first*second
                alt += (x not in P[j])*second
                du += (first==(x in P[j]))*second
                mark = w.get((a,s),0)
                marked += mark*second
                dual += mark*(z in Y[a])
                dj += mark*(second!=(z in Y[a]))
                expansion += mark*(1+h[j][z]+g[a][z]+h[j][z]*g[a][z])
        assert reverse[x,z]==exact and abs(exact-alt)<=du
        assert abs(marked-dual)<=dj and 4*dual==expansion
        flips_u += du
        flips_j += dj
        stats['reverse_cells'] += 1
    assert back==seen
    stats.update(boards=1,paths=len(seen),invalid=invalid,bad_signs=wrong,
                 failed_minus=len(minus),angle_u=flips_u,marked_angle_j=flips_j)

    for l in sorted(set([1,2,3,n])):
        k = n//l
        budget = sqrt(head(g,k))
        for b in X:
            P0 = rec = mapped = errors = rem = term = mass = agree = mixed = 0
            dcost = dsum = 0
            for a in X:
                C = [[0]*n for _ in X]
                for s in X:
                    if (a,b,s) not in triangles:
                        continue
                    r,t,c = triangles[a,b,s]
                    if mult[a,b,c] < l:
                        continue
                    dsum += n-2*sum(f[p][s]*h[s][z] for p,z in P[b].items())
                    dcost += abs(2*len(P[b])-n)
                    for p,z in P[b].items():
                        C[p][s] = g[p][c]*g[a][z]
                        mass += 1
                        if f[p][s]==h[s][z]:
                            agree += g[p][t]
                        else:
                            mixed += 1
                        errors += ((a,b,s,p) in failed)
                        val = C[p][s]*U[a][p][s]
                        P0 += val
                        term += val*bias[a][p]
                        rem += abs(16*forward[a,p,s]-n+bias[a][p])
                if not any(map(any,C)):
                    continue
                assert abs(norm2(C)-head(C,k))<TOL
                for j in X:
                    block = paths[a,j]
                    tmp = sum(C[p][s]*g[x][z] for p,s,x,z in block)
                    val = sum(C[p][s]*U[a][p][s] for p,s,x,z in block)
                    masked = sum(C[p][s]**2 for p,s,x,z in block)
                    assert abs(tmp)<=sqrt(masked)*budget+TOL
                    mapped += tmp
                    rec += val
                    stats['rank_blocks'] += 1
            assert abs(4*mixed-dsum)<=dcost
            assert abs(P0-agree+mixed)<=2*errors
            assert abs(n*P0-term-16*rec)<=rem
            assert abs(rec-mapped)<=2*(len(minus)+invalid)
            assert abs(mapped)<=n**3*budget+TOL
            stats['cost_checks'] += 1
    Gdec = decompose(g)
    Udec = [decompose(A) for A in U]
    for k in sorted(set([1,2,n//2,n])):
        D,resid = projection(Gdec,k)
        proj = [projection(A,k) for A in Udec]
        for (a,j),block in paths.items():
            if not block:
                continue
            V,other = proj[a]
            diff2 = delta = norm_g = norm_u = change_g = change_u = 0.
            for p,s,x,z in block:
                v,d = V[p][s],D[x][z]
                diff2 += (v-d)**2
                delta += (v-d)*(U[a][p][s]-g[x][z])
                weight = w[a,s]
                norm_g += weight*d*d
                norm_u += weight*v*v
                change_g += weight*d*(d-g[x][z])
                change_u += weight*v*(v-U[a][p][s])
            assert abs(diff2-delta)<=sqrt(2*k*diff2)*(resid+other)+TOL
            assert abs(change_g)<=sqrt(k*norm_g)*resid+TOL
            assert abs(change_u)<=sqrt(k*norm_u)*other+TOL
            stats['projection_blocks'] += 1
        for a,b in pairs:
            R = [0.,0.]
            for c in X:
                R[0] += sum((g[p][c]-D[p][c])*g[a][z] for p,z in P[b].items())**2
                R[1] += sum(D[p][a]*(g[c][z]-D[c][z]) for p,z in P[b].items())**2
            assert max(R)<=n*resid**2+TOL
            stats['two_tail_bounds'] += 2


if __name__=='__main__':
    rng = Random(158627)
    stats = Counter()
    for n,E in systems():
        audit(n,E,stats,rng)
    print(dict(stats))
