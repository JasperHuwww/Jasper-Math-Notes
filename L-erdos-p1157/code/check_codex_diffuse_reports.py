"""Exact weighted checks for diffuse-reports.md with angular errors."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

stats = Counter()
rng = Random(1157346)


def constants():
    a, gamma = Q(133, 200), Q(21, 40)
    delta = a-gamma-(1+a-2*gamma)/60
    assert delta > 0 and delta**2 > 5*a*(2-3*a)
    s = t = Q(1)
    for i in range(1, 10):
        t *= Q(3, i)
        s += t
    assert s > 20
    print("squared margin", delta**2-5*a*(2-3*a))
    for k in range(6):
        g = Q(10+k, 20)
        for i in range(21):
            for j in range(21-i):
                x, y = Q(i, 20), Q(j, 20)
                v, d = x-y, x+y
                if d-v*v <= g*(1-v*v):
                    P = max(0, a-g-(1-g)*v)
                    assert (d-a+(1-a)*v)**2 >= ((1+v)*P)**2
                    stats["variance comparisons"] += 1
                if v != -1 and x == (1+v)/3:
                    assert (d-v*v)/(1-v*v) == (2-3*v)/(3*(1-v))
                    stats["saturated ratios"] += 1


def channel():
    ids = list(range(8))
    tips = list(range(13))
    prior = [rng.randrange(1, 15) for i in ids]
    prior = [Q(t, sum(prior)) for t in prior]
    counts = [[rng.randrange(16) for i in tips] for s in ids]
    ch = [[Q(t, sum(row)) for t in row] for row in counts]
    marg = [sum(prior[i]*ch[i][w] for i in ids) for w in tips]
    cutoff = rng.randrange(2, 6)
    cond = [[prior[i]*ch[i][w]/marg[w] for w in tips] for i in ids]
    new = []
    for i in ids:
        retain = [cond[i][w]*cutoff <= 1 for w in tips]
        kept = sum(ch[i][w] for w in tips if retain[w])
        assert sum(marg[w] for w in tips if not retain[w]) <= cutoff*prior[i]
        if not kept:
            return
        new.append([ch[i][w]/kept if retain[w] else 0 for w in tips])
    stats["channels"] += 1
    cap = max(new[i][w]/ch[i][w] for i, w in product(ids, tips) if ch[i][w])
    for i in ids:
        assert sum(new[i]) == 1
    for w in tips:
        mass = sum(prior[i]*new[i][w] for i in ids)
        if mass:
            assert max(prior[i]*new[i][w] for i in ids)*cutoff <= cap*marg[w]
            stats["normalized posterior caps"] += 1
        if mass != marg[w]:
            stats["altered tip probabilities"] += 1
    # Compare the first two moments of a conditional test on the positive part.
    test = [rng.choice((-1, 1)) for w in tips]
    chosen = set(rng.sample(ids, 4))
    m1 = m2 = prob = Q(0)
    for w in tips:
        mass = sum(prior[i]*new[i][w] for i in ids)
        if mass and test[w] == 1:
            eta = sum(prior[i]*new[i][w] for i in chosen)/mass
            m1 += mass*eta
            m2 += mass*eta**2
            prob += mass
    assert m1 == sum(prior[i]*new[i][w] for i in chosen for w in tips if test[w] == 1)
    assert (m1-Q(2, 3)*prob)**2 <= prob*(m2-Q(4, 3)*m1+Q(4, 9)*prob)


def paired(n):
    ids = list(range(n))
    images = [rng.sample(ids, n) for i in ids]
    P = [{x: p[x] for x in ids if rng.random() < .75} for p in images]
    T = [{y: x for x, y in p.items()} for p in P]
    b = rng.choice(ids)
    V = set(rng.sample(list(P[b]), len(P[b])//2))
    weights = [rng.randrange(1, 9) for _ in ids]
    den = sum(weights)
    labels = [set(x for x in V if x in P[i] and P[b][x] in T[i]) for i in ids]
    union_bound = 0
    for axis in (0, 1):
        maps = P if axis == 0 else T
        moved = [{maps[i][x if axis == 0 else P[b][x]]: x for x in labels[i]}
                 for i in ids]
        region = set(ids)-set(T[b] if axis == 0 else P[b])
        loads = {t: sum(weights[i] for i in ids if t in moved[i]) for t in region}
        common = sum(k*k for k in loads.values())
        assert common*len(region) >= sum(loads.values())**2
        counted = misses = errors = 0
        for i, j in product(ids, repeat=2):
            for t in set(moved[i]) & set(moved[j]) & region:
                first, second = moved[i][t], moved[j][t]
                if axis:
                    first, second = P[b][first], P[b][second]
                cost = weights[i]*weights[j]
                counted += cost
                if first in maps[j] and second in maps[i]:
                    errors += cost
                else:
                    misses += cost
                stats["ordered input comparisons"] += 1
        assert common == counted == misses+errors
        charge = sum(weights[i]*weights[j] for i, j in product(ids, repeat=2)
                     for x in labels[i] if (x if axis == 0 else P[b][x]) not in maps[j])
        assert misses <= 2*charge
        union_bound += charge
    eta = {x: sum(weights[i] for i in ids if x in labels[i]) for x in V}
    rho = {x: sum(weights[i] for i in ids if x not in P[i] and P[b][x] not in T[i])
           for x in V}
    assert union_bound == sum(eta[x]*(den-eta[x]+rho[x]) for x in V)
    stats["weighted charges"] += 1


constants()
for _ in range(300):
    channel()
    paired(rng.randrange(5, 12))
assert stats["altered tip probabilities"] and stats["ordered input comparisons"]
print(dict(stats))
