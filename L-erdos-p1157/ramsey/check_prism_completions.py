"""Direct checks of the prism extensions in mixed-incidence.md §5."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems


def audit(n,E,stats,single=False):
    X = range(n)
    P,T = [dict() for _ in X],[dict() for _ in X]
    G = {}
    for i,b,t in E:
        assert i not in P[b] and t not in T[b] and (i,t) not in G
        P[b][i],T[b][t],G[i,t] = t,i,b
    signs = [[[2*int(z)-1 for z in row] for row in A] for A in (
        [[i in P[j] for j in X] for i in X],
        [[t in T[j] for t in X] for j in X],
        [[(i,t) in G for t in X] for i in X])]
    norms = []
    for A in signs:
        gram,_,_ = decompose(A)
        norms.append(sqrt(max(row[i] for i,row in enumerate(gram))))
    R = defaultdict(list)
    for i,b,t in E:
        for j in X:
            if i not in P[j] or t not in T[j]:
                continue
            a,c = T[j][t],P[j][i]
            if single and (a,b,c)!=(0,0,0):
                continue
            if a in P[b] or c in T[b] or (a,c) in G:
                continue
            R[a,b,c].append((i,j,t))
    M2 = sum(len(L)**2 for L in R.values())
    M1 = sum(map(len,R.values()))
    six = set()
    counts = {7:Counter(),8:Counter()}
    for (a,b,c),L in R.items():
        m = len(L)
        for q,(u,v) in enumerate(((0,1),(1,2),(0,2))):
            val = sum(signs[q][x[u]][y[v]] for x in L for y in L)
            assert abs(val)<=norms[q]*m+1.e-6
            stats['norm_tests'] += 1
        for pair in combinations(L,2):
            A = frozenset(e for i,j,t in pair for e in ((a,j,t),(i,b,t),(i,j,c)))
            assert len(A)==6 and A not in six
            six.add(A)
            old = list(map(set,zip(*A)))
            assert list(map(len,old))==[3,3,3]
            extra = {}
            for (i,j,t),(r,k,u) in permutations(pair):
                if i in P[k]:
                    extra[i,k,P[k][i]] = 2
                if u in T[j]:
                    extra[T[j][u],j,u] = 0
                if (i,u) in G:
                    extra[i,G[i,u],u] = 1
            r = sum(int(i in P[k])+int(u in T[j])+int((i,u) in G)
                    for (i,j,t),(_,k,u) in permutations(pair))
            assert r==len(extra)
            for e,d in extra.items():
                assert [l for l in range(3) if e[l] not in old[l]]==[d]
                counts[7][A|{e}] += 1
            for e,f in combinations(extra,2):
                size = sum(len(set(col)) for col in zip(*(A|{e,f})))
                assert size in (10,11) and (extra[e]==extra[f] or size==11)
                counts[8][A|{e,f}] += 1
                stats['different_axes'] += extra[e]!=extra[f]
    assert 2*len(six)==M2-M1
    stats['prisms'] += len(six)
    s = sorted(norms)
    for k,mult in ((7,7),(8,28)):
        assert max(counts[k].values(),default=0)<=mult
        stats['sets_'+str(k)] += len(counts[k])
        for l in range(k-6,4):
            lb = (l+7-k)*M2-(2*l+7-k+sum(s[:l]))*M1
            assert 2*sum(counts[k].values())+1.e-6>=lb
            assert 2*mult*len(counts[k])+1.e-6>=lb
            stats['positive_'+str(k)] += lb>1.e-6
    stats['boards'] += 1


if __name__=='__main__':
    stats = Counter()
    for n,E in systems():
        audit(n,E,stats)
    rng = Random(76504)
    for n in (16,32):
        for _ in range(5):
            E = [(a,b,a^b) for a,b in product(range(n),repeat=2)
                 if (a or b) and (not a or not b or a==b or rng.randrange(2))]
            audit(n,E,stats,True)
    print(dict(stats))
