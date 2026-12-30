"""Finite checks for steiner-spread.md. These do not test asymptotic spread."""
from collections import Counter
from itertools import combinations, permutations
from math import comb
from random import Random

rng = Random(260429)
stats = Counter()


def switches():
    for a in range(3,8):
        for r in range(1,4):
            F = rng.sample(range(a),r)
            G = rng.sample(range(a),r)
            fibres = Counter()
            for pi in permutations(range(a)):
                p = list(pi)
                for i,j in zip(F,G):
                    h = p.index(j)
                    p[i],p[h] = p[h],p[i]
                assert all(p[i] == j for i,j in zip(F,G))
                assert all(p[i] == j for i,j in enumerate(pi) if i not in F and j not in G)
                fibres[tuple(p)] += 1
                stats['swaps'] += 1
            assert len(set(fibres.values())) == 1
            stats['fibres'] += len(fibres)


def match(left,right,available):
    assert len(left) == len(right)
    right = list(sorted(right))
    rng.shuffle(right)
    partner = {}
    def add(i,seen):
        for j in right:
            if j in seen or frozenset((i,j)) not in available:
                continue
            seen.add(j)
            if j not in partner or add(partner[j],seen):
                partner[j] = i
                return True
        return False
    for i in sorted(left):
        assert add(i,set())
    return [(x,y) for y,x in partner.items()]


def example(m,z):
    delta = int(m%2 == 0)
    n = 3*m+delta
    s = 2*z
    V = [list(range(m)),list(range(m,2*m)),list(range(2*m,n))]
    U = [*V[:2],V[2][:s]]
    E = {}
    for i in range(3):
        j,k = [x for x in range(3) if x != i]
        cycle = [(U[i][t],U[i][(t+1)%s]) for t in range(s)]
        E[i,j],E[i,k] = cycle[::2],cycle[1::2]
        if delta and i<2:
            E[i,2] += list(zip(V[i][:m//2],V[i][m//2:]))
    for i in range(3):
        j,k = [x for x in range(3) if x != i]
        base = E[i,j]+E[i,k]
        assert len(base) == len({frozenset(e) for e in base})
        assert (comb(len(V[i]),2)-len(base))%3 == 0
        assert len(E[j,i]) == len(E[k,i])
        assert all(len(V[j])-sum(v in e for e in E[i,j])
                   == len(V[k])-sum(v in e for e in E[i,k]) for v in U[i])
    slots = {}
    for i in range(3):
        j,k = [x for x in range(3) if x != i]
        L = list(U[i])
        rng.shuffle(L)
        slots[j,i] = [L[t%len(L)] for t in range(len(E[j,i]))]
        slots[k,i] = slots[j,i].copy()
    cross = {frozenset((a,b)) for i,j in combinations(range(3),2)
             for a in V[i] for b in V[j]}
    leaves = {frozenset(e) for edges in E.values() for e in edges}
    successes = 0
    for _ in range(6000):
        assignment = []
        forbidden = False
        for (i,j),edges in E.items():
            rng.shuffle(slots[i,j])
            for e,w in zip(edges,slots[i,j]):
                assignment.append((i,j,e,w))
        cost = Counter(frozenset((a,w)) for i,j,e,w in assignment for a in e)
        for (i,j,e,w),(a,b,f,y) in combinations(assignment,2):
            if (i,j)==(a,b) and w==y and set(e) & set(f):
                forbidden = True
                stats['same'] += 1
            if (i,j)==(b,a) and w in f and y in e:
                forbidden = True
                stats['reverse'] += 1
        assert forbidden == (max(cost.values()) > 1)
        stats['assignment'] += 1
        if forbidden:
            continue
        remaining = cross | leaves
        def use(a,b,c):
            for edge in combinations((a,b,c),2):
                remaining.remove(frozenset(edge))
            stats['used'] += 1
        for i,j,e,w in assignment:
            use(*e,w)
        assert not remaining & leaves
        def nb(v,S):
            return {u for u in S if frozenset((u,v)) in remaining}
        for i in range(3):
            j,k = [x for x in range(3) if x != i]
            for v in V[i]:
                assert len(nb(v,V[j])) == len(nb(v,V[k]))
                stats['balance'] += 1
        for w in U[2]:
            for a,b in match(nb(w,V[0]),nb(w,V[1]),remaining):
                use(a,b,w)
        assert all(len(nb(v,V[1-i])) == m+delta-s for i in (0,1) for v in V[i])
        for w in V[2][s:]:
            for a,b in match(V[0],V[1],remaining):
                use(a,b,w)
        assert not remaining
        stats['finish_'+str(delta)] += 1
        successes += 1
        if successes >= 4:
            break
    assert successes == 4


def main():
    switches()
    for m in range(3,3003):
        delta = int(m%2 == 0)
        z = 2*comb(m+delta,2)%3 + 3*m
        assert (2*z+m*delta//2-comb(m,2))%3 == 0
        assert (2*z-comb(m+delta,2))%3 == 0
        assert m*m-4*z == m*(m+delta)-2*(2*z+m*delta//2)
        stats['congruences'] += 1
    for m in (36,37,60,61):
        for z in (3,6):
            example(m,z)
    print(dict(stats))


if __name__ == '__main__':
    main()
