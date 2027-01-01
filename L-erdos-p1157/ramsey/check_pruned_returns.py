"""Pruned signed word identity, three-edge paths and derangement checks."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from check_crossed_name_trace import groups
from check_six_arm_returns import base_test, trace
from check_split_returns import transpose


def pruned(w):
    return len(set(w[:3])) == len(set(w[3:])) == 3


def shapes(G, legal):
    H = range(len(G))
    M = [[r.index(z) for z in H] for r in G]
    N = [[r.index(z) for z in H] for r in zip(*G)]
    counts = Counter()
    for w in filter(pruned, legal):
        joins = (w[2] == w[3]) + (w[5] == w[0])
        if joins == 2:
            assert w == w[::-1]
        for direction in (0, 1):
            used = set()
            for a in H:
                v = a
                path = []
                for i, z in enumerate(w):
                    if i % 2 == direction:
                        b = M[v][z]
                        path.append((v, b))
                    else:
                        b = N[v][z]
                        path.append((b, v))
                    v = b
                assert v == a
                if joins == 2:
                    assert path == path[::-1] and len(set(path)) == 3
                    assert used.isdisjoint(path)
                    used.update(path)
                elif joins == 1:
                    assert min(Counter(path).values()) == 1
                else:
                    assert len(set(path)) == 6
                counts[joins] += 1
    return counts


def matrix_check(G, h, legal, rng, axis):
    H, m = range(h), len(G)
    n = m*h
    I = range(n)
    perm = {}
    for i,j in product(range(m), repeat=2):
        random = (axis,) if axis is not None else rng.sample(range(3), 2)
        perm[i,j] = [rng.sample(H,h) if k in random else list(H) for k in range(3)]
    def cell(x,y):
        a,b,c = perm[x//h,y//h]
        return h*G[x//h][y//h] + c[(a[x%h]+b[y%h])%h]
    T = [[cell(x,y) for y in I] for x in I]
    W = [[rng.choice((-1,1,1,0)) for y in I] for x in I]
    M = [[r.index(z) for z in I] for r in T]
    N = [[r.index(z) for z in I] for r in zip(*T)]
    # Scale each step by n*h and compute the restricted triple product.
    A = defaultdict(Counter)
    for x,u,v in product(I,repeat=3):
        if u//h == v//h:
            continue
        for z in I:
            i,j,y = N[u][z],N[v][z],M[x][z]
            for t in H:
                c = y//h*h+t
                A[x,u,v][c,i,j] += (h*(c==y)-1)*W[i][u]*W[j][v]
    AT = transpose(A)
    sixth = 0
    for p,r in A.items():
        rr = Counter()
        for q,a in r.items():
            i = G[p[0]//h][q[0]//h]
            for s,b in AT[q].items():
                j = G[s[0]//h][q[0]//h]
                if i == j:
                    continue
                for t,c in A[s].items():
                    k = G[s[0]//h][t[0]//h]
                    if k != j and k != i:
                        rr[t] += a*b*c
        sixth += sum(v*v for v in rr.values())
    total, words = 0,0
    for names in filter(pruned,legal):
        for letters in product(H,repeat=6):
            w = tuple(h*a+b for a,b in zip(names, letters))
            root = trace(M,N,w) - m
            aux = Counter()
            for y in I:
                v,q = y,1
                for i,z in enumerate(w):
                    if i%2:
                        t = M[v][z]
                        q *= W[v][t]
                    else:
                        t = N[v][z]
                        q *= W[t][v]
                    v = t
                if v == y:
                    aux[y//h] += q
            total += root * (sum(aux.values())**2-sum(q*q for q in aux.values()))
            words += 1
    assert sixth == total*h**6 and sixth > 0
    return words, total


if __name__ == "__main__":
    rng = Random(11571352)
    tests, counts = [], Counter()
    for name,G in groups():
        if name not in ("C3","C5","S3","D8"):
            continue
        legal,K = base_test(G)
        counts += shapes(G,legal)
        if name == "C3":
            for h in (2,3):
                for axis in (None,0,1):
                    tests.append(matrix_check(G,h,legal,rng,axis))
        if name == "C5":
            tests.append(matrix_check(G,2,legal,rng,None))
    print("0, 1, 2 joins",counts)
    print("signed tests, words, totals",len(tests),sum(w for w,t in tests),[t for w,t in tests])

