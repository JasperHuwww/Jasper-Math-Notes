"""High-multiplicity masks, product pairings and retained exceptional terms."""
from collections import Counter, defaultdict
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import dot, norm2, systems
from check_signed_discrepancy import head

TOL = 1.e-6


def check(n, E, stats, rng):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for i,b,t in E:
        assert i not in P[b] and t not in T[b] and g[i][t]<0
        P[b][i],T[b][t],g[i][t] = t,i,1
    tri = defaultdict(list)
    for b,s in product(X,repeat=2):
        for r,t in P[b].items():
            if r in P[s] and t in T[s]:
                c,a = P[s][r],T[s][t]
                if a not in P[b] and c not in T[b] and g[a][c] == -1:
                    tri[a,b,c].append((s,r,t))
    for root, choices in tri.items():
        assert all(len(set(col))==len(col) for col in zip(*choices))
    for S in (set(X), {s for s in X if rng.random()<.65}):
        f = [[2*int(p in P[s])-1 for s in X] for p in X]
        h = [[2*int(z in T[s])-1 for s in X] for z in X]
        U = [[[f[p][s]*g[p][P[s][a]] if a in P[s] and s in S else 0
               for s in X] for p in X] for a in X]
        V = [[[h[z][s]*g[T[s][c]][z] if c in T[s] and s in S else 0
               for s in X] for z in X] for c in X]
        for threshold in range(max(map(len,tri.values()),default=0)):
            dim = n//(threshold+1)
            Z = defaultdict(lambda: [[0]*n for _ in X])
            Zp = defaultdict(lambda: [[0]*n for _ in X])
            Xsum = Zsum = 0
            few = 0
            for (a,b,c),lst in tri.items():
                if b not in S or len(lst)<=threshold:
                    continue
                chosen = [record for record in lst if record[0] in S]
                if len(chosen)<len(lst):
                    stats['thinned_roots'] += 1
                if len(chosen)<=sqrt(threshold+1):
                    few += len(chosen)
                for s,r,t in chosen:
                    for p,z in P[b].items():
                        if g[p][c]==g[a][z]:
                            continue
                        assert not Z[a,b][p][s] and not Zp[c,b][z][s]
                        Z[a,b][p][s] = Zp[c,b][z][s] = 1
                        A,B = U[a][p][s],V[c][z][s]
                        Xsum += A
                        Zsum += B
                        x,y = g[p][t],g[r][z]
                        i,j = int(p in P[s]),int(z in T[s])
                        for sig in (-1,1):
                            charge = i*(x==sig)+j*(y==sig)
                            assert -sig*(A+B)==2*(i+j)-4*charge+sig*(x+y)
                            stats['paired_signs'] += 1
                            if threshold:
                                stats['repeated_signs'] += 1
            assert few<=n**3/sqrt(threshold+1)+TOL
            for matrices, signs, total in [(Z,U,Xsum),(Zp,V,Zsum)]:
                direct = 0
                for (u,b),mask in matrices.items():
                    labels = set(zip(*mask))-{(0,)*n}
                    assert len(labels)<=dim
                    raw = sum(dot(a,v) for a,v in zip(mask,signs[u]))
                    assert raw**2 <= norm2(mask)*head(signs[u],dim)+TOL
                    direct += raw
                    stats['projection_checks'] += 1
                assert direct==total
                assert (total/n**4)**2 <= sum(head(M,dim) for M in signs)/n**3 + TOL
                stats['global_bounds'] += 1
    stats['boards'] += 1


if __name__ == '__main__':
    stats = Counter()
    rng = Random(55541)
    for n,E in systems():
        check(n,E,stats,rng)
    print(dict(stats))
