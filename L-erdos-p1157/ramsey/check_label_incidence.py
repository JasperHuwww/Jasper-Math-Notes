"""Integer audit of (6)-(10) of shared-output-arrays.md."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, factorial
from check_isolated_arcs import systems


def template(h,k,stats):
    E = []
    for u,l in product(range(h),range(k)):
        i = k+u*k+l
        E.extend([(l,u,i),(i,h,i),(i,u,l)])
    n = k+h*k
    assert len(set(E))==3*h*k and 2*n+h+1==len(E)+3-(h-2)*(k-1)
    for indices in combinations(range(3),2):
        assert len({tuple(e[d] for d in indices) for e in E})==len(E)
    for block in combinations(E,4):
        assert sum(len(set(col)) for col in zip(*block))>7
        stats['abstract_fours'] += 1
    stats['templates'] += 1
    return max(n,h+1),E


def audit(n,E,stats,mark):
    P,T = [dict() for _ in range(n)],[dict() for _ in range(n)]
    G = set()
    for a,j,t in E:
        assert a not in P[j] and t not in T[j] and (a,t) not in G
        P[j][a],T[j][t] = t,a
        G.add((a,t))
    M2 = M1 = 0
    S = Counter()
    Ltot = Counter()
    arrays = Counter()
    E = set(E)
    for b in range(n):
        roots = defaultdict(dict)
        for t,i in T[b].items():
            for j in range(n):
                if i not in P[j] or t not in T[j]:
                    continue
                a,c = T[j][t],P[j][i]
                if a in P[b] or c in T[b] or (a,c) in G:
                    continue
                if mark and (a+2*c+3*b+j+2*i+4*t)%5==0:
                    continue
                roots[a,c][j] = i
        lists = defaultdict(dict)
        for key,R in roots.items():
            m = len(R)
            M1 += m
            M2 += m*m
            for h in range(2,5):
                S[h] += factorial(h)*comb(m,h)
                for J in combinations(sorted(R),h):
                    pos = frozenset(R[j] for j in J)
                    assert len(pos)==h
                    lists[J][key] = pos
        for J,D in lists.items():
            h,L = len(J),len(D)
            Ltot[h] += L*factorial(h)
            for pos in D.values():
                assert sum(not pos.isdisjoint(alt) for alt in D.values())<=h*h
                stats['deletions'] += 1
            for k in (2,3):
                good = 0
                for pairs in combinations(D,k):
                    if len(set.union(*(set(D[pair]) for pair in pairs)))!=h*k:
                        stats['excluded'] += 1
                        continue
                    cells = set()
                    for (a,c),j in product(pairs,J):
                        i,t = T[j][c],P[j][a]
                        cells.update([(a,j,t),(i,b,t),(i,j,c)])
                    assert cells<=E and len(cells)==3*h*k
                    assert list(map(lambda col:len(set(col)),zip(*cells)))==[k+h*k,h+1,k+h*k]
                    good += factorial(k)
                assert good>=max(0,L-(k-1)*h*h)**k
                stats['positive_local_bounds'] += L>(k-1)*h*h
                arrays[h,k] += factorial(h)*good
    for h in range(2,5):
        assert S[h]==Ltot[h]
        assert S[h]*(n**3)**(h-2)>=max(0,M2-(h-1)*n**3)**(h-1)
        if M1:
            assert S[h]*M1**(h-2)>=max(0,M2-(h-1)*M1)**(h-1)
        total = n**(h+1)
        for k in (2,3):
            assert arrays[h,k]*total**(k-1)>=max(0,S[h]-(k-1)*h*h*total)**k
            stats['jensen'] += 1
            stats['ordered_arrays'] += arrays[h,k]
    stats['systems_with_marks'] += 1


if __name__ == '__main__':
    stats = Counter()
    boards = list(systems())
    boards += [template(h,k,stats) for h,k in product(range(2,5),range(2,6))]
    boards += [template(2,10,stats),template(3,10,stats)]
    for n in (4,8,16):
        boards.append((n,[(a,b,a^b) for a,b in product(range(n),repeat=2) if b or a>=n//2]))
    for n,E in boards:
        for mark in (False,True):
            audit(n,E,stats,mark)
    for m in range(2,51):
        for d in range(2,m+1):
            for h in range(1,d//2+1):
                assert comb(d,h)*(2*m)**h>=comb(m,h)*d**h
                stats['sampling'] += 1
    print(dict(stats))
