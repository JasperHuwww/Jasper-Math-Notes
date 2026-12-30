"""Finite bookkeeping for one-mask.md, including the unbounded second test."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems
from check_pivot_transfer import projection


def scalars(counts):
    for i in range(41):
        alpha = Q(i, 40)
        d = 1-alpha
        for j in range(41):
            B = Q(j, 40)
            floor = 1-2*d*B/(d+B) if d+B else 1
            assert floor >= (1-B)/(1+B)
            for l in range(41):
                v = Q(l, 40)
                u = alpha+d*v
                if d*d*(1-v)**2 <= B*d*(1-v*v):
                    assert u >= floor and (1+u)*(1+B) >= 2
                    counts["conditional tuples"] += 1
            if B < Q(1,2):
                assert alpha*(alpha<=B)+d*(d<=B) <= B
                counts["skew pairs"] += 1


def board(n, edges, counts, rng):
    P, T = [{} for _ in range(n)], [{} for _ in range(n)]
    G = set()
    rows = range(n)
    for p,b,z in edges:
        P[b][p],T[b][z] = z,p
        G.add((p,z))
    g = [[2*int((p,c) in G)-1 for c in rows] for p in rows]
    selected = []
    for i,b,t in edges:
        for s in rows:
            if i not in P[s] or t not in T[s]:
                continue
            a,c = T[s][t],P[s][i]
            if a in P[b] or c in T[b] or (a,c) in G or rng.randrange(5)==0:
                continue
            selected.append((a,b,c,i,s,t))
    if not selected:
        return
    m = Counter(rec[:3] for rec in selected)
    S = {s for s in rows if rng.randrange(4)}
    signs = {rec:rng.choice([-1,1]) for rec in selected}
    by_pair = defaultdict(list)
    for rec in selected:
        a,b,c,i,s,t = rec
        by_pair[b,s].append(rec)
        for sigma in (-1,1):
            for p,z in P[b].items():
                if p not in P[s]:
                    continue
                W = g[p][c]*g[a][z]
                X = sigma*g[p][t]
                loss = int(X==1 and W==-1)
                assert X*W == 1+X-W-4*loss
                counts["activation defects"] += loss
                counts["activation records"] += 1
    f = [[(2*int(p in P[s])-1)*int(s in S) for s in rows] for p in rows]
    dec_f,dec_g = decompose(f),decompose(g)
    tol = 1.e-5
    for k in sorted({1,n//2,n-1}):
        D,op = projection(dec_g,k)
        R = [[g[p][v]-D[p][v] for v in rows] for p in rows]
        for (b,s),lst in by_pair.items():
            for side in range(3):
                vs = [rec[(2,0,5)[side]] for rec in lst]
                assert len(set(vs)) == len(vs)
                loss = 0.
                for p,z in P[b].items():
                    if p in P[s]:
                        for rec,v in zip(lst,vs):
                            i0,j0 = (v,z) if side==1 else (p,v)
                            loss += signs[rec]*D[i0][j0]*R[i0][j0]
                assert abs(loss)<=sqrt(k)*op*n+tol
                counts["masked squares"] += 1
        for r in sorted({1,n//2}):
            df,_ = projection(dec_f,r)
            I0 = [[(int(s in S)+df[p][s])/2 for s in rows] for p in rows]
            for threshold in sorted(set(m.values())):
                for mode in range(3):
                    groups = defaultdict(list)
                    for rec in selected:
                        a,b,c,i,s,t = rec
                        if s not in S:
                            continue
                        mult = m[rec[:3]]
                        if (mode<2 and mult>threshold) or (mode==2 and mult<threshold):
                            continue
                        groups[b,c if mode==1 else a].append(rec)
                    sqnorm,err = 0.,0.
                    for (b,v),lst in groups.items():
                        assert len({rec[4] for rec in lst})==len(lst)
                        if mode<2:
                            axis = 2 if mode==0 else 0
                            assert max(Counter(rec[axis] for rec in lst).values())<=threshold
                            factor,rank = threshold,r+1
                        else:
                            assert len({rec[5] for rec in lst})==len(lst)
                            rank_c = len({rec[2] for rec in lst})
                            assert rank_c*threshold<=n
                            factor,rank = 1,(r+1)*rank_c
                        pairing,norm = 0.,0.
                        for rec in lst:
                            a,b,c,i,s,t = rec
                            for p,z in P[b].items():
                                assert abs(g[p][c]*g[a][z]-D[p][c]*D[a][z]
                                           -R[p][c]*g[a][z]-D[p][c]*R[a][z])<tol
                                test = (g[a][z],D[p][c],g[p][c]*g[a][z])[mode]
                                residual = (R[p][c],R[a][z],R[p][t])[mode]
                                x = test*I0[p][s]*signs[rec]
                                norm += x*x
                                pairing += residual*x
                                err += (test*(I0[p][s]-int(p in P[s])))**2
                                counts["telescoping records"] += 1
                        assert abs(pairing)<=op*sqrt(factor*rank*norm)+tol
                        sqnorm += norm
                        counts[("first rank test","weighted second rank test",
                                "large multiplicity test")[mode]] += 1
                    assert sqnorm<=n*n*sum(value**2 for row in I0 for value in row)+tol
                    assert err<=n*n*sum((I0[p][s]-int(p in P[s]))**2
                                        for s in S for p in rows)+tol
                    counts["mean norm bounds"] += 2


if __name__=="__main__":
    rng,counts = Random(556),Counter()
    scalars(counts)
    for n,edges in systems():
        board(n,edges,counts,rng)
        counts["boards"] += 1
    print(dict(counts))

