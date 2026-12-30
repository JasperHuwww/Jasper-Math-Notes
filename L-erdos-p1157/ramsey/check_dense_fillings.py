"""Exact finite checks of dense-fillings.md. No search for asymptotic thresholds."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd
from random import Random
from check_prism_chart import symmetric, quaternion

rng = Random(1157778)
stats = Counter()


def lcm(a, b):
    return (a//gcd(a, b))*b


def synchronize():
    for _ in range(120):
        k, s = rng.randrange(1, 5), rng.randrange(1, 12)
        degree = [rng.randrange(1, 9) for j in range(s)]
        length = [rng.randrange(k*a, 4*k*a+1) for a in degree]
        d = 1
        for a in degree:
            d = lcm(d, a)
        B = max(w*(d//a) for w, a in zip(length, degree))
        for w, a in zip(length, degree):
            p = [i for i in range(k) for _ in range(a)] + [-1]*(w-k*a)
            rng.shuffle(p)
            expanded = p*(d//a)+[-1]*(B-w*(d//a))
            assert len(expanded) == B and 4*k*d >= B
            assert all(expanded.count(i) == d for i in range(k))
            stats['padded'] += 1


def amplify(t):
    n = len(t)
    inv = [r.index(0) for r in t]
    for g, b, j in product(range(n), repeat=3):
        assert t[t[j][t[g][inv[b]]]][b] == t[j][g]
        if t[t[j][t[inv[b]][g]]][b] != t[j][g]:
            stats['wrong_order'] += 1
        stats['local_words'] += 1
    for _ in range(100):
        B = rng.randrange(2, 15)
        D = rng.randrange(1, B)
        s = rng.randrange(1, 10)
        a = rng.randrange(1, s+1)
        slots = [j < a for j in range(s)]
        rng.shuffle(slots)
        curves = []
        for active in slots:
            b = rng.randrange(n)
            for i in range(B):
                h = rng.randrange(n)
                if active:
                    curves.append(tuple(t[h][t[b][g]] for g in range(n)))
                elif i < D:
                    curves.append(tuple(t[t[h][t[g][inv[b]]]][b] for g in range(n)))
                else:
                    curves.append((t[h][b],)*n)
        assert sum(len(set(z)) == n for z in curves) == a*B+(s-a)*D
        assert all(len(set(z)) == 1 or list(z) == t[z[0]] for z in curves)
        stats['amplifications'] += 1


def law(rows):
    return Counter(zip(*rows))


def sample():
    for _ in range(100):
        l = rng.randrange(3, 10)
        m = rng.randrange(3, 12)
        w = [rng.randrange(5) for i in range(m)]
        rows = [rng.sample(w, m) for _ in range(l)]
        mu, diag = law(rows), law([w]*l)
        L = rng.randrange(5, 15)
        H = rng.randrange(3*L//4+1, L+1)
        total = Counter()
        for i in range(L):
            p = rng.sample(range(m), m)
            current = rows if i < H else [rng.choice(rows)]*l
            total.update(law([[r[j] for j in p] for r in current]))
        t = Q(1, 4)
        weight = (1-t)*L/H
        for v in set(total) | set(diag):
            assert weight*Q(total[v], L*m)+(1-weight)*Q(diag[v], m) == (
                (1-t)*mu[v]+t*diag[v])/m
            stats['scalar_atoms'] += 1
        assert sum(total.values()) == L*m


def translate():
    # Order-eight 2-group acting on four positions. Three selected translates plus base.
    pi = list(permutations(range(4)))
    G = [p for p in pi if (p[0]+2) % 4 == p[2] and (p[1]+2) % 4 == p[3]]
    assert len(G) == 8
    for a, b in product(G, repeat=2):
        assert tuple(a[i] for i in b) in G
    for _ in range(80):
        w = [rng.randrange(7) for _ in range(4)]
        moves = [G[0]]+rng.sample(G, rng.randrange(2, 8))
        rows = [[w[h.index(i)] for i in range(4)] for h in moves]
        for d in (0, 1):
            cnt = Counter()
            for u, i in product(G, range(4)):
                z = []
                for a in moves:
                    p = tuple(u[a[j]] if d else u[j] for j in range(4))
                    z.append(w[p.index(i)])
                cnt[tuple(z)] += 1
            base = law(rows if d else [w]*len(rows))
            assert cnt == Counter({v: len(G)*mass for v, mass in base.items()})
            stats['orbit_samples'] += len(G)*4


if __name__ == '__main__':
    synchronize()
    for G in (symmetric(3), quaternion(), symmetric(4)):
        amplify(G)
    assert stats['wrong_order']
    sample()
    translate()
    print(dict(stats))
