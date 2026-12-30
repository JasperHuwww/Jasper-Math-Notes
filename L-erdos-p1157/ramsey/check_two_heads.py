"""Finite audit of the band subtraction and the two tip tests."""
from collections import Counter, defaultdict
from math import ceil, sqrt
from random import Random

from check_missing_energy import decompose, systems, norm2
from check_pivot_transfer import projection

TOL = 1.e-5


def audit(n,edges,rng,counts):
    Z = range(n)
    P,T = [{} for _ in Z],[{} for _ in Z]
    cells = set()
    for p,b,z in edges:
        P[b][p],T[b][z] = z,p
        cells.add((p,z))
    f = [[2*int(p in P[s])-1 for s in Z] for p in Z]
    h = [[2*int(z in T[s])-1 for s in Z] for z in Z]
    g = [[2*int((p,z) in cells)-1 for z in Z] for p in Z]
    df,dh,dg = map(decompose,(f,h,g))
    gh = [projection(dg,k) for k in range(n+1)]
    triangles = []
    for i,b,t in edges:
        for s in Z:
            if i not in P[s] or t not in T[s]:
                continue
            c,a = P[s][i],T[s][t]
            if ((a,c) not in cells and a not in P[b] and c not in T[b]
                and rng.randrange(5)):
                triangles.append((a,b,c,i,s,t))
    mult = Counter(rec[:3] for rec in triangles)
    chosen = [rec for rec in triangles if rng.randrange(4)]
    for lo,hi in [(0,1),(0,n//2),(1,n//2),(n//2,n-1)]:
        if hi<=lo:
            continue
        F0,F1 = projection(df,lo)[0],projection(df,hi)[0]
        H0,H1 = projection(dh,lo)[0],projection(dh,hi)[0]
        D = [[F1[p][s]-F0[p][s] for s in Z] for p in Z]
        L = [[H1[z][s]-H0[z][s] for s in Z] for z in Z]
        for b in Z:
            own = sum(D[p][b]+L[z][b] for p,z in P[b].items())
            linear = sum(D[p][b]+L[p][b] for p in Z)
            squares = sum(D[p][b]**2+L[p][b]**2 for p in Z)
            assert abs(2*own-linear-squares)<TOL
            counts["band own means"] += 1
            for s in Z:
                tail0,tail1,band,cross = 0.,0.,0.,0.
                for p,z in P[b].items():
                    r,v = f[p][s]-F1[p][s],h[z][s]-H1[z][s]
                    tail0 += (f[p][s]-F0[p][s])*(h[z][s]-H0[z][s])
                    tail1 += r*v
                    band += D[p][s]*L[z][s]
                    cross += r*L[z][s]+v*D[p][s]
                    if p in P[s] and z in T[s]:
                        j,u = T[s][z],P[s][p]
                        terms = [D[p][b]-L[u][b],L[z][b]-D[j][b],
                                 L[u][b]+L[z][s],D[j][b]+D[p][s],
                                 -D[p][s]-L[z][s]]
                        assert abs(D[p][b]+L[z][b]-sum(terms))<TOL
                        counts["band central identities"] += 1
                assert abs(tail0-tail1-band-cross)<TOL
                counts["band product differences"] += 1
        if lo:
            continue
        k = hi
        for threshold in sorted(set(mult.values())):
            for large in [False,True]:
                blocks = defaultdict(list)
                used = Counter()
                for a,b,c,i,s,t in chosen:
                    m = mult[a,b,c]
                    if (large and m>=threshold) or (not large and m<=threshold):
                        blocks[a,b].append((s,t,c))
                        used[b,c] += 1
                assert max(used.values(),default=0)<=n
                large_rank = min(n,ceil(k*n/threshold))
                small_rank = min(n,k*threshold)
                head,op = gh[small_rank]
                head_norm = norm2(head)
                total_head = 0.
                for (a,b),cols in blocks.items():
                    assert len(cols)==len({s for s,t,c in cols})==len({t for s,t,c in cols})
                    counts["column groups"] += 1
                    if large:
                        assert len({c for s,t,c in cols})*threshold<=n
                    else:
                        assert max(Counter(c for s,t,c in cols).values())<=threshold
                        total_head += sum(head[p][c]**2 for p in P[b] for s,t,c in cols)
                    for symbol in [False,True]:
                        pair,norm = 0.,0.
                        for s,t,c in cols:
                            for p,z in P[b].items():
                                W = g[p][c]*g[a][z]
                                H = H1[z][s] if symbol else F1[p][s]
                                test = W*H if large else H*g[a][z]
                                target = g[p][t] if large else (g[p][c]-head[p][c])
                                norm += test**2
                                pair += target*test
                                X = g[p][t]
                                W0 = f[p][s] if X==1 else h[z][s]
                                assert 2*X*W0==f[p][s]-h[z][s]+X*(f[p][s]+h[z][s])
                                counts["reflected signs"] += 1
                        if large:
                            assert abs(pair)<=sqrt(norm*norm2(gh[large_rank][0]))+TOL
                            counts["high projected tests"] += 1
                        else:
                            assert abs(pair)<=sqrt(k*threshold*norm)*op+TOL
                            counts["low repeated tests"] += 1
                if not large:
                    assert total_head<=n*n*head_norm+TOL
                    counts["summed leading norms"] += 1


if __name__=="__main__":
    rng,counts = Random(559),Counter()
    for n,edges in systems():
        audit(n,edges,rng,counts)
        counts["boards"] += 1
    print(dict(counts))

