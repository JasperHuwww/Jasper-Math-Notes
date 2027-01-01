"""Exact slice and physical checks for signature-slices.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

from check_shared_pin import tables


stats = Counter()


def check_table(n, T):
    F = {(x, y) for x, y, z in T}
    G = {(x, z) for x, y, z in T}
    R = range(n)
    S = sum((x, y) in F and (x, z) in G for a, y, z in T for x in R)
    e = 2*S + n*max(n*n-2*len(T), 0)  # denominator 2*n^3
    k = 3
    total = 0
    for sample in product(R, repeat=k):
        U = [sum(1 << i for i, x in enumerate(sample) if (x, y) in F) for y in R]
        V = [sum(1 << i for i, x in enumerate(sample) if (x, z) not in G) for z in R]
        b, good = [0]*k, []
        for i, x in enumerate(sample):
            for a, y, z in T:
                if x != a:
                    continue
                if U[y] ^ V[z] == (1 << i):
                    good.append((x, y, z))
                else:
                    b[i] += 1
        total += sum(b)
        for A in (Counter(U), Counter(V)):
            for i, j in combinations(range(k), 2):
                charge = sum(abs(A[t | (1 << i)]-A[t | (1 << j)]) for t in range(1 << k)
                             if not t & ((1 << i) | (1 << j)))
                assert charge <= 2*(b[i]+b[j])
                stats["transpositions"] += 1
        for (x, y, z), (s, u, v) in combinations(good, 2):
            if y == u:
                assert (s, z) not in G and (x, v) not in G
            if z == v:
                assert (s, y) not in F and (x, u) not in F
        for four in combinations(good, 4):
            assert sum(len(set(axis)) for axis in zip(*four)) > 7
            stats["four-sets"] += 1
        stats["lists"] += 1
    assert total*n**3 <= n**(k+1)*k*(k-1)*e
    stats["tables"] += 1


def check_polys():
    # Unstandardized centered symmetric sums avoid square roots.
    for law in ((1, 2, 3, 5), (1, 1, 1, 1), (2, 5, 1, 0), (0, 3, 3, 2)):
        P = {v: Q(a, sum(law)) for v, a in zip(product((-1, 1), repeat=2), law)}
        m = [sum(p*v[i] for v, p in P.items()) for i in range(2)]
        cov = sum(p*(v[0]-m[0])*(v[1]-m[1]) for v, p in P.items())
        counts = Counter({(0, 0): Q(1)})
        for k in range(1, 8):
            nxt = Counter()
            for (s, t), w in counts.items():
                for (i, j), p in P.items():
                    nxt[s+(i+1)//2, t+(j+1)//2] += p*w
            counts = nxt
            R = range(k+1)
            E = {(a, t, h): sum(comb(t, j)*comb(k-t, h-j)*(1-m[a])**j*(-1-m[a])**(h-j)
                              for j in range(h+1))
                 for a in range(2) for t, h in product(R, repeat=2)}
            for h, l in product(R, repeat=2):
                val = sum(w*E[0, s, h]*E[1, t, l] for (s, t), w in counts.items())
                assert val == (comb(k, h)*cov**h if h == l else 0)
                stats["centered identities"] += 1
            if k == 2:
                stats["nonzero uncentered cross terms"] += int(m[0]*m[1] != 0)


if __name__ == "__main__":
    check_polys()
    for n, T in tables():
        check_table(n, T)
    print(sorted(stats.items()))
