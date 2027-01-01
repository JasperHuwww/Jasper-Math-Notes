"""Rebuild both raw laws and the pin on small actual partial Latin tables.

Integer units for each page Gram are n^4, for one pin draw n^5 and
for the two-draw measure n^6. No asymptotic inference from these tests.
"""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from random import Random

stats = Counter()


def pages(n, cells):
    # The first coordinate of cells is the axis of the key.
    H = {(x, y): z for x, y, z in cells}
    J = {(x, z): y for x, y, z in cells}
    gram = Counter()
    keys = []
    for a, b, c in product(range(n), repeat=3):
        path = {}
        mult = Counter()
        for y in range(n):
            if (a, y) not in H or (b, H[a, y]) not in J:
                continue
            l = J[b, H[a, y]]
            if (c, l) not in H:
                continue
            w = H[c, l]
            path[y] = w
            for x in range(n):
                if H.get((x, y)) == w:
                    mult[x] += 1
        for x in mult:
            for s in mult:
                gram[x, s] += mult[x]*mult[s]
        keys.append((path, mult))
    return gram, keys


def check(n, cells, rng):
    stats["tables"] += 1
    A, _ = pages(n, cells)
    B, keys = pages(n, [(y, x, z) for x, y, z in cells])
    mu = sum(A.values())
    F = {(x, y) for x, y, z in cells}
    match = {(y, z): x for x, y, z in cells}
    pins = Counter()
    one = Counter()
    two = Counter()
    triples = Counter()
    marg = Counter()
    for path, mult in keys:
        for s, z in path.items():
            pins[s] += 1
            v = [(match[y, z], y, mult[y]) for y in mult if (y, z) in match]
            for tri in combinations(v, 3):
                if all((x, t) not in F or (r, y) not in F
                       for (x, y, _), (r, t, _) in combinations(tri, 2)):
                    # Thin the three arms to one unit each at this pin.
                    triples[s, tuple(x for x, y, a in tri)] += 1
                    break
            for x, y, a in v:
                one[x, s] += a
                marg[x] += a
                for r, t, b in v:
                    two[s, x, y, r, t, z] += a*b
    assert one == A and all(A[x, s] == A[s, x] for x, s in A)
    for pos in [(1, 2, 4), (3, 4, 2), (5, 2, 4)]:
        proj = Counter()
        for rec, count in two.items():
            proj[tuple(rec[i] for i in pos)] += count
        for (u, y, t), mass in proj.items():
            assert mass <= B[y, t]
            stats["bounded projections"] += 1
    if mu == 0:
        return
    row = range(n)
    assert all(marg[s] <= n*pins[s] <= n**4 for s in row)
    groups = [tuple(row)]
    queries = list(B)
    rng.shuffle(queries)
    for y0, t0 in queries[:6]:
        rho = 0
        L = Fraction()
        new = []
        for C in groups:
            p = sum(pins[s] for s in C)
            lam = sum(marg[s] for s in C)
            mass = sum(A[x, s] for x in C for s in C)
            R = hit = 0
            false = Counter()
            for (s, x, y, r, t, z), count in two.items():
                if s in C and x in C and (x, t) not in F:
                    false[y, t] += count*min(mu, n*marg[x])
                    stats["screened failures"] += 1
                if s in C and x in C and r in C:
                    R += count
                    hit += count*((x, t) in F and (r, y) in F)
            assert R*p >= mass**2
            budget = 0
            one_budget = 0
            pred = 0
            for (y, t), val in B.items():
                k = sum(((x, y) in F) == ((x, t) in F) for x in C)
                budget += val*k*(len(C)-k)
                h = sum(marg[x] for x in C if ((x, y) in F) == ((x, t) in F))
                one_budget += val*h*(lam-h)
                pred += false[y, t]*h
            # First arm only, w(x)=min(1,n*lambda(x)), P_X representative.
            assert 2*pred <= n*one_budget
            stats["positive single costs"] += pred > 0
            assert (R-2*hit)*len(C) <= 2*budget
            L += Fraction(lam*R, len(C))
            rho += mass
            for bit in (True, False):
                D = tuple(x for x in C if (((x, y0) in F) == ((x, t0) in F)) == bit)
                if D:
                    new.append(D)
            stats["cell charges"] += 1
            if triples:
                count = sum(val for (s, rows), val in triples.items()
                            if s in C and all(x in C for x in rows))
                # Retained square 9, diagonal 3, distinct hits 0 per pin.
                assert 3*count*len(C) <= 2*budget
                stats["thinned positive charges"] += count > 0
                stats["thinned pin occurrences"] += count
        assert L*(sum(pins.values())*n-mu+rho) >= rho**3
        stats["weighted lower bounds"] += 1
        groups = new


def varied_table(n, rng):
    avail = [set(range(n)) for _ in range(n)]
    for x in range(n):
        assign = {}
        def augment(y, seen):
            candidates = sorted(avail[y])
            rng.shuffle(candidates)
            for z in candidates:
                if z not in seen:
                    seen.add(z)
                    if z not in assign or augment(assign[z], seen):
                        assign[z] = y
                        return True
            return False
        for y in range(n):
            assert augment(y, set())
        for z, y in assign.items():
            avail[y].remove(z)
            yield (x, y, z)


def screen():
    for v in range(1, 33):
        for plus in range(v+1):
            for a in range(plus+1):
                for b in range(v-plus+1):
                    u = a+b
                    charge = a*plus+b*(v-plus)
                    if 2*(v-u)**2 >= v*v:
                        assert charge >= u*u
                    else:
                        x = 2*charge+3*v*v-4*v*u
                        assert x >= 0 and x*x >= 8*v*v*(v-u)**2
                    stats["convex estimates"] += 1


def main():
    screen()
    rng = Random(1146)
    for n in range(2, 8):
        tab = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        if n <= 3:
            for mask in range(1 << (n*n)):
                check(n, [e for i, e in enumerate(tab) if mask >> i & 1], rng)
        else:
            for _ in range(38):
                d = rng.uniform(.25, .92)
                check(n, [e for e in tab if rng.random() < d], rng)
    for n in range(5, 12):
        for _ in range(35):
            d = rng.uniform(.47, .83)
            check(n, [e for e in varied_table(n, rng) if rng.random() < d], rng)
    print(dict(stats))
    assert stats["cell charges"] > stats["weighted lower bounds"]
    assert stats["thinned positive charges"] > 0


if __name__ == "__main__":
    main()
