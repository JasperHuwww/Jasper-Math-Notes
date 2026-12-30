"""Exact path-range.md tests on pair laws. No host construction."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(1157670)
stats = Counter()


def avg(values):
    seq = list(values)
    return sum(seq, F(0))/len(seq)


def certificate():
    lo, hi = F('1.41421356'), F('1.41421357')
    assert lo**2 < 2 < hi**2
    k = (5-3*hi)/2
    c = (1+hi)/2
    alpha = (c+k)/(1+k)
    assert c > 1 and k > 0
    assert F(1,8) + F(3,16)*alpha < F('.340667') < F(3,8)
    print("rational upper bound", F(1,8) + F(3,16)*alpha)
    for i, j, l in product(range(17), repeat=3):
        p, q, d = (F(a,16) for a in (i,j,l))
        slack = d+p*q-d*(p+q)
        assert slack == (1-d)*p*q+d*(1-p)*(1-q)
        assert slack >= p*(1-p)*q*(1-q)
        stats['slacks'] += 1


def trial(n, mode):
    # The centre cell is (r,b,t) in a full cyclic Latin square with t=r+b.
    # A fresh s determines A and C, so all three incident pair laws are exact.
    domain = range(n)
    triples = list(product(domain, repeat=3))
    pairs = list(product(domain, repeat=2))
    t = lambda r, b: (r+b) % n
    a = lambda r, b, s: (t(r,b)-s) % n
    perm = list(domain)
    rng.shuffle(perm)
    if mode == 'symbol':
        w = {(r,b,s): F(perm[t(r,b)] < n//4) for r,b,s in triples}
    elif mode == 'labels':
        w = {(r,b,s): F(perm[b] < n//2 <= perm[s]) for r,b,s in triples}
    elif mode == 'binary':
        w = {k: F(rng.randrange(4) == 0) for k in triples}
    else:
        w = {k: F(rng.randrange(9),8) for k in triples}
    e = avg(w.values())
    d = e*(1-e)
    x = {(r,b): avg(w[r,b,s] for s in domain) for r,b in pairs}
    f = {p: v-e for p,v in x.items()}
    row = {r: avg(f[r,b] for b in domain) for r in domain}
    lab = {b: avg(f[r,b] for r in domain) for b in domain}
    sym = {z: avg(f[(z-b)%n,b] for b in domain) for z in domain}
    v = avg(y*y for y in f.values())
    b2 = avg(row[i]**2+sym[i]**2 for i in domain)
    l2 = avg(lab[i]**2 for i in domain)
    z2 = v-b2-l2
    assert z2 == avg((f[r,b]-row[r]-lab[b]-sym[t(r,b)])**2 for r,b in pairs)
    res = {(r,b,s): w[r,b,s]-x[r,b] for r,b,s in triples}
    s0 = {(r,b,s): f[a(r,b,s),s]+f[r,s] for r,b,s in triples}
    u = {(r,b,s): row[r]+sym[t(r,b)] for r,b,s in triples}
    h = avg(w[k]*(s0[k]+2*e) for k in triples)
    assert avg(res[k]**2 for k in triples) == d-v-avg(j*(1-j) for j in w.values())
    assert avg((s0[k]-u[k])**2 for k in triples) == 2*v+2*l2-b2
    assert h-2*e*e == b2+avg(res[k]*(s0[k]-u[k]) for k in triples)
    assert (h-2*e*e-b2)**2 <= (d-v)*(2*v+2*l2-b2)
    assert h <= e+e*e+l2-(d-v)**2
    if mode == 'symbol':
        assert h == e+e*e
    if mode == 'labels':
        assert h == 0
    stats[mode] += 1
    stats['triples'] += n**3


if __name__ == '__main__':
    certificate()
    for n in (4,5,6,8):
        for mode in ('symbol', 'labels', 'binary', 'fractional'):
            for _ in range(10):
                trial(n, mode)
    print(stats)
