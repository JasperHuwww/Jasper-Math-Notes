"""Independent coordinate and toggle checks for central-words.md."""

from collections import Counter
from itertools import product
from random import Random

rng = Random(11571019)
stats = Counter()


def group(q, alt, carry):
    # A has a generator of order q^2 if carry is true. Its multiple q
    # then generates the derived subgroup of the original group.
    zero = (0, 0, 0)
    G = list(product(range(q), repeat=3))

    def B(a, b):
        if alt:
            return (pow(2, -1, q)*(a[0]*b[1]-a[1]*b[0])) % q
        return (a[0]*b[1]) % q

    def add(a, b, e=0):
        r, s = divmod(a[0]+b[0], q)
        return s, (a[1]+b[1]) % q, (a[2]+b[2]+carry*r+e) % q

    def neg(a, e=0):
        r, s = divmod(-a[0], q)
        return s, -a[1] % q, (-a[2]+carry*r+e) % q

    def mul(a, b):
        return add(a, b, B(a, b))

    def inv(a):
        return neg(a, B(a, a))

    def diff(a, b):
        return add(a, neg(b))

    def evaluate(w, t):
        z = zero
        for i in w:
            z = mul(z, t[i-1] if i > 0 else inv(t[-i-1]))
        return z

    for a in G:
        assert mul(a, inv(a)) == zero == mul(inv(a), a)
        for b in G:
            assert mul(mul(a, b), inv(mul(b, a))) == (0, 0, (a[0]*b[1]-a[1]*b[0]) % q)
    if q <= 3:
        for a, b, c in product(G, repeat=3):
            assert mul(mul(a, b), c) == mul(a, mul(b, c))
        for x, y in product(G, repeat=2):
            z = mul(x, inv(y))
            assert {diff(mul(mul(x, a), inv(y)), z) for a in G} == set(G)
            stats["bijections"] += 1
    for _ in range(1200):
        x, y, r = rng.choices(G, k=3)
        z = mul(x, inv(y))
        g = rng.choices(G, k=3)
        t = [diff(mul(mul(x, a), inv(y)), z) for a in g]
        randword = lambda: rng.choices([1, -1, 2, -2, 3, -3], k=rng.randrange(9))
        for u, v in [([], []), ([1], []), ([], [1]), ([1], [1]),
                     ([1, 2, -1, -2], [3, 3]), (randword(), randword())]:
            w = u+[-i for i in reversed(v)]
            x1, y1 = mul(x, evaluate(u, g)), mul(y, evaluate(v, g))
            expected = add(z, evaluate(w, t))
            assert mul(x1, inv(y1)) == expected
            U = evaluate(u, t)
            ideal_x = add(x, U, B(U, r))
            ideal_y = mul(inv(expected), ideal_x)
            correction = B(U, diff(y, r))
            assert x1 == add(ideal_x, zero, correction)
            assert y1 == add(ideal_y, zero, correction)
            assert ideal_y[:2] == add(y, evaluate(v, t))[:2]
            stats["slots"] += 1
            stats["nonzero_correction"] += bool(correction)
            h, k, j = rng.choice(G), rng.choice(G), rng.randrange(3)
            t1, t2 = list(t), list(t)
            t1[j], t2[j] = add(t[j], h), add(t[j], k)
            t3 = list(t)
            t3[j] = add(t1[j], k)
            defect = diff(add(evaluate(w, t), evaluate(w, t3)),
                          add(evaluate(w, t1), evaluate(w, t2)))
            e = w.count(j+1)-w.count(-j-1)
            assert defect == (0, 0, (e*(e-1)//2*(B(h, k)+B(k, h))) % q)
            stats["non_affine"] += defect != zero
            if alt:
                assert defect == zero
    stats["models"] += 1


def toggles():
    # V and Z are both F_3^2. The quotient is chosen at the tested point.
    q = 3
    V = list(product(range(q), repeat=2))

    def add(a, b, k=1):
        return tuple((s+k*t) % q for s, t in zip(a, b))

    def B(a, b):
        return a[0]*b[1] % q, a[1]*(b[0]+b[1]) % q

    for _ in range(7000):
        c, s, t, h, k = rng.choices(V, k=5)
        i, j = rng.choice(V[1:])
        mask = lambda v: (i*v[0]+j*v[1]) % q
        u, v = add(h, k, 2), add(k, h, -1)
        codes = set()
        for e, f, a, b in product(range(2), repeat=4):
            S = add(s, h, e), add(s, k, f)
            T = add(t, h, a), add(t, k, b)
            codes.add(tuple(mask(B(y, add(c, v))) for y in S) +
                      tuple(mask(B(y, z)) for y in S for z in T))
        if len(codes) == 1:
            assert mask(B(u, c)) == 0
            stats["toggle successes"] += 1
        stats["toggle profiles"] += 1
        if not mask(B(h, add(c, v))) and not mask(B(k, add(c, v))) and mask(B(u, c)):
            stats["first tests alone fail"] += 1


if __name__ == "__main__":
    for q in (2, 3, 4, 5, 6, 9):
        for carry in (False, True):
            group(q, q % 2, carry)
    toggles()
    print(dict(stats))
