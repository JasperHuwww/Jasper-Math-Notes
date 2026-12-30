"""Small finite tests for seven-images, independent of any classification library."""
from itertools import permutations, product


def order_sieve():
    possible = {}
    for n in range(2, 60):
        left = n
        counts = {}
        for p in range(2, n + 1):
            if left % p:
                continue
            q = n
            while left % p == 0:
                q //= p
                left //= p
            counts[p] = [k for k in range(5, q + 1) if q % k == 0 and k % p == 1]
        if all(counts.values()):
            possible[n] = counts
    assert possible == {30: {2: [5, 15], 3: [10], 5: [6]}, 56: {2: [7], 7: [8]}}, possible
    return possible


def symplectic_bases(p, length):
    vectors = list(product(range(p), repeat=length))

    def pair(a, b):
        return sum(a[i] * b[i + 1] - a[i + 1] * b[i]
                   for i in range(0, length, 2)) % p

    def count(space):
        if len(space) == 1:
            return 1
        return sum(count([w for w in space if not pair(u, w) and not pair(v, w)])
                   for u, v in product(space, repeat=2) if pair(u, v) == 1)

    return count(vectors)


def subgroup(identity, generators, mul):
    seen = {identity}
    todo = [identity]
    while todo:
        a = todo.pop()
        for b in generators:
            c = mul(a, b)
            if c not in seen:
                todo.append(c)
                seen.add(c)
    return seen


def check_monomial():
    def permute(s, x):
        return sum(((x >> i) & 1) << s[i] for i in range(5))

    def compose(s, p):
        return tuple(s[i] for i in p)

    def even(s):
        return sum(a > b for i, a in enumerate(s) for b in s[i + 1:]) % 2 == 0

    alt = [s for s in permutations(range(5)) if even(s)]
    identity = tuple(range(5))
    vectors = [x for x in range(32) if bin(x).count("1") % 2 == 0]
    assert len(alt) == 60 and len(vectors) == 16 and 31 not in vectors
    # The two coordinate copies are allowed to have the very same A5 quotient.
    def multiply(x, y):
        return (compose(x[0], y[0]), x[1] ^ permute(x[0], y[1]),
                x[2] ^ permute(x[0], y[2]))

    def inverse(x):
        s = tuple(x[0].index(i) for i in range(5))
        return s, permute(s, x[1]), permute(s, x[2])

    assert all(subgroup(0, {permute(s, x) for s in alt}, int.__xor__) == set(vectors)
               for x in vectors if x)
    assert len({tuple((x >> i) & 1 for x in vectors) for i in range(5)}) == 5
    assert all(any(permute(s, x) != x for x in vectors) for s in alt if s != identity)
    assert all(any(permute(s, x) != x for s in alt) for x in vectors if x)
    unit = (identity, 0, 0)
    gens = [((1, 2, 0, 3, 4), 0, 0), ((1, 2, 3, 4, 0), 0, 0),
            (identity, 3, 0), (identity, 0, 3)]
    joint = subgroup(unit, gens, multiply)
    assert len(joint) == 15360
    assert all(multiply(x, inverse(x)) == unit for x in joint)
    # Enlarge a list of commutators until their subgroup is the entire group.
    derived = {unit}
    comms = []
    for x in sorted(joint):
        for y in gens:
            z = multiply(multiply(x, y), inverse(multiply(y, x)))
            if z not in derived:
                comms.append(z)
                derived = subgroup(unit, comms, multiply)
        if derived == joint:
            break
    assert derived == joint
    for j in (1, 2):
        image = {(s, x[j]) for x in joint for s in (x[0],)}
        assert len(image) == 960
        # The scalar kernel in the signed permutation model is trivial.
        assert [x for x in image if x[0] == identity and x[1] in (0, 31)] == [(identity, 0)]
    return len(joint), len(comms)


if __name__ == "__main__":
    print("Sylow sieve:", order_sieve())
    orders = [symplectic_bases(p, r) for p, r in [(2, 2), (3, 2), (2, 4), (5, 2), (7, 2)]]
    assert orders == [6, 24, 720, 120, 336]
    print("Symplectic bases:", orders)
    print("Shared simple quotient, joint order and generating commutators:", check_monomial())
