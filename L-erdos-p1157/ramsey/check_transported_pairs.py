"""Finite swap, Gram, and marginal checks in transported-pairs.md.

All checks apart from the logarithmic entropy diagnostic use rational arithmetic.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from math import log
from random import Random

from check_shared_pin import tables

stats = Counter()
rng = Random(14370101)


def blocks(n):
    k = rng.randint(1,n)
    groups = defaultdict(list)
    for x in range(n):
        groups[rng.randrange(k)].append(x)
    return list(groups.values())


def entropy(K,m):
    return -sum(float(t/m)*log(float(t/m)) for t in K.values() if t)


def kernels(n,T,parts):
    axes = range(3)
    letters = range(n)
    M = 3*n
    K = {(p,x,y): Q(0) for p in axes for x,y in product(letters,repeat=2)}
    for p in axes:
        for B in parts[p]:
            for x,y in product(B,repeat=2):
                K[p,x,y] = Q(1,len(B))
    swaps = []
    for p in axes:
        i,j = [u for u in axes if u!=p]
        for b in letters:
            arms = [q for q in T if q[p]==b]
            swaps.append([((i,u[i],v[i]),(j,u[j],v[j]))
                          for u,v in product(arms,repeat=2)])
    for step in range(3):
        W = K.copy()
        delta = Q(0)
        for pairs in swaps:
            shift = 0
            touched = set()
            for u,v in pairs:
                assert u not in touched and v not in touched
                touched.update([u,v])
                d = K[u]-K[v]
                W[u] -= d/(2*M)
                W[v] += d/(2*M)
                shift += 2*abs(d)
            delta += (shift/M)**2/(8*M)
        for p in axes:
            for A,B in product(parts[p],repeat=2):
                keys = [(p,x,y) for x,y in product(A,B)]
                t = sum(W[u] for u in keys)/len(keys)
                for u in keys:
                    W[u] = t
        assert sum(W.values())==M and min(W.values())>=0
        assert all(W[i,x,y]==W[i,y,x] for i,x,y in W)
        assert max(W.values())<=max(K.values())
        gain = entropy(W,M)-entropy(K,M)
        assert gain+1e-11>=float(delta)
        stats["positive transport"] += int(delta>0)
        stats["entropy steps"] += 1
        K = W
    f = {(p,x):sum(K[p,x,a] for a in letters) for p in axes for x in letters}
    err = 0
    for p,q,r in permutations(axes):
        arm = {(e[p],e[q]):e[r] for e in T}
        swap = 0
        for b in letters:
            rows = [(x,z) for (x,y),z in arm.items() if y==b]
            swap += sum(abs(K[p,x,a]-K[r,z,w]) for (x,z),(a,w) in product(rows,repeat=2))
            for x,z in rows:
                u = sum(K[p,x,a] for a,w in rows)
                v = sum(K[r,z,w] for a,w in rows)
                err += abs(f[p,x]/2-u)+abs(f[r,z]/2-v)
        err += swap
    assert sum(abs(f[p,e[p]]-f[r,e[r]]) for p,q,r in permutations(axes) for e in T)<=2*err
    P = {(p,x,y):t/(max(1,f[p,x])*max(1,f[p,y])) for (p,x,y),t in K.items()}
    assert M-sum(P.values())<=2*sum(max(0,t-1) for t in f.values())
    assert all(sum(P[p,x,y] for y in letters)<=1 for p in axes for x in letters)
    return [{(x,y):P[p,x,y] for x,y in product(letters,repeat=2)} for p in axes]


def audit(n,T,ax,parts,mat):
    V = range(n)
    i,j,k = ax
    P,Qz = mat[i],mat[k]
    A,C = parts[i],parts[k]
    X = {x:r for r,B in enumerate(A) for x in B}
    F = {(e[i],e[j]):e[k] for e in T}
    G = {(e[i],e[k]):e[j] for e in T}
    H = {(e[j],e[k]):e[i] for e in T}
    g = {(a,z):2*int((a,z) in G)-1 for a,z in product(V,repeat=2)}
    R = {(r,z,w):Q(sum(g[a,z]*g[a,w] for a in B),len(B))
         for r,B in enumerate(A) for z,w in product(V,repeat=2)}
    P2 = {(z,w):sum(Qz[v,z]*Qz[v,w] for v in V) for z,w in product(V,repeat=2)}
    square = averaged = gram = inserted = changed = swap = loss = Q(0)
    weighted = wgram = Q(0)
    upper = Counter()
    masses = Counter()
    comparisons = Counter()
    weights = {}
    for b in V:
        rows = [x for x in V if (x,b) in F]
        for B in A:
            loss += abs(2*sum(x in rows for x in B)-len(B))
        for a in V:
            square += sum(P[a,x]*g[a,F[x,b]] for x in rows)**2
            v = {x:(-1 if (x + X[a] + b + x*b + x*X[a])%3==0 else 1) for x in rows}
            weighted += sum(v[x]*P[a,x]*g[a,F[x,b]] for x in rows)**2
            occ = a in rows
            for x in rows:
                z = F[x,b]
                if occ:
                    swap += abs(P[a,x]-Qz[F[a,b],z])
                for xx in rows:
                    w = F[xx,b]
                    rho = R[X[a],z,w]
                    averaged += P[a,x]*P[a,xx]*rho
                    wgram += v[x]*v[xx]*P[a,x]*P[a,xx]*rho
                    t = P[a,x]*P[a,xx]*abs(rho)
                    gram += t
                    if occ:
                        inserted += 2*t
                        changed += 2*Qz[F[a,b],z]*Qz[F[a,b],w]*abs(rho)
                if (a,z) not in G:
                    continue
                upper[a,b] += 4*P[a,x]
                y = G[a,z]
                if x==a or (x,y) not in F:
                    continue
                c = F[x,y]
                triple = [None]*3
                triple[i],triple[j],triple[k] = x,y,z
                level = 4*min(P[a,x],mat[j][b,y],Qz[c,z])
                weights[tuple(triple)] = level
                masses[a,y,z] += 4*mat[j][b,y]
                comparisons[a,x] = max(comparisons[a,x],level)
                stats["rotated triangles"] += 1
    assert averaged==square and square<=gram
    assert weighted==wgram and weighted<=gram
    stats["signed changes"] += int(weighted!=square)
    assert gram<=inserted+loss and inserted<=changed+4*swap
    last = 2*sum(len(A[r])*P2[z,w]*abs(v) for (r,z,w),v in R.items())
    energy = sum(Q(len(B),len(D))*sum(R[r,z,w]**2 for z,w in product(D,repeat=2))
                 for r,B in enumerate(A) for D in C)
    assert changed<=last and last**2<=4*n*n*energy
    assert sum(comparisons.values())<=4*n
    for (a,y),z in F.items():
        direct = sum(4*mat[j][y,b] for b in V if (b,z) in H and (H[b,z],y) in F)
        assert direct-4*mat[j][y,y]==masses[a,y,z]
        stats["owner identities"] += 1
    hole = Counter()
    for q,t in weights.items():
        x,y,z = q[i],q[j],q[k]
        a,b,c = H[y,z],G[x,z],F[x,y]
        if (a,b) not in F and (a,c) not in G and (b,c) not in H:
            hole[a,b] += t
    assert all(v<=upper[key] for key,v in hole.items())
    stats["square tests"] += 1
    stats["positive squares"] += int(square>0)
    stats["surviving holes"] += len(hole)
    return weights


if __name__=="__main__":
    for n,T in tables():
        parts = [blocks(n) for _ in range(3)]
        P = kernels(n,T,parts)
        laws = [audit(n,T,ax,parts,P) for ax in permutations(range(3))]
        assert all(v==laws[0] for v in laws)
        stats["tables"] += 1
    print(sorted(stats.items()))
