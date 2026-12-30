"""Exact finite checks of connected-moments.md, without testing asymptotic thresholds."""
from collections import Counter
from itertools import permutations, product, combinations
from math import comb, factorial
from fractions import Fraction as Q
from random import Random

rng = Random(1157867)
counts = Counter()


def poly(labels,m):
    out = {}
    for j in range(m,len(labels)+1):
        for parts in combinations(labels,j):
            e = 0
            for x in parts:
                e |= x
            out[e] = out.get(e,0) + (-1)**(j-m)*comb(j-1,m-1)
    return out


def overlapping_filters(k):
    board = list(range(k*k))
    rows = [[1 << (i*k+j) for j in range(k)] for i in range(k)]
    cols = list(map(list,zip(*rows)))
    tiles = [sum(rows[i][j] for i in range(2) for j in range(2))]
    tiles += [1 << x for x in board if (1 << x)&tiles[0] == 0]
    tests = [(v,k-1) for v in rows+cols] + [(tiles,2)]
    coeff = {(0,0):1}
    for v,m in tests:
        terms = {j:-w for j,w in poly(v,m).items()}
        terms[0] = 1
        new = Counter()
        for (u,n),a in coeff.items():
            for e,w in terms.items():
                weight = n + bin(e).count("1")
                union = u|e
                assert weight <= 3*bin(union).count("1")
                new[union,weight] += a*w
                counts["monomial charges"] += 1
        coeff = {x:a for x,a in new.items() if a}
    for present in range(1<<(k*k)):
        value = sum(a for (u,_),a in coeff.items() if not (u & present))
        assert value == int(all(sum(not (present & e) for e in v)<m for v,m in tests))
        counts["combined filters"] += 1


def partitions(n):
    if n == 0:
        yield ()
        return
    for pi in partitions(n-1):
        yield pi + ((n-1,),)
        for i in range(len(pi)):
            yield pi[:i]+(pi[i]+(n-1,),)+pi[i+1:]


def connected(k,present):
    s = {0}
    while True:
        t = set(s)
        for i,j in product(range(k),repeat=2):
            if (present >> (k*i+j))&1 and (i in s or k+j in s):
                t.update([i,k+j])
        if t==s:
            return len(t)==2*k
        s = t


def board_averages(k, K, left, right):
    terms = [Q(0)]*(1<<(k*k))
    for xs in product(left,repeat=k):
        for ys in product(right,repeat=k):
            block = [Q(1)]
            for x,y in product(xs,ys):
                v = K[x][y]-1
                block += [a*v for a in block]
            for j,u in enumerate(block):
                terms[j] += u/(len(K)**(2*k))
    # Sum over the subsets of allowed edges.
    sums = list(terms)
    for i in range(k*k):
        for j in range(1<<(k*k)):
            if (j >> i)&1:
                sums[j] += sums[j^(1<<i)]
    for j,v in enumerate(sums):
        assert v>=0 and v**(k*k) <= sums[-1]**bin(j).count("1")
        counts["holder"] += 1
    total = sum(v for j,v in enumerate(terms) if connected(k,j))
    inverted = Q(0)
    for pi in partitions(2*k):
        mask = sum(1 << (k*i+j-k) for block in pi
                   for i in block if i<k for j in block if j>=k)
        m = 2*k-max(map(len,pi))
        assert 2*(k*k-bin(mask).count("1")) >= k*m
        inverted += (-1)**(len(pi)-1)*factorial(len(pi)-1)*sums[mask]
        counts["partitions"] += 1
    assert total == inverted


def distinct(n,k):
    lists = list(permutations(range(n),k))
    tuples = [a+b for a,b in product(lists,repeat=2)]
    f = {q:rng.randrange(-10,11) for q in tuples}
    df = Counter()
    for q in tuples:
        old = [set(q[:k]),set(q[k:])]
        for qp in tuples:
            if old[0].intersection(qp[:k]) or old[1].intersection(qp[k:]):
                continue
            for choose in product(range(2),repeat=2*k):
                u = tuple((q,qp)[choice][j] for j,choice in enumerate(choose))
                df[q] += (-1)**sum(choose)*f[u]
            counts["distinct doubles"] += 1
    for j in range(2*k):
        S = Counter()
        for q,value in df.items():
            S[q[:j]+q[j+1:]] += value
        assert all(v==0 for v in S.values())
        counts["zero means"] += len(S)


if __name__ == "__main__":
    for k in (2,3):
        overlapping_filters(k)
        for _ in range(4):
            K = [[Q(rng.randrange(9),4) for j in range(2)] for i in range(2)]
            for a,b in ((2,2),(1,2),(1,1)):
                board_averages(k,K,range(a),range(b))
    for n in (4,5):
        distinct(n,2)
    print(dict(counts))
