"""Finite tests for restricted visibility and the block selection estimates."""
from collections import Counter
from itertools import combinations
from random import Random
from check_visible_pivots import tables, check


def blocks(m, k):
    n = len(m)
    P = [[0.]*n for _ in range(n)]
    for i in range(0, n, k):
        for j in range(0, n, k):
            block = [(a,t) for a in range(i,i+k) for t in range(j,j+k)]
            avg = sum(m[a][t] for a,t in block)/len(block)
            for a,t in block:
                P[a][t] = avg
    return P


def norm2(x):
    return sum(t*t for row in x for t in row)


def subsets(V):
    for k in range(len(V)+1):
        yield from combinations(V, k)


def test(m, cnt):
    n = len(m)
    V = range(n)
    P = blocks(m, 2)
    Q = blocks(m, 4)
    diff = [[m[a][t]-P[a][t] for t in V] for a in V]
    cost = sum((P[a][t]-Q[a][t])**2 for a in V for t in V)
    assert abs(norm2(P)-norm2(Q)-cost) <= 1.e-9
    cut = 0.
    for S in subsets(V):
        err = [sum(diff[a][t] for t in S) for a in V]
        cut = max(cut, sum(max(0,x) for x in err), sum(max(0,-x) for x in err))
    d, gamma = .25, .75
    extra = 0
    for j in range(0,n,4):
        T = list(range(j,j+4))
        R = []
        for a in V:
            if Q[a][j] < d:
                continue
            if sum(P[a][z] < d/2 for z in T) > gamma*len(T)/32:
                extra += sum(m[a][t] for t in T)
            else:
                R.append(a)
        for t in T:
            U = [a for a in R if m[a][t]]
            if len(U) < d*n:
                continue
            lost = [z for z in T if sum(P[a][z] >= d/2 for a in U) < 2*len(U)/3]
            assert len(lost) <= 3*gamma*len(T)/32
            assert sum(abs(sum(diff[a][z] for a in U)) for z in V) <= 2*cut+1.e-9
            for z in T:
                if z not in lost and abs(sum(diff[a][z] for a in U)) <= d*d*n/12:
                    assert sum(m[a][z] for a in U) >= d*d*n/4
                    cnt['visibility overlaps'] += 1
        for S in subsets(T):
            if len(S)<gamma*len(T)/2:
                continue
            deviation = 0.
            for a in V:
                for p in V:
                    w = sum(P[a][z]*P[p][z] for z in S)
                    observed = sum(m[a][z]*m[p][z] for z in S)
                    deviation += abs(w-observed)
                    if a in R and p in R:
                        assert w >= d*d*(len(S)-2*gamma*len(T)/32)/4
                        cnt['common weighted comparisons'] += 1
            assert deviation <= 4*n*cut+1.e-9
            cnt['two-factor cut bounds'] += 1
    assert extra <= 128*cost/(gamma*d*d)+1.e-9


if __name__ == '__main__':
    rng = Random(1157123)
    cnt = Counter()
    for P, mode in tables(rng):
        check(P, mode, rng, cnt, marked=True)
        cnt['marked squares'] += 1
    for _ in range(80):
        m = [[int(rng.random() < (.93 if (i//4)==(j//4) else .3))
              for j in range(8)] for i in range(8)]
        test(m, cnt)
    print(dict(cnt))

