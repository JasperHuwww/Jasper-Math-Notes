"""Finite accounting for a single metric piece on three cells of a record."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(1157312)
stats = Counter()

# Product of a finite permutation group with an additive centre.
# Distances in units 1/1024, tolerance 4/1024.
def mul(a,b):
    g,h = a[0], b[0]
    return tuple(g[h[i]] for i in range(len(h))), a[1]+b[1]


def inv(a):
    g = a[0]
    return tuple(g.index(i) for i in range(len(g))), -a[1]


def dist(a,b):
    return 1024*(a[0] != b[0])+abs(a[1]-b[1])


def quotient(a,b):
    return mul(inv(a), b)


def conj(x,d):
    return mul(quotient(x,d),x)


def board(degree, iteration):
    group = list(permutations(range(degree)))
    n = len(group)
    def jitter():
        return {g:(g, rng.randint(-1,1)) for g in group}
    X, Z, Y = jitter(), jitter(), jitter()
    d0 = group[iteration % n], 0
    I = {i:mul(d0, (i,0))[0] for i in group}
    J = {x:mul(d0, (x,0))[0] for x in group}
    D = {i:quotient(Y[I[i]],Y[i]) for i in group}
    E = {x:quotient(X[J[x]],X[x]) for x in group}
    L = defaultdict(dict)
    counts, records = Counter(), []
    for i, x in product(group, repeat=2):
        if iteration % 3 and rng.random() > .58:
            continue
        p, l = J[x], I[i]
        v = quotient(X[x], Y[i])[0]
        w = quotient(X[p], Y[i])[0]
        for a,b,c in ((x,i,v), (p,l,v), (p,i,w)):
            err = dist(mul(X[a],Z[c]), Y[b])
            assert err <= 4
            stats['nonzero cell errors'] += (err != 0)
        assert dist(Z[w], mul(Z[v],D[i])) <= 8
        assert dist(Z[w], mul(E[x],Z[v])) <= 8
        left = mul(Y[l], inv(Y[i]))
        right = mul(X[p], inv(X[x]))
        assert dist(left,right) <= 8
        assert dist(conj(Y[i],inv(d0)),D[i]) <= 16
        assert dist(conj(X[x],inv(d0)),E[x]) <= 24
        stats['wrong order detected'] += dist(mul(D[i],Z[v]),Z[w]) > 8
        assert v not in L[i] and w not in L[i].values()
        L[i][v] = w
        counts[v,w] += 1
        records.append((i,x,v,w))
    for i,x,v,w in records:
        assert counts[v,w] <= sum(dist(D[i],d) <= 16 for d in D.values())
        assert counts[v,w] <= sum(dist(E[x],e) <= 16 for e in E.values())
    stats['records'] += len(records)
    words, classes, projections = Counter(), defaultdict(dict), Counter()
    retained = 0
    for a,b in product(group, repeat=2):
        mask = L[a].keys() & L[b].keys()
        f = {L[a][v]:L[b][v] for v in mask}
        R = quotient(D[a],D[b])
        for x,y in f.items():
            assert dist(Z[y],mul(Z[x],R)) <= 16
            stats['shifts'] += 1
        for x,y in product(f, repeat=2):
            words[x,y,f[x],f[y]] += 1
        if 2*len(f)*n**3 < len(records)**2:
            continue
        retained += len(f)
        for x,y in f.items():
            assert classes[R[0]].setdefault(x,y) == y
        for x,y in product(f, repeat=2):
            projections[R[0],x,y] += 1
    e = len(records)
    assert 2*retained*n >= e**2
    assert len(classes)*e**2 <= 2*n**5
    assert 4*sum(projections.values())*n**4 >= e**4
    octa = sum(k*k for k in words.values())
    assert sum(k*k for k in projections.values()) <= octa
    assert 32*octa*n**15 >= e**10
    weights = Counter()
    for a,b in product(group, repeat=2):
        weights[quotient(D[a],D[b])[0]] += len(L[a].keys() & L[b].keys())
    for k in range(1,len(weights)+1):
        mass = sum(v for _,v in weights.most_common(k))
        assert mass**4 <= octa*k*n**6
        counts_key = 'quotient list bounds'
        stats[counts_key] += 1
    stats['classes'] += len(classes)
    stats['boards'] += 1


for d in (3,4):
    for iteration in range(24):
        board(d,iteration)
assert stats['wrong order detected'] and stats['nonzero cell errors']
print(dict(stats))
