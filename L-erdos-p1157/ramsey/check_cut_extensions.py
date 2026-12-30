"""Strip angle identities, anchored injections and second extensions."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

from check_isolated_arcs import systems
from check_missing_energy import decompose
from math import sqrt


def check(n,E,stats,rng):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    G = {}
    for i,b,t in E:
        assert i not in P[b] and t not in T[b] and (i,t) not in G
        P[b][i],T[b][t],G[i,t] = t,i,b
    f = [[2*int(x in P[j])-1 for j in X] for x in X]
    for S in (set(X),set(range(n//2)),{j for j in X if rng.randrange(2)}):
        mark = {(x,t) for x,j,t in E if j in S}
        rows = [set(j for j in S if x in P[j]) for x in X]
        cols = [set(j for j in S if t in T[j]) for t in X]
        d2x,d2z = [sum(len(V)**2 for V in groups) for groups in (rows,cols)]
        pos,neg,both = 0,0,0
        for x,D in enumerate(rows):
            for j,k in product(D,repeat=2):
                u,v = P[j][x] in T[k],P[k][x] in T[j]
                pos += u
                neg += not (u or v)
                both += u and v
        assert neg-both==d2x-2*pos
        other = sum(T[j][t] in P[k] for t,D in enumerate(cols) for j,k in product(D,repeat=2))
        assert pos==other==sum(x in P[j] for x,t in mark for j in cols[t])
        if n<=9:
            cut = max(sum(abs(sum(f[x][j]*a for j,a in zip(S,K))) for x in X)
                      for K in product((-1,1),repeat=len(S)))
            assert abs(2*pos-d2z)<=n*cut
            assert sum(abs(2*len(D)-len(S)) for D in rows)<=cut
            stats['exact_cuts'] += 1
        # Apply the supported transpose to f restricted to labels in S.
        trans = [[0]*n for _ in X]
        active = [[0]*n for _ in X]
        loss = [[0]*n for _ in X]
        for t in X:
            for j in cols[t]:
                x = T[j][t]
                for b in X:
                    if t not in T[b]:
                        continue
                    y = T[b][t]
                    trans[x][b] -= f[y][j]
                    active[x][b] += 1
                    loss[x][b] += f[x][b]==f[y][j]
        assert all(abs(trans[x][b]-active[x][b]*f[x][b])==2*loss[x][b]
                   for x,b in product(X,repeat=2))
        def op(A):
            gram,_,_ = decompose(A)
            return sqrt(max(row[i] for i,row in enumerate(gram)))
        assert op(trans)<=n*op([[f[x][j] if j in S else 0 for j in X] for x in X])+1.e-6
        stats['strip_tests'] += 1
        roots = defaultdict(list)
        anchor = set()
        for i,b,t in E:
            for j in S:
                if i not in P[j] or t not in T[j]:
                    continue
                a,c = T[j][t],P[j][i]
                if a in P[b] or (a,c) in G or c in T[b]:
                    continue
                assert (a,j,i) not in anchor
                anchor.add((a,j,i))
                roots[a,b,c].append((i,j,t))
                stats['anchor_injections'] += 1
        recs = defaultdict(set)
        for (a,b,c),L in roots.items():
            for e,h in combinations(L,2):
                if sum(int(i in P[k])+int(t in T[k])+int((i,u) in G)
                       for ((i,j,t),(r,k,u)) in ((e,h),(h,e)))!=1:
                    continue
                for (i,j,t),(r,k,u) in ((e,h),(h,e)):
                    if i in P[k]:
                        axis = 'F'
                        new,old,partner = (i,k,P[k][i]),(a,k,u),(a,j,t)
                        ok = (a,P[k][i]) in G
                        assert (i,u) not in G and u not in T[j] and t not in T[k]
                        assert P[b][i]==t and P[j][i]==c and T[b][u]==r
                    elif t in T[k]:
                        axis = 'H'
                        new,old,partner = (T[k][t],k,t),(r,k,c),(i,j,c)
                        ok = (T[k][t],c) in G
                        assert (r,t) not in G and r not in P[j] and i not in P[k]
                        assert P[j][a]==t and P[b][i]==t and P[b][r]==u
                    elif (i,u) in G:
                        axis = 'G'
                        new,old,partner = (i,G[i,u],u),(i,j,c),(r,k,c)
                        ok = c in T[G[i,u]]
                        assert u not in T[j] and r not in P[j] and i not in P[k]
                        assert P[b][r]==u and P[k][a]==u and P[b][i]==t
                    else:
                        continue
                    assert old[1] in S and partner[1] in S
                    record = (a,b,c,e,h)
                    assert not recs[axis,new,old,partner]
                    recs[axis,new,old,partner].add(record)
                    stats[axis+'_one'] += 1
                    stats['forced_eighth' if ok else 'charged_faults'] += 1
                    stats['new_outside_strip'] += new[1] not in S
                    stats['outer_outside_strip'] += b not in S
    stats['boards'] += 1


if __name__=='__main__':
    stats = Counter()
    rng = Random(26075)
    for n,E in systems():
        check(n,E,stats,rng)
    for n in (8,16):
        for _ in range(10):
            E = [(a,b,a^b) for a,b in product(range(n),repeat=2)
                 if (a or b) and (not a or not b or a==b or rng.randrange(6)==0)]
            check(n,E,stats,rng)
    for _ in range(18):
        n = 8
        E = [(a,b,a^b) for a,b in product(range(n),repeat=2) if rng.random()<.54]
        check(n,E,stats,rng)
    print(dict(stats))
