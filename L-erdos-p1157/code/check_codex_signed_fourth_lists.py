"""Exact asymmetric fourth-label identities and support counts."""
from collections import Counter, defaultdict
from itertools import product
from math import prod
from random import Random

rng = Random(1157301)
stats = Counter()


def trial(n):
    v = range(n)
    pairs = list(product(v,repeat=2))
    E = {(x,z):(x+z)%n for x,z in pairs if rng.random()<.93}
    m = 5
    k = 3
    part = {e:rng.randrange(k) for e in E}
    def subset():
        return {x for x in v if rng.random()<.84}
    C = []
    for _ in range(m):
        pattern = set()
        for j in range(k):
            X,Z = subset(),subset()
            pattern.update(e for e in E if part[e]==j and e[0] in X and e[1] in Z)
        C.append(pattern)
    V = [[rng.choice([-1,1]) for x in v] for _ in C]
    blocks = [set(e for e in E if part[e]==j) for j in range(k)]
    rects = []
    for y,x,z,t in product(v,repeat=4):
        cells = ((y,z),(x,t),(y,t),(x,z))
        if all(e in E for e in cells):
            rects.append((cells,tuple(E[e] for e in cells)))
    def corr(w):
        return sum(prod(a[i] for i in w) for a in V)
    masked,one = 0,[0]*k
    for c,w in rects:
        theta = sum(prod(V[i][r] for r in w) for i in range(m) if all(e in C[i] for e in c))
        masked += theta**2
        if all(part[e]==part[c[0]] for e in c):
            one[part[c[0]]] += theta*corr(w)
    assert min(one)>=0 and masked<=k**3*sum(one)
    assert masked<=k**4*max(one)
    stats['asymmetric mark tests'] += 1
    # Include the full mark to see both signs before summation.
    for block in blocks+[set(E)]:
        adj = defaultdict(list)
        first = 0
        for c,w in rects:
            if all(e in block for e in c):
                adj[w[:2]].append((c,w[2:]))
                first += corr(w)*sum(prod(V[i][r] for r in w)
                                for i in range(m) if all(e in C[i] for e in c))
        pathsum,expanded = 0,0
        energy = Counter()
        for ab,rows in adj.items():
            for c,sr in rows:
                for c2,cd in adj[sr]:
                    path = c+c2
                    word = ab+cd
                    theta = sum(prod(V[i][r] for r in word)
                                for i in range(m) if all(e in C[i] for e in path))
                    term = corr(word)*theta
                    pathsum += term
                    stats['negative paths'] += term<0
                    stats['positive paths'] += term>0
                    stats['paths'] += 1
                    energy[word] += 1
        for i,j in product(range(m), repeat=2):
            for ab,rows in adj.items():
                inner = sum(prod(V[i][r]*V[j][r] for r in sr)
                            for c,sr in rows if all(e in C[i] for e in c))
                expanded += inner**2
        assert pathsum==expanded and first*first<=n**2*m**2*expanded
        assert sum(energy.values())<=n**6
        assert pathsum>=0
        stats['operator squares']+=1


for n in range(2,7):
    for _ in range(8):
        trial(n)
print(dict(stats))
