"""Direct checks of the finite inequalities in sampled-angles.md."""
from collections import Counter
from itertools import product
from math import ceil, exp
from random import Random

from check_codex_pivots import partial_latin

EPS = 1e-8


def mean(v):
    return sum(v) / len(v)


def test(n, e, groups, masks, stats, exact=False):
    v = range(n)
    tau = 0.25
    A = 0.7
    l = 1.0 if n <= 3 else 1.5
    HT = {(z,s) for x,s,z in e}
    M = {s:B for G,B in zip(groups,masks) for s in G}
    d = sum(((z,s) in HT)-0.5 for s,B in M.items() for z in B)
    Q = sum(x == y and (w,s) in HT and (z,t) in HT
            for x,s,z in e for y,t,w in e)
    U = C = left = raw = r2 = t2 = sh = sf = tot = gain = 0
    kept = 0
    for G,B in zip(groups,masks):
        m = len(G)
        L = ceil(A*n/m)
        I = {(x,z):s for x,s,z in e if s in G and z in B}
        kept += len(I)
        occ = {(x,s) for (x,z),s in I.items()}
        p = [sum((x,s) in occ for s in G)/m for x in v]
        q = [sum((z,s) in HT for s in G)/m if z in B else 0 for z in v]
        U += sum(m*(2*q[z]-1)**2 for z in B)
        if m < l:
            continue
        if exact:
            weights = [0.0]*n
            for sample in product(v,repeat=L):
                cells = {}
                for s in G:
                    cells.setdefault(tuple((x,s) in occ for x in sample),[]).append(s)
                for z in B:
                    weights[z] += sum(len(c)*(2*mean([(z,s) in HT for s in c])-2*q[z])**2
                                      for c in cells.values())/n**L
            gain += sum(weights)
        for (x,z),s in I.items():
            if p[x] < tau:
                continue
            h = [2*((z,j) in HT)-1 for j in G]
            coeff = mean([(((x,j) in occ)-p[x])*(y-(2*q[z]-1)) for y,j in zip(h,G)])
            real = sum(y for y,j in zip(h,G) if (x,j) in occ)/(m*p[x])
            assert abs(real - (2*q[z]-1) - coeff/p[x]) < EPS
            raw += real
            left += 2*q[z]-1
            C += coeff/p[x]
            a2, b2 = p[x]*(1-p[x]), 1-(2*q[z]-1)**2
            r = coeff**2/a2 if a2 > 0 else 0
            t = coeff**2/b2 if b2 > 0 else 0
            r2 += r
            t2 += t/p[x]
            sh += (1-(1-m*q[z]/n)**L)*r/q[z]
            sf += 4*(1-(1-m*p[x]/n)**L)*t/p[x]
            tot += (1-p[x])/p[x]
            stats['retained triples'] += 1
    assert raw <= Q/(l*tau) + EPS
    assert abs(C+left-raw) < EPS
    assert C <= -d-U/2 + tau*n*n + len(groups)*l*n + Q/(l*tau) + EPS
    assert C*C <= r2*tot+EPS and tot <= n*len(M)-kept+EPS
    assert C*C <= t2*n*n + EPS
    assert sh+EPS >= (1-exp(-A))*r2
    assert sf+EPS >= 4*(1-exp(-A*tau))*t2
    if exact:
        assert gain >= sh-EPS
        stats['exact refinement averages'] += 1
    stats['masks'] += 1


def main():
    stats = Counter()
    rng = Random(501930)
    for n in range(1,4):
        for e in partial_latin(n):
            test(n, e, [list(range(n))], [set(range(n))], stats, True)
            if n > 1:
                test(n, e, [[0],list(range(1,n))], [{0},set(range(1,n))], stats)
    for n in range(4,17):
        v = range(n)
        for i in range(32):
            a,b = rng.sample(v,n),rng.sample(v,n)
            e = [(x,s,(a[x]+b[s]) % n) for x,s in product(v,repeat=2)
                 if rng.randrange(7) <= i%7]
            gs = [[] for _ in range(1+i%4)]
            for s in v:
                rng.choice(gs).append(s)
            groups = [G for G in gs if G]
            masks = [{z for z in v if rng.randrange(3)} for G in groups]
            test(n,e,groups,masks,stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
