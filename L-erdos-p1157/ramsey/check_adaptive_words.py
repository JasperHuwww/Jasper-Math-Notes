"""Check the two-row extraction and several finite laws in the joint transfer."""

from collections import Counter
from itertools import product
from random import Random
from check_adaptive_cap import G, mul, inv

rng = Random(11571012)
one = (1, 0, 0, 1)


def power(g, i):
    z = one
    for _ in range(i):
        z = mul(z, g)
    return z


def check_rows():
    # A dihedral group times a cyclic group, including disjoint extra segments.
    def prod(x, y):
        return mul(x[0], y[0]), (x[1]+y[1]) % 60

    def inverse(x):
        return inv(x[0]), -x[1] % 60

    identity = one, 0
    universe = list(product(G, range(60)))
    steps = Counter()
    seen = 0
    for g in universe:
        if g == identity:
            continue
        powers = [identity]
        while True:
            z = prod(powers[-1], g)
            if z == identity:
                break
            powers.append(z)
        o = len(powers)
        x, y = rng.choice(universe), rng.choice(universe)
        rows = (x, prod(x, g))
        unused = set(universe)
        heads = []
        for j in range((13+o-1)//o):
            u = min(unused) if j else identity
            unused.difference_update(prod(u, v) for v in powers)
            heads.append(u)
        for e in range(4, 27):
            t = (e+1)//2
            q = (t+o-1)//o
            cols = [prod(prod(y, heads[i//o]), powers[i % o]) for i in range(t)]
            cells = [(r, c, prod(r, inverse(c))) for r, c in product(rows, cols)]
            if e % 2:
                cells.pop(t-1)
            assert len(set(cells)) == e
            assert len(set(cols)) == t
            assert sum(len(set(v)) for v in zip(*cells)) <= e+3
            assert prod(inverse(rows[0]), rows[1]) == g and cols[0] == y
            assert all(any(a[1] == col for a in cells) for col in cols)
            assert [prod(inverse(y), cols[i*o]) for i in range(q)] == heads[:q]
            if e == 4:
                assert cells[0][2] == cells[3][2]
            steps[q] += 1
            seen += 1
    print("two-row outputs", seen, "segment counts", sorted(steps.items()))


def check_laws():
    # H' of D8 and all ordered, noncommutative exponent boxes of rank two.
    derived = (one, (-1, 0, 0, -1))
    u, v = (0, 1, 1, 0), (1, 0, 0, -1)
    ct = 0
    for B in (1, 2, 4, 8):
        def law(h):
            return Counter(mul(mul(mul(power(u, a % 4), power(v, b % 4)), z), h)
                           for a, b, z in product(range(-B, B+1), range(-B, B+1), derived))
        original = law(one)
        for h in G:
            # Every h is represented by 0 or 1 on each generator modulo H'.
            shifted = law(h)
            assert sum((shifted-original).values()) * (2*B+1) <= 2*sum(original.values())
            for z in G:
                assert Counter(mul(inv(z), mul(inv(h), mul(x, one))) for x in G) == Counter(G)
                ct += 1
    print("translated box comparisons", ct//len(G), "private-input laws", ct)


if __name__ == "__main__":
    check_rows()
    check_laws()
