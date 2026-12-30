"""Finite accounting checks for the two-column overlap argument."""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import decompose, transpose, dot, norm2, systems

rng = Random(1157206)
tol = 3.e-6
counts = Counter()


def gram(B):
    return [[dot(u,v)/len(u) for v in B] for u in B]


def audit(n, edges):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for x,b,t in edges:
        P[b][x],T[b][t],g[x][t] = t,x,1
    K, R, C = decompose(g)
    order = sorted(X,key=lambda i:-K[i][i])
    k = rng.randrange(1,n)
    idx = [i for i in order[:k] if K[i][i] > 1.e-8]
    D = [[sum(R[i][p]*C[i][z] for i in idx) for z in X] for p in X]
    J = [[D[p][z]*g[p][z] for z in X] for p in X]
    Jt = transpose(J)
    GX, GZ = gram(J), gram(Jt)
    K2, R2, C2 = decompose(J)
    order2 = sorted(X,key=lambda i:-K2[i][i])
    # Truncate on both axes at one and the same index.
    j = rng.randrange(1,n)
    err = sum((K2[i][i]/n**2)**2 for i in order2[j:])
    assert err <= 1/(j+1)+tol
    embed_x = [[sqrt(max(0,K2[i][i])/n)*R2[i][r] for i in order2[:j]] for r in X]
    embed_z = [[C2[i][z]/sqrt(n) for i in order2[:j]] for z in X]
    for vec, GG in [(embed_x,GX),(embed_z,GZ)]:
        assert max(dot(x,x) for x in vec)<=1+tol
        assert abs(sum((GG[r][p]-dot(vec[r],vec[p]))**2
                       for r,p in product(X,repeat=2))/n**2-err)<tol
        counts['matched_ranks'] += 1
    for s in X:
        for r,p in product(P[s],repeat=2):
            c,t=P[s][r],P[s][p]
            gx=2*sum(J[r][z]*J[p][z] for z in T[s])/n
            gz=2*sum(J[v][c]*J[v][t] for v in P[s])/n
            e=2*sum(abs(J[r][P[s][v]]-J[v][c])*abs(J[p][P[s][v]])+
                    abs(J[p][P[s][v]]-J[v][t])*abs(J[v][c]) for v in P[s])/n
            assert abs(GX[r][p]-GZ[c][t]) <= abs(GX[r][p]-gx)+e+abs(GZ[c][t]-gz)+tol
            x,y=embed_x[r],embed_z[c]
            u,v=embed_x[p],embed_z[t]
            d=lambda w,z:sqrt(sum((a-b)**2 for a,b in zip(w,z)))
            assert abs(dot(x,x)-dot(y,y)) <= d(x,u)+d(y,v)+abs(dot(x,u)-dot(y,v))+tol
            counts['gram_pairs'] += 1
    # All triangles with three missing outer pairs.
    keys, src = set(),set()
    totalprod = snorm = 0.
    for b in X:
        W = [[0.]*n for _ in X]
        for s in X:
            for r in P[b].keys() & P[s].keys():
                t,c=P[b][r],P[s][r]
                if t not in T[s] or c in T[b]:
                    continue
                a=T[s][t]
                if a in P[b] or g[a][c]==1:
                    continue
                assert (b,c,t) not in keys and (a,b,s) not in src
                keys.add((b,c,t))
                src.add((a,b,s))
                counts['triangles'] += 1
                coeff = rng.choice((-1,0,1))
                for p,z in P[b].items():
                    totalprod += (D[p][c]*D[p][t])**2
                    W[p][s] += coeff*D[p][c]*D[p][t]*g[a][z]/n
                    f,h=2*(p in P[s])-1,2*(z in T[s])-1
                    if f != h:
                        sigma=g[p][c]*g[a][z]*f*g[p][t]
                        assert abs(J[p][c]*J[p][t]-sigma*f*D[p][c]*D[p][t]*g[a][z]) < tol
                        counts['mixed'] += 1
                masked=sum(J[p][c]*J[p][t] for p in P[b])/n
                bias=sum((2*(p in P[b])-1)*J[p][c]*J[p][t] for p in X)/n
                assert abs(2*masked-GZ[c][t]-bias)<tol
        snorm+=norm2(W)
        K3, _, _ = decompose(W)
        counts['blocks'] += 1
        counts['nuclear_sum'] += sum(sqrt(max(0,K3[i][i])) for i in X)/(n*n*k)
    assert totalprod <= n**4+tol
    assert snorm <= totalprod/n+tol
    assert counts['nuclear_sum'] <= 1+tol
    del counts['nuclear_sum']
    counts['boards'] += 1


if __name__ == '__main__':
    for n,edges in systems():
        audit(n, edges)
    print(dict(counts))
