"""Local exact tests of the finite part of upper-eight-eleven.md and its weighted variant.
All frequency comparisons use integers. Floating arithmetic only for isolated DFT checks.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, prod, isqrt, pi
from cmath import exp
from bisect import bisect_right
from random import Random


def primes(Q):
    return [p for p in range(Q//2+1, Q+1)
            if all(p % d for d in range(2, isqrt(p)+1))]


def labels(ps, delta):
    L = prod(ps)**2
    v = tuple((p, (delta*pow(L//p**2, -1, p**2)) % p**2) for p in ps)
    assert sum(a*(L//p**2) for p, a in v) % L == delta % L
    return v


def roots(a, p):
    return [x for x in range(p**2) if (x*x-a) % (p*p) == 0]


def check_product(Q, u, v, delta, m):
    p, a = u
    q, b = v
    x = roots(delta*pow(a*q**2, -1, p*p), p)
    y = roots(delta*pow(b*p**2, -1, q*q), q)
    assert len(x) == len(y) == 2
    mod = p*p*q*q
    residues = {(i+p*p*((j-i)*pow(p*p, -1, q*q) % (q*q))) % mod
                for i, j in product(x, y)}
    choices = {t for r in residues for t in range(r, Q**4+1, mod)}
    assert len(residues) == 4 and len(choices) <= 64 and m in choices
    return len(choices)


def dense(Q, N):
    ps = primes(Q)[-9:]
    counts = Counter()
    tuples = sampled = max_choices = 0
    for bases in combinations(ps, 6):
        L = prod(bases)**2
        lim = L//(2*N)
        for delta in range(-lim, lim+1):
            if not delta:
                continue
            v = labels(bases, delta)
            assert all(a % p for p, a in v)
            tuples += 1
            for i, j in combinations(range(6), 2):
                counts[v[i], v[j], delta] += 1
                if tuples % 97 == 1 and (i+j+tuples) % 5 == 0:
                    m = prod(bases)//(bases[i]*bases[j])
                    size = check_product(Q, v[i], v[j], delta, m)
                    sampled += 1
                    max_choices = max(max_choices, size)
    assert tuples > 0 and sampled and max(counts.values()) <= 64
    return tuples, sampled, max_choices


def circular_pairs(items, L, N):
    # Return distinct unordered neighbours, allowing for the cut at zero.
    freqs = [t for t, _ in items]
    doubled = freqs + [x+L for x in freqs]
    for i, t in enumerate(freqs):
        jmax = bisect_right(doubled, t+L//(2*N))
        for j in range(i+1, jmax):
            yield i, j % len(items), doubled[j]-t


def sweep(Q, N, unit_only=False, small=False):
    rng = Random(Q*N)
    ps = primes(Q)[-6 if small else -8:]
    L = prod(ps)**2
    # Deliberately plant a complete six-way resonance as well as imprimitive labels.
    seed = {p: set() for p in ps}
    for i, bases in enumerate([ps[-6:]] if small else [ps[-6:], ps[-6:], ps[:6]]):
        if prod(bases)**2 >= 2*N*(i+1):
            for p, a in labels(bases, i+1):
                seed[p].add(a)
    weights = {}
    for p in ps:
        V = seed[p]
        if not small:
            V.add(rng.randrange(1, p))
            if not unit_only:
                V.add(p)
        weights[p] = {}
        for x in sorted(V):
            weights[p][x] = weights[p][p*p-x] = rng.randrange(1, 5)
    scale = 14
    assert all(sum(w*w for w in W.values()) <= scale**2 for W in weights.values())
    triples = sorted((sum(a*(L//p**2) for p, a in t) % L, t)
                     for bases in combinations(ps, 3)
                     for t in product(*[[(p, a) for a in weights[p]] for p in bases]))
    assert len({f for f, _ in triples}) == len(triples)
    diag = sum(prod(weights[p][a]**2 for p, a in t) for _, t in triples)
    assert diag == sum(prod(sum(w*w for w in weights[p].values()) for p in B)
                       for B in combinations(ps, 3))
    assert diag <= comb(len(ps), 3)*scale**6
    edges = list(circular_pairs(triples, L, N))
    if small:
        brute = {(i, j) for i, j in combinations(range(len(triples)), 2)
                 if min(triples[j][0]-triples[i][0], L+triples[i][0]-triples[j][0])*2*N <= L}
        assert brute == {(min(i,j), max(i,j)) for i, j, _ in edges}
    assert edges
    counts = Counter()
    total = smoothed = paid = paid2 = 0
    for i, j, dist in edges:
        assert 0 < 2*N*dist <= L
        for plus, minus, d in ((j, i, dist), (i, j, -dist)):
            t, u = triples[plus][1], triples[minus][1]
            v = t + tuple((p, p**2-a) for p, a in u)
            bases = [p for p, _ in v]
            assert len(set(bases)) == 6 and all(a % p for p, a in v)
            ratio = L//prod(bases)**2
            assert d % ratio == 0 and labels(bases, d//ratio) == v
            w = [weights[p][a] for p, a in v]
            charge = 0
            for k in (0, 2, 4):
                counts[k, v[k], v[k+1]] += 1
                charge += (w[k]*w[k+1])**3
                paid2 += (w[k]*w[k+1])**2
            assert 3*prod(w) <= charge
            total += prod(w)
            smoothed += prod(w)*(L-2*N*abs(d))
            paid += charge
    cubic = sum(w**3 for W in weights.values() for w in W.values())
    quadratic = sum(w**2 for W in weights.values() for w in W.values())
    assert max(counts.values()) <= 64*24*(Q**12//(2*N))*2
    assert 0 <= smoothed <= total*L and 3*total <= paid <= 3*max(counts.values())*cubic**2
    assert paid2 <= 3*max(counts.values())*quadratic**2
    for bins in (2*N, 3*N, 5*N):
        rows = {}
        for f, t in triples:
            w = tuple(weights[p][a] for p, a in t)
            rows.setdefault(f*bins//L, []).append(w)
        # Exact majorant for the 2/3 power of the ordered off-diagonal mass.
        used = 0
        for row in rows.values():
            off = sum(map(prod, row))**2-sum(prod(x)**2 for x in row)
            charge2 = 0
            for x, y in combinations(row, 2):
                # The two directions need not have the same charge.
                for w in (x+y, y+x):
                    charge2 += sum((w[k]*w[k+1])**2 for k in (0, 2, 4))
            assert 27*off**2 <= charge2**3
            used += charge2
        assert used <= paid2
    return len(triples), 2*len(edges), max(counts.values())


def cyclic():
    # An actual set with squarefree sums. Direct reconstruction of every local DFT.
    A = [1, 5]
    assert all(all((a+b) % (d*d) for d in range(2, isqrt(a+b)+1)) for a in A for b in A)
    for p in (3, 5, 7, 11):
        u = p*p
        R = {a % u for a in A}
        assert not R.intersection({(-a) % u for a in R})
        phi = [1 if t in R else -len(R)/(u-len(R)) for t in range(u)]
        c = [sum(phi[t]*exp(-2j*pi*t*a/u) for t in range(u))/u for a in range(u)]
        assert abs(c[0]) < 1e-10
        assert abs(sum(abs(v)**2 for v in c)-len(R)/(u-len(R))) < 1e-10
        for n in range(u):
            assert abs(sum(c[a]*exp(2j*pi*a*n/u) for a in range(1, u))-phi[n]) < 1e-10
    for N in (2, 3, 7, 10):
        H = 4*N*5
        K = H//(2*N)
        coeff = [abs(sum(exp(2j*pi*n*j/H) for j in range(K)))**2/(H*K) for n in range(H)]
        assert all(w >= 2/(pi*pi*N)-1e-12 for w in coeff[:N+1])
        for r in range(H):
            assert abs(sum(coeff[n]*exp(2j*pi*r*n/H) for n in range(H))
                       -max(0, 1-min(r,H-r)/K)) < 1e-10
    # Nonempty crossing of the cut and two exact boundary ties.
    assert list(circular_pairs([(0,()), (3,()), (57,())], 60, 10)) == [(0,1,3), (2,0,3)]


if __name__ == "__main__":
    cyclic()
    for Q in (75, 120, 150, 180, 220):
        for multiplier in (1, 2):
            N = multiplier*Q**11
            print("Q factor | signed sextuples, CRT checks, max m | triples, ordered edges, max fibre | small",
                  Q, multiplier, dense(Q, N), sweep(Q, N), sweep(Q, N, small=True))
        print("unit part at N=Q^10", Q, sweep(Q, Q**10, unit_only=True))

