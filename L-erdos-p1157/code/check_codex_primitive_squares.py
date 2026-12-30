"""Finite checks for primitive substitutions, face removal and digit lifts."""
from collections import Counter
from itertools import product


def primitive_words(p, degree, length):
    # All words on two letters with their inverses, with multiplicities.
    # G is the group C_p^p semidirect a regular C_p.
    modulus = p**degree
    group = [(x, y) for x in product(range(modulus), repeat=p) for y in range(p)]
    n = len(group)
    idx = {x: j for j, x in enumerate(group)}
    times = [[idx[(tuple((a[i]+b[(i-r) % p]) % modulus for i in range(p)), (r+s) % p)]
              for b, s in group] for a, r in group]
    inv = [row.index(0) for row in times]
    image = [(i, j, inv[i], inv[j]) for i, j in product(range(n), repeat=2)]
    checked = 0

    def extend(values, depth, a, b):
        nonlocal checked
        if a % p or b % p:
            assert set(Counter(values).values()) == {n}
            checked += 1
        if depth == length:
            return
        for direction in range(4):
            nxt = [times[x][z[direction]] for x, z in zip(values, image)]
            extend(nxt, depth+1, a+(direction == 0)-(direction == 2),
                   b+(direction == 1)-(direction == 3))

    extend([0]*len(image), 0, 0, 0)
    return checked


def tetrahedra(n):
    lifts = Counter()
    faces = [dict() for _ in range(4)]
    for s in product(range(n), repeat=4):
        a, b, h = -(s[2]+s[3]) % n, -(s[1]+s[3]) % n, sum(s) % n
        lifts[a, b, h] += 1
        for i in range(4):
            face = s[:i] + s[i+1:]
            cell = ((a+h*(i//2)) % n, (b+h*(i % 2)) % n)
            assert faces[i].setdefault(face, cell) == cell
    assert len(lifts) == n**3 and set(lifts.values()) == {n}
    for projection in faces:
        assert set(Counter(projection.values()).values()) == {n}
    return n**4


def digit_obstruction(p, m):
    # Working mod p^(i+1) needs only one high digit of each input here.
    v = list(product(range(p), repeat=m))
    total = 0
    coeff = {z: [a*p**(i+1) for i, a in enumerate(z)] for z in v}
    for h in v[1:]:
        j = next(i for i, x in enumerate(h) if x)
        for z in v:
            zh = tuple((x+y) % p for x, y in zip(z, h))
            diff = [u-w for u, w in zip(coeff[zh], coeff[z])]
            # High digits in any lift now have zero multiplier.
            assert all((p*a) % (p**(j+2)) == 0 for a in diff)
            dz = sum(u*w for u, w in zip(diff, h)) % p**(j+2)
            assert dz == p**(j+1)*(h[j]**2 % p) != 0
            total += 1
    return total


if __name__ == "__main__":
    print("Primitive word distributions",
          [primitive_words(*data) for data in [(2, 1, 6), (2, 2, 5), (3, 1, 4)]])
    print("Tetrahedron tuples", sum(tetrahedra(n) for n in range(1, 13)))
    print("Digit comparisons", sum(digit_obstruction(p, m) for p, m in
                                    [(2, 8), (3, 5), (5, 3), (7, 3)]))
