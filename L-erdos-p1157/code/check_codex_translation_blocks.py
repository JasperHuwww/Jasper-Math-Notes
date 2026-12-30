"""Reference bins, block sizes and local triangles, with actual opposite errors."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(1157315)
stats = Counter()


def mul(x,y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def bins(R, H, n):
    counts = Counter(R.values())
    R = {k:z for k,z in R.items() if counts[z] >= H}
    if not R:
        return
    m = len(R)
    V, W = defaultdict(dict), defaultdict(dict)
    di, dj = Counter(), Counter()
    for (i,j),(v,w) in R.items():
        assert i not in V[v] and j not in W[v]
        V[v][i], W[v][j] = w, w
        di[i] += 1
        dj[j] += 1
    mass = Counter()
    for i,j in R:
        for v in V:
            if i in V[v]:
                for u in W:
                    if j in W[u]:
                        mass[v,u] += 1
    assert sum(mass.values()) == sum(di[i]*dj[j] for i,j in R)
    (v,u),survived = mass.most_common(1)[0]
    assert survived*32*n**4 >= m**3
    I,J = V[v], W[u]
    s,t = Counter(I.values()), Counter(J.values())
    assert min(min(s.values()), min(t.values())) >= H
    blocks, bya, byb = defaultdict(dict), {}, {}
    for (i,j),(z,w) in R.items():
        if i not in I or j not in J:
            continue
        a,b = I[i],J[j]
        assert bya.setdefault((a,z),(w,b)) == (w,b)
        assert byb.setdefault((b,z),(w,a)) == (w,a)
        blocks[a,b][i,j] = z
    assert sum(map(len,blocks.values())) == survived
    costs = [0,0,0]
    kept = 0
    for (a,b),block in blocks.items():
        zsize = len(set(block.values()))
        areas = s[a]*t[b],s[a]*zsize,t[b]*zsize
        assert len(block) <= min(areas)
        for k,r in enumerate(areas):
            costs[k] += r
        if len(block)*192*n**6 < m**3*max(areas):
            continue
        kept += len(block)
        iz = {(i,z):j for (i,j),z in block.items()}
        jz = {(j,z):i for (i,j),z in block.items()}
        assert len(iz) == len(jz) == len(block)
        for (i,z),j in iz.items():
            for k in J:
                if (i,k) not in block or (k,z) not in jz:
                    continue
                q = jz[k,z]
                assert R[i,j] == R[q,k]
                # The (k,z) edge gives both tests for the original record.
                stats['block triangles'] += 1
                stats['non-generating'] += k != j
        stats['blocks'] += 1
        stats['large blocks'] += H >= 3
    assert max(costs) <= n*n
    assert kept*64*n**4 >= m**3
    stats['bin choices'] += 1


def trial(r,prob):
    group = list(permutations(range(r)))
    n = len(group)
    L = {(x,v):mul(x,v) for x,v in product(group,repeat=2) if rng.random()<prob}
    P = {(x,i):v for (x,v),i in L.items()}
    T = {(v,i):x for (x,v),i in L.items()}
    records = defaultdict(dict)
    angles = Counter()
    for (x,i),v in P.items():
        for p in group:
            if (p,i) not in P:
                continue
            w = P[p,i]
            a,b = (p,v) in L,(x,w) in L
            if a == b:
                angles[int(a)] += 1
            if a and not b:
                d = mul(p,inv(x))
                records[d][i,x] = v,w
    real = sum((x,i) in P and (v,i) in T for x,v in L for i in group)
    d2 = sum(v*v for v in Counter(L.values()).values())
    assert angles[0]-angles[1] == d2-2*real
    for d,part in records.items():
        for H in (1,2,3,4):
            bins(part,H,n)
    # Also test the whole relation, including positive crosses.
    for d in rng.sample(group,min(4,n)):
        R = {}
        for i,x in product(group,repeat=2):
            v = mul(inv(x),i)
            w = mul(inv(mul(d,x)),i)
            R[i,x] = v,w
        bins(R,3,n)
    stats['boards'] += 1


if __name__ == '__main__':
    for r in (3,4):
        for p in (.45,.62,.75,.9):
            for _ in range(3):
                trial(r,p)
    assert min(stats.values()) > 0
    print(dict(stats))
