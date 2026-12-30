"""Finite accounting for three marked cells, with arbitrary global extensions."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(1157313)
stats = Counter()


def mul(x, y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def trial(degree, iteration):
    group = list(permutations(range(degree)))
    n = len(group)
    # The metric is 1024 times the discrete metric plus central absolute error.
    # Noise in [-1,1] keeps all marked errors <= 3 < 4.
    X, Y, Z = ({g: rng.randrange(-1, 2) for g in group} for _ in range(3))
    mark = set()
    P, T, cells = {}, {}, {}
    for x, v in product(group, repeat=2):
        i = mul(x,v)
        if rng.random() < .25 + .07*(iteration % 9):
            mark.add((x,i,v))
            P[i,x], T[i,v], cells[x,v] = v, x, i
            assert abs(X[x]+Z[v]-Y[i]) <= 4
    # Extra labels at global positions can violate the metric relation.
    for _ in range(n*n//2):
        x,i,v = (rng.choice(group) for _ in range(3))
        if (x,v) in cells or (i,x) in P or (i,v) in T:
            continue
        P[i,x], T[i,v], cells[x,v] = v, x, i
        stats['nonmetric'] += i != mul(x,v)
    angles = Counter()
    for (i,x),v in P.items():
        for p in group:
            if (i,p) in P:
                a, b = (p,v) in cells, (x,P[i,p]) in cells
                if a == b:
                    angles[int(a)] += 1
    raw = defaultdict(list)
    for x,i,v in mark:
        for p in group:
            w, l = P.get((i,p)), cells.get((p,v))
            if (p,l,v) in mark and (p,i,w) in mark:
                stats['corners'] += 1
                if (x,w) not in cells:
                    raw[x,p].append((i,l,v,w))
    pairs = {(x,p) for x,p in raw if len(raw[x,p]) >= 1 + (iteration % 3)}
    rp, lp = defaultdict(dict), defaultdict(dict)
    rec, centres, seen = defaultdict(dict), {}, defaultdict(set)
    cl = {}
    for x,p in sorted(pairs):
        d = mul(p,inv(x))
        cl[x,p] = d
        centre = centres.setdefault(d,X[p]-X[x])
        assert abs(centre-X[p]+X[x]) < 64
        assert rp[d].setdefault(x,p) == p
        for i,l,v,w in raw[x,p]:
            assert mul(l,inv(i)) == d and abs(Y[l]-Y[i]-centre) < 72
            assert lp[d].setdefault(i,l) == l
            assert w == mul(v,mul(inv(l),i)) == mul(mul(inv(p),x),v)
            assert (i,x) not in rec[d]
            rec[d][i,x] = (v,w)
            for pair in [(0,i,v),(1,i,w),(2,x,v),(3,x,w)]:
                assert pair not in seen[d]
                seen[d].add(pair)
    assert len(centres)*(1 + iteration%3) <= n*n
    charges = [set(), set()]
    for d,records in rec.items():
        assert len(set(rp[d].values())) == len(rp[d])
        assert len(set(lp[d].values())) == len(lp[d])
        stats['classes'] += 1
        stats['repeated-key incidences'] += sum(h for h in Counter(records.values()).values() if h>1)
        for (i,x),(v,w) in records.items():
            p,l = rp[d][x],lp[d][i]
            assert (p,v) in cells and (x,w) not in cells
            for k,pk in rp[d].items():
                if (i,k) not in records or (pk,v) not in cells or (k,w) in cells:
                    continue
                vk = P[i,k]
                assert vk == P[l,pk]
                a = int((p,vk) in cells)
                if a:
                    key = (l,p,pk,i)
                    v0, vk0 = P[l,p],P[l,pk]
                    x0,k0 = T[i,v0],T[i,vk0]
                else:
                    key = (i,p,k,l)
                    vk0 = P[i,k]
                    v0 = P[l,p]
                    x0,k0 = T[i,v0],k
                    assert T[l,vk0] == pk
                assert (v0,vk0,x0,k0,P[i,p],cl[x0,p]) == (v,vk,x,k,w,d)
                assert key not in charges[a]
                charges[a].add(key)
                stats['charge '+str(a)] += 1
                stats['off diagonal '+str(a)] += x != k
    for a in range(2):
        assert len(charges[a]) <= n*angles[a]
    stats['boards'] += 1


if __name__ == '__main__':
    for degree, repeats in ((3,40),(4,30)):
        for t in range(repeats):
            trial(degree,t)
    assert min(stats['off diagonal '+str(a)] for a in range(2)) > 0
    print(dict(stats))
