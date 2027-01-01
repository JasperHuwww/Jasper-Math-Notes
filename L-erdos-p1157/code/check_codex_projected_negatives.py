"""Rebuild page laws, projected queries, and finite trace inequalities.

All scalar bounds are tested in integer units or fractions.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import product
from random import Random

from check_codex_word_mass import pages, varied_table

stats = Counter()


def two_roots(x, a, b):
    # x <= sqrt(a)+sqrt(b)
    assert min(x, a, b) >= 0
    assert max(0, x*x-a-b)**2 <= 4*a*b


def check(n, tab, rng):
    stats["boards"] += 1
    F = {(x, y) for x, y, z in tab}
    G = {(x, z) for x, y, z in tab}
    H = {(y, z): x for x, y, z in tab}
    d = Counter(x for x, y, z in tab)
    A, keys = pages(n, tab)
    D = n**4
    a = Counter()
    b2 = Counter()
    pairs = list(product(range(n), repeat=2))
    for _, vec in keys:
        a.update(vec)
        line = [sum(w for x, w in vec.items() if (x, y) in F) for y in range(n)]
        for y, t in pairs:
            b2[y, t] += (line[y]-line[t])**2
    T0 = Counter()
    for x, y, z in tab:
        for s in range(n):
            T0[x, s] += int((s, y) in F and (s, z) in G)
    S = Fr(sum(A[k]*T0[k] for k in pairs), n*n*D)
    w = Fr(sum(abs(2*d[x]-n) for x in range(n)), 2*n*n)
    A2 = {(x, s): sum(A[x, p]*A[p, s] for p in range(n)) for x, s in pairs}
    e = Fr(sum(A2[k]*T0[k] for k in pairs), n*n*D*D)
    r = Fr(sum(z*z for z in A.values()), D*D)
    # Negative returns (11) in full-part integer units.
    restricted = 0
    averaged = 0
    for x, s, u in product(range(n), repeat=3):
        mass = A[x, s]*A[s, u]*A[u, x]
        if not mass:
            continue
        restricted += mass*sum((x, z) in G and (s, z) in G and (u, z) in G
                               for z in range(n))
        averaged += mass*d[x]*d[s]*d[u]
    assert n*n*restricted >= averaged
    stats["strict cubic"] += int(n*n*restricted > averaged)
    # Arbitrary deletion before projection, then an exact physical average.
    c = max(1, max(A.values(), default=0)*3//4)
    b = max(1, max(a.values(), default=0)//4)
    image = Counter()
    image0 = Counter()
    records = defaultdict(list)
    for y, t, z in product(range(n), repeat=3):
        if (y, z) not in H or (t, z) not in H:
            continue
        x, p = H[y, z], H[t, z]
        mass = A[x, p]
        image[y, t] += mass
        retained = ((x, t) not in F and (p, y) not in F
                    and mass <= c and min(a[x], a[p]) >= b)
        if retained:
            image0[y, t] += mass
        L = sum(A[x, s] for s in range(n) if (s, y) not in F and (s, t) in F)
        records[y, t].append((x, p, mass, L, retained))
    assert all(sum(image[y, t] for t in range(n)) <= n*D for y in range(n))
    stats["projected minus"] += int(sum(image0.values()) > 0)
    # (3) and (4)
    lhs = Fr(sum(v*v for v in image0.values()), (n*D)**2)
    two_roots(lhs*Fr(b, c), e+S+w, 4*(S+w))
    loss = Fr(sum(image.values())-sum(image0.values()), n*n*D)
    assert loss <= 2*S+Fr(2*b, n**3)+r*Fr(D, n*c)
    # Check non-symmetric Q, its overlap, and use of the same average.
    for mode in range(3):
        Q = {}
        h = q = 0
        all_charge = all_first = all_test = 0
        for y, t in pairs:
            if mode == 0:
                u = rng.randrange(1+D)
            elif mode == 1:
                u = image[y, t]//n
            else:
                u = image0[y, t]//n
            Q[y, t] = u
            first = charge = 0
            for x, p, mass, L, keep in records[y, t]:
                if mode == 0:
                    theta = rng.randint(0, min(u, mass))
                elif mode == 1:
                    theta = min(u, mass)
                else:
                    theta = mass*u//c if keep else 0
                assert 0 <= theta <= min(u, mass)
                if (x, t) in F:
                    all_test += theta
                else:
                    first += a[x]*theta
                    charge += theta*L
            # (2) times Q, with a_x in units 1/n^3.
            two_roots(Fr(first, D), Fr(b2[y, t]*u*u, n**5), Fr(charge*u, n*D))
            all_first += first
            all_charge += charge
            stats["ordered tests"] += int(first > 0)
        q = Fr(sum(Q.values()), n*D)
        h = Fr(max(max(sum(Q[y, t] for t in range(n)),
                       sum(Q[t, y] for t in range(n))) for y in range(n)), D)
        assert Fr(all_charge, n*n*D*D) <= e+S+w
        assert Fr(all_test, n*n*D) <= S
        two_roots(Fr(all_first, n**5*D), q*(e+S+w), 4*h*h*(S+w))
        stats["overlap bounds"] += 1
        stats["nonzero charge"] += int(all_charge != 0)


def main():
    rng = Random(1155)
    for n in range(2, 9):
        for k in range(2**(n*n) if n <= 3 else 32):
            if n <= 3:
                tab = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)
                       if k >> (n*x+y) & 1]
            else:
                d = rng.uniform(.32, .9)
                tab = [e for e in varied_table(n, rng) if rng.random() < d]
            for _ in range(3):
                check(n, tab, rng)
                tab = [(y, z, x) for x, y, z in tab]
    print(dict(stats))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
