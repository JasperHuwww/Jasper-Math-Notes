"""Two-step records with a common subgroup, and arbitrary inner fillings."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1201)
totals = Counter()


def dihedral(d):
    # The elements (i,b) are encoded by i + b*d. Use i as rotation.
    def mul(x, y):
        return ((x % d + (1 if x < d else -1)*(y % d)) % d
                + d*((x//d) ^ (y//d)))
    def inv(x):
        return (-x) % d if x < d else x
    return mul, inv


def record_check(d, h, sparse):
    q = 2*d
    m = q*h
    base = range(q)
    names = range(m)
    mul, inv = dihedral(d)
    forward, backward = {}, {}
    for i, j in product(base, repeat=2):
        z = mul(inv(i), j)
        rows, cols, out = (rng.sample(range(h), h) for _ in range(3))
        for a, b in product(range(h), repeat=2):
            if sparse and rng.randrange(5) == 1:
                continue
            r, u, v = i*h+a, j*h+b, z*h+out[(rows[a]+cols[b]) % h]
            assert (r, u) not in forward and (u, v) not in backward
            forward[r, u] = v
            backward[u, v] = r
    count, diag = Counter(), 0
    for l, k, z in product(names, repeat=3):
        if l == k:
            continue
        paths = []
        for j in names:
            r = backward.get((j, z))
            if (r, l) in forward and (r, k) in forward:
                paths.append((j, forward[r, l], forward[r, k]))
        for S, T in product(paths, repeat=2):
            j, s, t = S
            i, u, v = T
            if j//(h*d) != i//(h*d):
                continue
            if i == j:
                diag += 1
                continue
            assert mul(u//h, inv(s//h)) == mul(v//h, inv(t//h))
            assert mul(u//h, inv(s//h)) == mul(mul(z//h, mul(inv(i//h), j//h)), inv(z//h))
            count[S, T] += 1
    denominator = m**4*d*h
    assert max(count.values()) <= m
    assert diag*(d*h) <= denominator
    assert len(count)*d <= denominator*h
    if not sparse and h == 1:
        for (S, T), val in count.items():
            g = mul(inv(T[0]), S[0])
            assert val == sum(mul(g, i) == mul(i, g) for i in base)
    totals["diagonal"] += diag
    totals["distinct"] += sum(count.values())
    totals["supports"] += len(count)
    totals["tables"] += 1


def reflection_cost(d):
    # The unrestricted sampling fails even with centralizer 2 on every
    # reflection. Compare costs using the exact multiplicity of each endpoint.
    mul, inv = dihedral(d)
    q = 2*d
    c = [sum(mul(g, i) == mul(i, g) for i in range(q)) for g in range(q)]
    assert set(c[d:]) == {2}
    assert min(c[:d]) >= d
    assert sum(2*i % d == 0 for i in range(d)) == 1
    assert (q-1)*sum(1 for g in range(q) if c[g] == 2)*4 == (q-1)*2*q
    totals["reflection"] += len(c[d:])


if __name__ == "__main__":
    for d in (3, 4, 5, 6):
        for sparse in (False, True):
            record_check(d, 1, sparse)
    for h in (2, 3):
        record_check(3, h, h == 3)
    for d in (5, 13, 31, 51):
        reflection_cost(d)
    print(dict(totals))
