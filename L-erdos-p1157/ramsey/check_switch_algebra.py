"""Exact local checks for switch-algebra.md and mixed-gap.md."""
from collections import Counter
from itertools import product, combinations
from math import comb
from check_ternary_quotient import forms, extension, binary, bose
from check_plane_profiles import plane


def switch_tests(t):
    n = len(t)
    pairs = list(product(range(n), repeat=2))
    nbr = {(x, y): {(t[s][y], t[s][x]) for s in range(n)} for x, y in pairs}
    # K on each point mass is uniform on the corresponding neighbour set.
    # A row character paired with this image in x is the same character
    # in y times the phase prescribed by the invariant difference.
    psi = sorted(forms(t))
    diffs = {a: tuple((p[a[0]]-p[a[1]]) % 3 for p in psi) for a in pairs}
    for a in pairs:
        assert len(nbr[a]) == n and a in nbr[a]
        assert all(a in nbr[d] and diffs[a] == diffs[d] for d in nbr[a])
        assert all(len({d[i] for d in nbr[a]}) == n for i in (0, 1))
    missing = set(pairs)
    sizes = []
    collision = 0
    while missing:
        start = missing.pop()
        orbit = [start]
        for a in orbit:
            for d in nbr[a]:
                if d in missing:
                    missing.remove(d)
                    orbit.append(d)
        sizes.append(len(orbit))
        out = Counter((x, u) for (x, y) in orbit for u, v in nbr[x, y])
        assert len(out) == n*n and set(out.values()) == {len(orbit)//n}
        # Search for a product of two K-images that is outside im K.
        # A nonconstant row marginal certifies this.
        for a, d in combinations(orbit, 2):
            both = nbr[a] & nbr[d]
            if 0 < len(both) < n:
                collision += 1
        for p in psi:
            if not any(p):
                continue
            digit = Counter((p[x], p[u]) for (x, y) in orbit for u, v in nbr[x, y])
            assert len(digit) == 9 and set(digit.values()) == {len(orbit)*n//9}
    print("order", n, "forms", len(psi), "components", sorted(sizes),
          "genuine two-factor collisions", collision)
    return n**3, collision


def bit_tests():
    # Clear denominators in the two-bit inequality of switch algebra §6.
    count = 0
    for b in range(3, 23):
        for i, j in product(range(13), repeat=2):
            a, c = (12+i)**b, (12-i)**b
            d, e = (12+j)**b, (12-j)**b
            lhs = a*d+c*e+(b-1)*(a*e+c*d)
            assert lhs >= 2*b*12**(2*b)
            count += 1
        # Use z=x². The coefficients in ordinary powers may be negative.
        # Test in the basis z^j (1-z)^(b-j) on [0,1] instead.
        for j in range(b+1):
            coef = sum(comb(b, r)*comb(b, 2*k-r)*comb(b-k, j-k)
                       for k in range(j+1) for r in range(0, 2*k+1, 2)
                       if r <= b and 2*k-r <= b)
            assert coef + int(j == 0)*(b-1) >= b*comb(b, j)
    return count


def coupling(t):
    n = len(t)
    # Agreement of a form quotient at the two crosses, with cell
    # marginals counted independently in all four roles.
    cnt = 0
    for psi in forms(t):
        m = len(set(psi))
        slots = [Counter() for _ in range(4)]
        for x, y, s in product(range(n), repeat=3):
            u, v = t[s][y], t[s][x]
            assert t[u][y] == s == t[x][v]
            assert (psi[x] == psi[u]) == (psi[y] == psi[v])
            if psi[x] != psi[u]:
                continue
            for z, a in zip(slots, [(x, y), (u, y), (x, v), (u, v)]):
                z[a] += 1
            cnt += 1
        assert all(len(c) == n*n and set(c.values()) == {n//m} for c in slots)
    return cnt


def real_plane():
    T = [p for p in product(range(3), repeat=3) if sum(p) % 3 == 0]
    group = [(x-y) % 3 for x, y, z in T]
    pairs = plane()
    total = 0
    for m in product((0, 1), repeat=9):
        for g in range(3):
            # One equal-bit pair in the third class suffices for
            # three matched pairs forming a bijection of the others.
            rem = {i for i in range(9) if group[i] == g}
            k, l = next((i, j) for i, j in combinations(sorted(rem), 2)
                        if m[i] == m[j])
            used = [(i, j) for i, j, a, b in pairs if {a, b} == {k, l}]
            assert len(used) == 3
            assert {i for p in used for i in p} == set(range(9))-rem
            assert all(group[i] != group[j] for i, j in used)
            total += 1
    return total


if __name__ == "__main__":
    tables = [binary(3), binary(7), bose(3), binary(15), bose(5), extension()]
    print("atoms and collisions", tuple(map(sum, zip(*(switch_tests(t) for t in tables)))))
    print("synchronized atoms", sum(coupling(t) for t in tables))
    print("integer bit tests", bit_tests(), "plane bijections", real_plane())

