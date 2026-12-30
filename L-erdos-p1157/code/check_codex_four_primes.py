"""Exact finite tests for the four-prime reduction and candidate covers."""
from collections import Counter
from itertools import product, permutations
from random import Random


def closure(one, mul, generators):
    seen = {one}
    queue = [one]
    steps = set(generators)
    for x in queue:
        for s in steps:
            y = mul(x, s)
            if y not in seen:
                queue.append(y)
                seen.add(y)
    return seen


def j_test(k, p, trials, seed):
    # Upper unitriangular matrices, with the diagonal omitted.
    rng = Random(seed)
    cells = [(i, j) for i in range(k) for j in range(i+1, k)]
    paths = [[(cells.index((i, m)), cells.index((m, j)))
              for m in range(i+1, j)] for i, j in cells]
    one = (0,) * len(paths)
    bits = list(product(range(p), repeat=len(paths)))

    def mul(a, b):
        return tuple((x+y+sum(a[i]*b[j] for i, j in path)) % p
                     for x, y, path in zip(a, b, paths))

    def power(x, n):
        y = one
        for _ in range(n):
            y = mul(y, x)
        return y

    exp = p
    while exp < k:
        exp *= p
    inv = {x: power(x, exp-1) for x in bits}
    assert all(mul(inv[x], x) == one for x in bits)

    def comm(x, y):
        return mul(mul(x, y), mul(inv[x], inv[y]))

    def derived(gens, elements):
        # Normal closure by conjugating a growing generating list.
        basic = {comm(x, y) for x in gens for y in gens}
        basis = [x for x in basic if x != one]
        current = closure(one, mul, basis)
        for t in basis:
            for g in gens:
                v = comm(t, g)
                if v not in current:
                    basis.append(v)
                    current = closure(one, mul, basis)
        assert current <= elements
        return current

    seen = Counter()
    for _ in range(trials):
        gens = rng.sample(bits, rng.randint(2, 6))
        group = closure(one, mul, gens)
        d = derived(gens, group)
        layer = closure(one, mul,
                        [comm(x, y) for x in d for y in gens]
                        + [power(x, p) for x in d])
        assert layer <= d
        pairs = [(x, y) for x in gens for y in gens]
        pairs += [tuple(rng.choices(list(group), k=2)) for _ in range(10)]
        rng.shuffle(pairs)
        new_gens = []
        covered = layer
        for x, y in pairs:
            v = comm(x, y)
            if v not in covered:
                new_gens.extend([x, y])
                covered = {mul(z, power(v, i)) for z in covered for i in range(p)}
        assert covered == d
        j = closure(one, mul, new_gens)
        assert derived(new_gens, j) == d
        seen["tests"] += 1
        seen["nontrivial_deeper"] += len(layer) > 1
        seen["proper"] += len(j) < len(group)
        seen["both"] += len(layer) > 1 and len(j) < len(group)
    return seen


def coordinate_separation():
    # Randomly coupled subgroups of a product of 7 dihedral groups of order 16.
    rng = Random(60617)
    m = 7
    zero = (0,) * m
    one = zero, zero

    def mul(x, y):
        return (tuple((x[0][i]+(-1)**x[1][i]*y[0][i]) % 8 for i in range(m)),
                tuple(a ^ b for a, b in zip(x[1], y[1])))

    def inv(x):
        return tuple(-(-1)**b*a % 8 for a, b in zip(*x)), x[1]

    def conjugate(x, y):
        return mul(mul(x, y), inv(x))

    selected = 0
    for _ in range(110):
        gens = [(tuple(rng.randrange(8) for _ in range(m)),
                 tuple(rng.randrange(2) for _ in range(m)))
                for _ in range(3)]
        comms = [mul(conjugate(g, h), inv(h)) for g, h in product(gens, repeat=2)]
        # Commuting rotations. Their even entries have order dividing four.
        steps = {t for t in comms if t != one}
        steps |= {conjugate(g, t) for t in steps for g in gens}
        d = {one}
        for t in steps:
            if t not in d:
                sq = mul(t, t)
                d = {mul(y, z) for y in d for z in (one, t, sq, inv(t))}
        assert all(conjugate(g, t) in d for g in gens for t in steps)
        z = {v for v in d if mul(v, v) == one}
        coords = []
        while z != {one}:
            t = next(v for v in z if v != one)
            i = next(i for i, r in enumerate(t[0]) if r)
            coords.append(i)
            z = {v for v in z if not v[0][i]}
        assert {v for v in d if not any(v[0][i] for i in coords)} == {one}
        selected += len(coords)
    return selected


def quotient_rounds():
    # SL(2,3) x SL(2,3) modulo the simultaneous central involution.
    def neg(g):
        return tuple(-a % 3 for a in g)

    def mm(g, h):
        a, b, c, d = g
        e, f, u, v = h
        return ((a*e+b*u) % 3, (a*f+b*v) % 3, (c*e+d*u) % 3, (c*f+d*v) % 3)

    def canon(x):
        return min(x, neg(x))

    def both(x, y):
        return min((x, y), (neg(x), neg(y)))

    def mul(x, y):
        return both(mm(x[0], y[0]), mm(x[1], y[1]))

    def projection(g):
        return tuple(map(canon, g))

    sl = [g for g in product(range(3), repeat=4) if (g[0]*g[3]-g[1]*g[2]) % 3 == 1]
    group = {both(x, y) for x, y in product(sl, repeat=2)}
    q = set(map(canon, sl))
    e = (1, 0, 0, 1)
    assert len(group) == 288 and len(q) == 12
    assert set(Counter(map(projection, group)).values()) == {2}
    assert all(mul(g, g) != (e, e) for g in group if
               projection(g)[1] == e and projection(g)[0] != e
               and projection(mul(g, g)) == (e, e))
    cyc = {}
    for g in q - {e}:
        c = closure(e, lambda a, b: canon(mm(a, b)), [g])
        cyc.setdefault(frozenset(c), set()).add(g)
    order = sorted(cyc, key=lambda a: (-len(a), sorted(a)))
    counts = [Counter(q), Counter(q)]
    tests = Counter()
    for c in order:
        branches = []
        for masses in counts:
            residual = masses.copy()
            residual.subtract(c)
            assert min(residual.values()) >= 0
            active = list(c)
            new = [e if g in cyc[c] else g for g in active]
            branches.append([(True, active, new)] +
                            [(False, [g], [g]) for g in residual.elements()])
            masses.clear()
            masses.update(residual)
            masses.update(new)
        for u, v in product(*branches):
            flags = u[0], v[0]
            options = u, v
            if not any(flags):
                continue
            old = set(product(u[1], v[1]))
            new = set(product(u[2], v[2]))
            subgroup = set(product(*(c if t else {e} for t in flags)))
            j = {g for g in group if projection(g) in subgroup}
            representative = tuple(e if entry[0] else entry[1][0] for entry in options)
            coset = {mul(representative, g) for g in j}
            assert coset == {g for g in group if projection(g) in old}
            assert new <= old and len(coset) == 2*len(old)
            tests["cosets"] += 1
            tests["fibres"] += len(old)
            tests["simultaneous"] += all(flags)
    assert all(counts[i][e] == len(q) for i in range(2))
    return tests


def orbit_supplement():
    # A5 acting on copies of the deleted permutation module, with a large
    # ambient translation group. Fixing a short list only uses its orbit.
    s = [g for g in permutations(range(5))
         if sum(g[i] > g[j] for i in range(5) for j in range(i+1, 5)) % 2 == 0]
    v = [x for x in range(32) if bin(x).count("1") % 2 == 0]
    assert len(s) == 60 and len(v) == 16

    def act(g, x):
        return sum(((x >> i) & 1) << g[i] for i in range(5))

    rng = Random(620)
    count = failures = 0
    for _ in range(80):
        blocks = 15
        # The two outer automorphisms are inner translations on the module.
        vectors = [tuple(rng.choices(v, k=blocks)) for _ in range(2)]
        diffs = []
        for g in s:
            for a in vectors:
                z = sum((x ^ act(g, x)) << (5*i) for i, x in enumerate(a))
                diffs.append(z)
        pivots = {}
        for z in diffs:
            while z:
                i = z.bit_length()-1
                if i not in pivots:
                    pivots[i] = z
                    break
                z ^= pivots[i]
        assert len(pivots) <= 32
        assert all((len(pivots) <= 4*blocks, len(diffs) == 120))
        # The generated subspace is invariant under the entire simple group.
        for g, z in product(s, pivots.values()):
            y = sum(act(g, (z >> (5*i)) & 31) << (5*i) for i in range(blocks))
            while y and y.bit_length()-1 in pivots:
                y ^= pivots[y.bit_length()-1]
            assert not y
            count += 1
        failures += bool(pivots)
    return count, failures


if __name__ == "__main__":
    for k, p, t in [(4, 2, 100), (5, 2, 70), (4, 3, 60)]:
        print("UT", k, p, j_test(k, p, t, 771+k*p))
    print("Selected coordinates", coordinate_separation())
    print("Shared kernel", quotient_rounds())
    print("Supplement", orbit_supplement())
