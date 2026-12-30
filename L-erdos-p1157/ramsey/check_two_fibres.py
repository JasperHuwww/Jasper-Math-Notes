"""Finite tests of the mixed matrix normalizations in two-fibres.md."""
from collections import Counter, defaultdict
from math import sqrt
from random import Random

from check_anchor_walk import dot, frame
from check_masked_tests import project


def singular(cols, n):
    if not cols:
        return [0.]
    mass = sum(dot(x, x) for x in cols)
    if mass < 1.e-20:
        return [0.]
    r = sqrt(mass/(n*len(cols)))
    v, _ = frame([[a/r for a in x] for x in cols], n)
    return [sqrt(max(0., t*n))*r for t in v if abs(t) > 1.e-10] or [0.]


def blocks(obs, which):
    out = defaultdict(list)
    for a,b,c,i in obs:
        key = {'a':(a,b), 'c':c, 'd':(b,c)}[which]
        out[key].append((a,b,c,i))
    return out


def trial(rng, n, cnt):
    J = range(n)
    obs = []
    for b in J:
        for i in J:
            perm = list(J)
            rng.shuffle(perm)
            for a,c in enumerate(perm):
                if rng.random() < (.48 if c else .86):
                    obs.append((a,b,c,i))
    assert len({(b,a,i) for a,b,c,i in obs}) == len(obs)
    assert len({(b,c,i) for a,b,c,i in obs}) == len(obs)
    cnt['proper records'] += len(obs)
    active = [[rng.randrange(2) for _ in J] for b in J]
    g = [[rng.choice([-1, 1]) for _ in J] for c in J]
    L = {z:[rng.uniform(-1, 1)*u for u in active[z[1]]] for z in obs}
    X = {z:[rng.uniform(-3, 5) for j in J] for z in obs}
    weight = {z:rng.uniform(-1, 1) for z in obs}
    mass = lambda a: sum(dot(x,x) for x in a.values())/n**4
    pair = sum(dot(X[z], L[z]) for z in obs)/n**4
    dst = [[[0.]*n for i in J] for b in J]
    for z in obs:
        a,b,c,i=z
        for p in J:
            dst[b][i][p] += weight[z]*X[z][p]*active[b][p]/n
    nuclear = sum(sum(singular(cols,n))**2 for cols in dst)/n**3
    assert sum(dot(x,x) for cols in dst for x in cols)/n**3 <= mass(X)+1.e-8
    for side in ['a', 'c']:
        nr = op = en = 0.
        for key, group in blocks(obs,side).items():
            cols = [X[z] for z in group]
            values = singular(cols,n)
            nr += sum(values)**2/n**4
            en += dot(values,values)/n**4
            low = [L[z] for z in group]
            largest = max(singular(low,n))
            op += largest**2/n**4
            if side=='c':
                k = rng.randint(1,n)
                v = frame([[rng.choice([-1,1]) for j in J] for t in J],n)[1]
                Y = [[a*b for a,b in zip(col,g[key])] for col in low]
                assert sum(dot(x,x) for x in project(Y,v[:k])) <= k*largest**2+1.e-7
                chunks = [[X[z] for z in group if z[1]==b] for b in J]
                assert sum(sum(singular(x,n))**2 for x in chunks) <= sum(values)**2+1.e-7
                cnt['nuclear splitting'] += 1
            else:
                sel=rng.sample(low,rng.randint(1,len(low)))
                mu=[sum(row)/len(sel) for row in zip(*sel)]
                assert dot(mu,mu)*len(sel) <= largest**2+1.e-8
                cnt['root means'] += 1
        assert abs(en-mass(X))<1.e-7
        assert pair**2 <= nr*op + 1.e-7
        assert nuclear <= nr+1.e-7
        cnt['dual and compressed bounds'] += 1


if __name__ == '__main__':
    rng = Random(23012026)
    cnt = Counter()
    for n in range(2, 9):
        for j in range(5):
            trial(rng,n,cnt)
    print(dict(cnt))

