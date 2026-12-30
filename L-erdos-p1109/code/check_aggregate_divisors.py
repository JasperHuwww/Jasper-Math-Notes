"""Exact finite checks of the pair-statistic and signed mixture calculations."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod
from random import Random


def subsets(a, d):
    for k in range(min(len(a), d) + 1):
        yield from combinations(a, k)


def assignments(a, d):
    for s in subsets(a, d):
        for t in product((1, 2), repeat=len(s)):
            yield tuple(zip(s, t))


def invert(b):
    ans = Counter()
    for a, val in b.items():
        for r in subsets(a, len(a)):
            ans[r] += (-1)**(len(a)-len(r))*val
    assert min(ans.values()) >= 0 and sum(ans.values()) == 1
    rev = Counter()
    for a, val in ans.items():
        for r in subsets(a, len(a)):
            rev[r] += val
    assert rev == b
    return ans


def local_count(p):
    return p*p-1


def single_block(primes, listed, d):
    left = tuple(p for p in primes if p not in listed)
    n, m = len(left), len(primes)
    assert n >= d
    tau = F(2, min(map(local_count, primes)))
    z, b, targets = {}, {}, {}
    for t in subsets(left, d):
        targets[t] = tau**len(t)*prod(map(local_count, t))*F(comb(m,len(t)), comb(n,len(t)))
        z[t] = sum((-1)**(len(t)-len(s))*targets[s] for s in subsets(t, d))
        assert z[t] >= 1
        b[t] = z[t]/prod(local_count(p)//2-1 for p in t)
    law = invert(b)
    totals = Counter()
    for t in targets:
        value = sum(mass*prod(local_count(p)//2 for p in t if p in r) for r, mass in law.items())
        assert value == targets[t]
        totals[len(t)] += value/prod(map(local_count, t))
    assert all(totals[j] == comb(m,j)*tau**j for j in range(d+1))
    return len(law)


def add_one(poly, col, x, y, d):
    out = poly.copy()
    for e, val in poly.items():
        if sum(e) < d:
            for i, c in ((2*col,x), (2*col+1,y)):
                z = list(e)
                z[i] += 1
                out[tuple(z)] += val*c
    return out


def remove_one(poly, col, y, d):
    out = Counter()
    for e, val in poly.items():
        z = list(e)
        for h in range(d-sum(e)+1):
            out[tuple(z)] += val*(-y)**h
            z[2*col+1] += 1
    return out


def signed_blocks(blocks, listed, d, perturb=False):
    primes = tuple(p for block in blocks for p in block)
    active = tuple(p for p in primes if p not in listed)
    blockof = {p: j for j, b in enumerate(blocks) for p in b}
    n = [len(set(b)-set(listed)) for b in blocks]
    assert min(n) >= d
    tau = F(1000*d, min(map(local_count, primes)))
    assert 3*tau < 1
    zero = (0,)*(2*len(blocks))
    target = Counter({zero: F(1)})
    for p in primes:
        target = add_one(target, blockof[p], tau, tau, d)
    if perturb:
        rng = Random(1109)
        for e in target:
            if e != zero:
                target[e] += rng.choice((-1,1))*tau**d/10**4
    quot = target
    for p in listed:
        quot = remove_one(quot, blockof[p], F(2,local_count(p)), d)
    vals, prob, profiles = {}, {}, {}
    for a in assignments(active, d):
        e = list(zero)
        for p, q in a:
            e[2*blockof[p]+q-1] += 1
        v = prod(comb(n0, x)*comb(n0-x, y) for n0,x,y in zip(n, e[::2], e[1::2]))
        vals[a] = quot[tuple(e)]/v
        profiles[a] = e
    for a, e in profiles.items():
        # Expand the product of P or Q using the affine type transformation.
        coeffs = []
        for p, t in a:
            h = local_count(p)
            coeffs.append(((1,F(2*h,h-2)),(2,F(2,h-2)),(0,F(-2,h-2))) if t == 1 else ((2, F(1)),))
        prob[a] = sum(prod(c for _, c in row)*vals[tuple((p,t) for (p,_),(t,_) in zip(a,row) if t)]
                      for row in product(*coeffs))
        g = tau**len(a)*prod(F(comb(len(b),x+y),comb(n0,x+y))
                             for b,n0,x,y in zip(blocks,n,e[::2],e[1::2]))
        base = 2**sum(t == 1 for p,t in a)*g
        assert F(9,10)*base < prob[a] < F(11,10)*base
    law = invert(prob)
    total = Counter()
    for a, weight in law.items():
        types = dict(a)
        poly = Counter({zero: F(1)})
        for p in primes:
            if p in listed:
                u, v = 0, F(2,local_count(p))
            elif p not in types:
                u, v = F(1,local_count(p)), 0
            elif types[p] == 1:
                u, v = F(1,2), 0
            else:
                u, v = 0, 1
            poly = add_one(poly, blockof[p], u, v, d)
        for key, val in poly.items():
            total[key] += weight*val
    assert total == target
    return len(law), len(total)


def integer_mixture():
    # At finite N solve the actual one-block first-order system exactly.
    # Require the list bits at p=3 to agree, compare two possible booster primes.
    n = 25000
    squarefree = bytearray(b'\x01')*(n+1)
    for k in range(2, int(n**0.5)+1):
        for i in range(k*k,n+1,k*k):
            squarefree[i] = 0
    allw = [i for i in range(1,n+1,4) if squarefree[i]]
    def column(vertices,p,t):
        parts = {}
        for i in vertices:
            r = i%(p*p)
            label = (0,min(r,p*p-r),r)[t]
            parts.setdefault(label,[]).append(i)
        assert min(map(len,parts.values())) > 2
        a, b = 0, 0
        for group in parts.values():
            for q in (5,7):
                counts = Counter(j%(q*q) for j in group)
                a += F(sum(v*counts[-x%(q*q)] for x,v in counts.items()),len(group)-1)
                b += F(sum(v*(v-1) for v in counts.values()),len(group)-1)
        return a/len(vertices), b/len(vertices)
    checks = 0
    for bits in product((-1, 1), repeat=4):
        v = [i for i in allw if i%9 in {(j*t)%9 for j,t in enumerate(bits,1)}]
        for p in (5,7):
            (x,y),(a,b),(c,d) = [column(v,p,t) for t in (0,1,2)]
            dx,dy = F(1,8)-x,F(1,4)-y
            det = (a-x)*(d-y)-(c-x)*(b-y)
            first = (dx*(d-y)-dy*(c-x))/det
            second = (dy*(a-x)-dx*(b-y))/det
            assert min(1-first-second, first, second) > 0
            assert x+first*(a-x)+second*(c-x) == F(1,8)
            assert y+first*(b-y)+second*(d-y) == F(1,4)
            checks += 1
    return checks


if __name__ == "__main__":
    p = (1009,1013,1019,1021,1031,1033,1039,1049,1051,1061)
    print("single-block mixture masses", sum(single_block(p[:6], t, 3) for t in subsets(p[:6], 2)))
    reports = [signed_blocks((p[:4],p[4:8]), t, 2, odd)
               for t in ((),(1009,),(1009,1013),(1009,1031),(1009,1013,1031,1033))
               for odd in (False,True)]
    reports += [signed_blocks((p[:5],p[5:]),(1009,1013,1033,1039),3,odd) for odd in (False, True)]
    print("signed masses and coefficients", tuple(map(sum,zip(*reports))))
    print("finite interval exact mixtures", integer_mixture())

