"""Finite rational checks for ordered-partitions.md and balanced-nearby.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

from check_shared_pin import tables

rng = Random(14310101)
stats = Counter()


def pref(pairs):
    counts = defaultdict(Counter)
    for k,v in pairs:
        counts[k][v] += 1
    return {k:max(row,key=row.get) for k,row in counts.items()}


def build(n,E,mode):
    # The proof needs the two preferred coarse choices, not a particular
    # ball algorithm, in order to synchronize the two pivots.
    J = [rng.randrange(2) if mode==2 else 0 for _ in range(n)]
    I = [rng.randrange(2) if mode==2 else 0 for _ in range(n)]
    K = [rng.randrange(2) if mode==2 else 0 for _ in range(n)]
    preferred_I = pref([((J[x],z),I[y]) for x,y,z in E])
    preferred_K = pref([((J[x],y),K[z]) for x,y,z in E])
    labels = {}
    groups = defaultdict(list)
    for i,k,x in product(set(I),set(K),range(n)):
        b = rng.randrange(2) if mode else 0
        groups[J[x],i,k,b].append(x)
    for key,points in groups.items():
        j,i,k,b = key
        for x in points:
            labels[x,i,k] = (key,tuple(points))
    S = {}
    for e in E:
        x,y,z = e
        if I[y]==preferred_I[J[x],z] and K[z]==preferred_K[J[x],y]:
            if mode and rng.randrange(13)==0:
                continue
            S[e] = labels[x,I[y],K[z]]
    return S


def run_pivot(n,E,S,r,turn):
    # All arm lists and weights are rebuilt from scratch at each pivot.
    if turn:
        E = [(x,z,y) for x,y,z in E]
        S = {(x,z,y):B for (x,y,z),B in S.items()}
    xy = {(x,y):z for x,y,z in E}
    xz = {(x,z):y for x,y,z in E}
    lists = defaultdict(list)
    for e,B in S.items():
        lists[e[2],B].append(e)
    good = {}
    lost,clip,symmetric = Q(0),Q(0),Q(0)
    marginals = Counter()
    for (z,B),arms in lists.items():
        key,points = B
        bsize = len(points)
        g = Q(sum((x,z) in xz for x in points),bsize)
        assert len(arms)<=bsize*g
        for a,y,_ in arms:
            p = Q(sum((x,y) in xy for x in points),bsize)
            w = 1/(bsize*max(p,r)*max(g,r))
            for x,b,_ in arms:
                if x==a:
                    continue
                v = 1/(bsize*max(g,r))
                symmetric += v
                marginals[a,y,z] += v
                clip += v-p*w
                if (x,y) not in xy:
                    continue
                c = xy[x,y]
                if (x,y,c) not in S:
                    lost += w
                    stats['removed crosses'] += 1
                    continue
                assert S[x,y,c]==B
                q = (x,z,y) if turn else (x,y,z)
                assert q not in good
                good[q] = w
                stats['clipped hits'] += min(g,p)<r
                stats['double inversions'] += x>a and b<y
    assert all(w<=1 for w in marginals.values())
    assert lost*r*r <= len(E)-len(S)
    assert 0<=clip<=r*n*n
    assert 0<=len(E)-symmetric<=2*(len(E)-len(S))+r*n*n+len(lists)
    stats['arm lists'] += len(lists)
    return good


def audit(n,E,mode):
    S = build(n,E,mode)
    r = Q(1,2)
    a = run_pivot(n,E,S,r,False)
    b = run_pivot(n,E,S,r,True)
    assert a==b
    F = {(x,y):z for x,y,z in E}
    G = {(x,z):y for x,y,z in E}
    H = {(y,z):x for x,y,z in E}
    bags = [Counter() for _ in range(3)]
    for (x,y,z),w in a.items():
        assert F[x,y]!=z
        l,t,u = H[y,z],G[x,z],F[x,y]
        for bag,edge in zip(bags,[(l,y,z),(x,t,z),(x,y,u)]):
            bag[edge] += w
        # Both swapped-arm crosses have the asserted positive signs on hits.
        if x>l and y>t and (l,t) in F:
            assert H[t,z]==x and G[l,z]==y and F[l,t]!=z
        if x>l and z>u and (l,u) in G:
            assert H[y,u]==x and F[l,y]==z and G[l,u]!=y
    assert all(w*r*r<=1 for bag in bags for w in bag.values())
    stats["triangles"] += len(a)
    stats["tables and structures"] += 1


def sample_gain(n,E):
    # Exact expectation over random products of mate-restricted witnesses
    # at a small class, with signs chosen by the rectangular maxima.
    F = {(x,y):z for x,y,z in E}
    m = min(3,n)
    B = tuple(range(m))
    rows = tuple(range(n))
    keys = list(range(n))
    parts = [[x for x in B if mask>>x&1] for mask in range(1<<m)]
    def f(x,y):
        return int((x,y) in F)
    def mean(A,y):
        return Q(sum(f(x,y) for x in A),len(A))
    residual = {(x,y):f(x,y)-mean(B,y) for x,y in product(B,rows)}
    maxima = Q(0)
    witnesses = []
    for z in keys:
        mates = {y for x,y,u in E if x in B and u==z}
        best = -1
        for A in parts:
            sums = {y:sum(residual[x,y] for x in A) for y in mates}
            for sign in (-1,1):
                U = [y for y in mates if sums[y]*sign>0]
                value = sum(sign*sums[y] for y in U)
                if value>best:
                    best = value
                    chosen = (A,U,sign)
        maxima += best
        witnesses.append(chosen)
    l = (n+m-1)//m
    gain = Q(0)
    for choices in product(witnesses,repeat=l):
        blocks = defaultdict(list)
        for x in B:
            blocks[tuple(x in A for A,U,sign in choices)].append(x)
        gain += sum(len(A)*(mean(A,y)-mean(B,y))**2 for A in blocks.values() for y in rows)
    discrepancy = maxima/(m*m*n)
    assert gain/(m*n*n**l)>=discrepancy**2/6
    stats["restricted tests"] += 1
    stats["positive restricted gains"] += gain>0


if __name__=="__main__":
    for n,E in tables():
        for mode in range(3):
            audit(n,E,mode)
        if n<=5:
            sample_gain(n,E)
    print(sorted(stats.items()))
