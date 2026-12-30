"""Finite incidence and nondegeneracy checks for root-incidence.md."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import perm
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def board(k, h):
    b = 0
    e = [(i,b,i) for i in range(k)]
    for i,j in product(range(k), range(h)):
        s = 1+i*h+j
        e.extend(((k+j,s,i), (i,s,k+j)))
    return max(1+k*h, k+h), e


def incidence(n, e, stats, rng=None):
    records,xy,xz,yz = triangles(n,e)
    inc = defaultdict(dict)
    for a,b,c,i,s,t in records.values():
        if rng is None or rng.randrange(3):
            assert (a,b) not in xy and (a,c) not in xz and (b,c) not in yz
            assert i not in inc[a,b,c]
            inc[a,b,c][i] = s
    degree = Counter(s for x,s,z in e)
    for k in (2,3):
        roots = defaultdict(list)
        for (a,b,c),L in inc.items():
            assert len(set(L.values())) == len(L)
            for R in permutations(L,k):
                roots[b,R].append((a,c,tuple(L[x] for x in R)))
        P = sum(perm(len(L),k) for L in inc.values())
        B = sum(perm(d,k) for d in degree.values())
        assert P == sum(map(len,roots.values())) and len(roots) <= B <= n**(k+1)
        for h in (2,3):
            total = 0
            slack = (h-1)*(k*k+1)
            for (b,R),L in roots.items():
                T = tuple(xy[x,b] for x in R)
                assert len({a for a,c,labels in L}) == len(L)
                assert len({c for a,c,labels in L}) == len(L)
                good = 0
                for J in permutations(L,h):
                    labels = [s for a,c,U in J for s in U]
                    if len(set(labels)) < k*h:
                        continue
                    assert b not in labels
                    for a,c,U in J:
                        assert a not in R and c not in T
                        for i in range(k):
                            assert xz[R[i],c] == xz[a,T[i]] == U[i]
                    good += 1
                assert good >= max(len(L)-slack,0)**h
                total += good
            if B:
                assert total*B**(h-1) >= max(P-B*slack,0)**h
                stats['global inequalities'] += 1
            stats['distinct arrays'] += total


def main():
    stats = Counter()
    rng = Random(501932)
    for n in range(1,4):
        for e in partial_latin(n):
            incidence(n,e,stats)
    for k,h in product(range(2,6),range(2,6)):
        n,e = board(k,h)
        pts = [set(enumerate(t)) for t in e]
        assert len(set.union(*pts)) == len(e)+3-(k-2)*(h-1)
        assert sum(len(set.union(*T)) == 6 for T in combinations(pts,3)) == k*h
        assert all(len(set.union(*T)) >= 8 for T in combinations(pts,4))
        stats['abstract supports'] += 1
        incidence(n,e,stats)
    for n in (6,8,12,16):
        for _ in range(5):
            r = range(n)
            e = [(x,s,(s^x) if n in (8,16) else (x+s)%n) for x,s in product(r,repeat=2)
                 if rng.randrange(2)]
            incidence(n,e,stats,rng)
    print(dict(stats))


if __name__ == '__main__':
    main()
