"""Count shared labels and occupied-centre tests independently on finite boards."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_missing_energy import systems


def check(n, E, rng, stats):
    E = set(E)
    P = [dict() for _ in range(n)]
    T = [dict() for _ in range(n)]
    g = [[-1]*n for _ in range(n)]
    for i,b,t in E:
        assert i not in P[b] and t not in T[b] and g[i][t]<0
        P[b][i],T[b][t],g[i][t] = t,i,1
    tri = [defaultdict(dict) for _ in range(n)]
    for b,s in product(range(n),repeat=2):
        for i,t in P[b].items():
            if i in P[s] and t in T[s]:
                c,a = P[s][i],T[s][t]
                if a not in P[b] and c not in T[b] and g[a][c] == -1:
                    tri[b][a,c][s] = t
    for b,R in enumerate(tri):
        for (a,c),L in R.items():
            assert len(set(L.values())) == len(L)
            for (p,d),J in R.items():
                for s in L.keys() & J.keys():
                    t,u = L[s],J[s]
                    i,r = T[b][t],T[b][u]
                    flips = [g[a][d]*g[r][t],g[r][t]*g[i][u],g[i][u]*g[p][c]]
                    assert (g[a][d]==g[p][c]) == (flips.count(1)%2==1)
                    stats['label_pairs'] += 1
                    stats['label_errors'] += int(g[a][d]==g[p][c])
    for j,R in enumerate(tri):
        for (a,v),L in R.items():
            for i,l in product(L,repeat=2):
                t,u = L[i],L[l]
                x,p = T[j][t],T[j][u]
                if g[p][t]>0 or p not in P[i]:
                    continue
                w = P[i][p]
                assert g[p][v]==1
                stats['diagonal_pairs'] += 1
                stats['diagonal_errors'] += int(g[x][w]>0)
                for k in range(n):
                    if not (t in T[k] and u in T[k] and p in P[k]):
                        continue
                    if (a in P[k]) != (v in T[k]):
                        stats['excluded_mask'] += 1
                        continue
                    y = P[k][p]
                    r,q = T[k][t],T[k][u]
                    missing_error = g[r][w]==g[a][y]
                    occupied_error = g[q][v]==g[a][y]
                    assert (g[q][v]!=g[r][w]) == (missing_error!=occupied_error)
                    if occupied_error:
                        if k==l or ((a in P[k])==(q in P[l])):
                            stats['orientation_errors'] += 1
                        else:
                            # Order the two arms as in the proof of (12).
                            A,B,I,J,C,H = ((a,q,l,k,v,y) if a in P[k]
                                           else (q,a,k,l,y,v))
                            z = P[J][A]
                            if ((C in T[J])==(H in T[I]) or g[p][z]==g[A][H]
                                    or z in T[I] or g[B][z]>0):
                                stats['other_angle_errors'] += 1
                            else:
                                assert C in T[J] and g[p][z]!=g[B][C] and g[p][u]==1
                                if g[A][C]==1:
                                    stats['extra_angle_errors'] += 1
                                else:
                                    stats['negative_baseline'] += 1
                    stats['masked_tests'] += 1
    for D in (E,{e for e in sorted(E) if rng.random()<.65}):
        total = Counter()
        sampled = Counter()
        for b,R in enumerate(tri):
            for (a,c),L in R.items():
                for (p,d),J in R.items():
                    S1 = {s for s,t in L.items() if (a,s,t) in D}
                    S2 = {j for j,t in J.items() if (p,j,t) in D}
                    A = len(S1 & S2)
                    B = len({L[s] for s in S1} & {J[s] for s in S2})
                    assert sum((n*(s in S1)-len(S1))*(n*(s in S2)-len(S2))
                               for s in range(n)) == n*(n*A-len(S1)*len(S2))
                    stats['gram_entries'] += 1
                    k = g[a][d],g[p][c]
                    total[k] += B
                    sampled[k] += B*len(L.keys() & J.keys())
        raw,loss,by_label = Counter(),Counter(),Counter()
        for i,b,t in E:
            arms = [s for s in range(n) if i in P[s] and t in T[s]
                    and (T[s][t],s,t) in D]
            diff = 0
            singles = 0
            for s,j in product(arms,repeat=2):
                a,p,c,d = T[s][t],T[j][t],P[s][i],P[j][i]
                k = g[a][d],g[p][c]
                raw[k] += 1
                diff += int(k==(1,1))-int(k==(-1,-1))
                singles += sum(k)
                if (a in P[b] or c in T[b] or g[a][c]>0
                        or p in P[b] or d in T[b] or g[p][d]>0):
                    loss[k] += 1
                    continue
                for label in range(n):
                    if (label in tri[b][a,c] and label in tri[b][p,d]):
                        by_label[k] += 1
            assert 2*diff==singles
        assert all(raw[k]==total[k]+loss[k] and sampled[k]==by_label[k]
                   for k in product((-1,1),repeat=2))
        stats['symbol_pairs'] += sum(total.values())
        stats['both_positive'] += total[1,1]
        stats['both_negative'] += total[-1,-1]
        stats['omitted_pairs'] += sum(loss.values())
        stats['sampled_labels'] += sum(sampled.values())
    stats['boards'] += 1


if __name__ == '__main__':
    rng = Random(31331)
    stats = Counter()
    for n,E in systems():
        check(n,E,rng,stats)
    print(dict(stats))
