"""Exact finite counts for shared-output-arrays.md, with all errors retained."""
from collections import Counter, defaultdict
from itertools import combinations, product

from check_isolated_arcs import systems


def audit(n, edges, stats):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for i,b,t in edges:
        assert i not in P[b] and t not in T[b] and g[i][t]<0
        P[b][i], T[b][t], g[i][t] = t,i,1
    for b in X:
        I = [{p for p,z in P[b].items() if p in P[j] and z in T[j]} for j in X]
        keys = [set() for _ in X]
        groups = defaultdict(list)
        for j in X:
            for i in I[j]:
                t,c = P[b][i],P[j][i]
                a = T[j][t]
                if a in P[b] or c in T[b] or g[a][c]>0:
                    continue
                groups[a,c].append(j)
                keys[j].add((a,c))
            assert all(len({key[r] for key in keys[j]})==len(keys[j]) for r in (0,1))
        tuples = defaultdict(set)
        for key,J0 in groups.items():
            J0 = tuple(sorted(J0))
            for h in range(2,min(len(J0),4)+1):
                for J in combinations(J0,h):
                    tuples[J].add(key)
        for labels in set(tuple(js) for js in groups.values() if len(js)>1):
            degrees = Counter((key,p) for j in labels for key in keys[j] for p in I[j])
            for h in range(2,5):
                lhs = sum(d**h for d in degrees.values())
                assert lhs*len(degrees)**(h-1)>=sum(degrees.values())**h
                rhs = 0
                for J in product(labels,repeat=h):
                    common = set.intersection(*(keys[j] for j in J))
                    rows = set.intersection(*(I[j] for j in J))
                    rhs += len(common)*len(rows)
                    stats['joint_samples'] += 1
                assert lhs==rhs
                stats['power_counts'] += 1
        for J,A in tuples.items():
            h,m = len(J),len(A)
            assert A==set.intersection(*(keys[j] for j in J))
            U = set.union(*(I[j] for j in J))
            w = {(p,j):int(p in P[j])+int(z in T[j]) for p,z in P[b].items() for j in J}
            theta = {p:sum(w[p,j] for j in J) for p in P[b]}
            D = sum(2*h-theta[p] for p in U)
            d = Counter()
            errors = 0
            for a,c in A:
                i = {j:T[j][c] for j in J}
                t = {j:P[j][a] for j in J}
                assert all(P[b][i[j]]==t[j] and i[j] in I[j] for j in J)
                d.update(i.values())
                e = sum(int(i[j] in P[k] and i[k] in P[j])+int(t[j] in T[k] and t[k] in T[j])
                        for j,k in combinations(J,2))
                assert sum(theta[i[j]] for j in J)<=h*(h+1)+e
                errors += e
                stats['two_axis_errors'] += e
            coincidences = sum(v*(v-1)//2 for v in d.values())
            bad = 0
            for j,k in combinations(J,2):
                bad += sum(T[j][z] in P[k] and T[k][z] in P[j]
                           for z in T[j].keys() & T[k].keys())
            assert coincidences<=bad
            assert h*m<=len(U)+coincidences
            stats['image_collisions'] += coincidences
            stats['disjoint_images'] += not coincidences
            assert set(d)<=U and sum(d.values())==m*h
            assert all(2*d[p]<=theta[p] for p in U)
            term = sum(d[p]*(2*h-theta[p]) for p in U)
            assert h*(h-1)*m-errors<=term
            assert term<=D+2*h*coincidences
            assert h*(h-1)*m<=D+2*h*coincidences+errors
            assert 2*term*len(U)<=2*h*D*len(U)-D*D
            stats['arrays_h'+str(h)] += 1
            stats['multiple_inputs'] += m>1
            W = {(a,p):g[p][c]*g[a][z] for a,c in A for p,z in P[b].items()}
            pos = sum(x>0 for x in W.values())
            assert 2*pos==m*len(P[b])+sum(W.values())
            for sign in (-1,1):
                losses = extra = base = 0
                for j in J:
                    B = {(a,p):int(p in P[j] if g[p][P[j][a]]==sign else z in T[j])
                         for a,c in A for p,z in P[b].items()}
                    assert all(B[a,p] for a,c in A for p in I[j])
                    for rows in (U,P[b].keys()):
                        cut = sum(g[p][P[j][a]]*(int(p in P[j])-int(P[b][p] in T[j]))
                                  for p in rows for a,c in A)
                        assert 2*sum(B[a,p] for p in rows for a,c in A)==(
                            m*sum(w[p,j] for p in rows)+sign*cut)
                        stats['cut_checks'] += 1
                    losses += sum(v and W[key]<0 for key,v in B.items())
                    base += sum(B.values())
                    extra += sum(1-B[a,p] for a,c in A for p in U)
                missed = sum(W[a,p]<0 for a,c in A for p in U)
                assert missed<=losses and pos>=m*len(U)-losses
                assert h*pos>=base+extra-losses-h*missed
                stats['baseline_bounds'] += 1
    stats['boards'] += 1


if __name__ == '__main__':
    stats = Counter()
    for n,E in systems():
        audit(n,E,stats)
    for n in (4,8,16):
        for size in (1,n//2):
            E = [(a,b,a^b) for a,b in product(range(n),repeat=2) if b or a>=size]
            audit(n,E,stats)
    print(dict(stats))
