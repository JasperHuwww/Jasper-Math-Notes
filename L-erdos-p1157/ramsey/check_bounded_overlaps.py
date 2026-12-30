"""Finite checks for bounded-overlaps, diffuse-slices and singleton-products."""
from itertools import product
from fractions import Fraction as Q
from math import prod
from random import Random

rng = Random(1157902)


def chi(z):
    return (-1)**bin(z).count("1")


def parity(x, y):
    return prod(chi(i & j) for i, j in zip(x, y))


def word(bases, low=0):
    return list(product(*(range(low, b+1) for b in bases)))


def xor(x, y):
    return tuple(i ^ j for i, j in zip(x, y))


def conv(bases):
    group = word(bases)
    nz = word(bases, 1)
    n = len(group)
    nr = prod(b-1 for b in bases)
    nzsize = prod(b-2 for b in bases)
    out = 0
    for _ in range(5):
        t = rng.choice(nz)
        domain = [x for x in nz if all(i != j for i, j in zip(x, t))]
        assert len(domain) == nr
        psi = {x: rng.randrange(-8, 9) for x in nz}
        v = {x: rng.randrange(-8, 9) for x in domain}
        spec = {s: sum(v[x]*parity(x, s) for x in domain) for s in group}
        coeff = {s: sum(psi[x]*parity(x, s) for x in nz) for s in group}
        # Completed frequency effects before applying P T.
        assert sum(z*z for z in spec.values()) == n*sum(z*z for z in v.values())
        after = {}
        for r in domain:
            good = [w for w in domain if all(i!=j for i, j in zip(w, r))]
            assert len(good) == nzsize
            after[r] = sum(v[w]*psi[xor(r,w)] for w in good)
            assert n*after[r] == sum(spec[s]*coeff[s]*parity(r,s) for s in group)
            out += 1
        # Both sides of the actual compressed inequality (9), before T.
        left = Q(sum(x*x for x in after.values()), nr*nzsize**2)
        right = Q(len(nz), nzsize)**2 * sum(
            Q(coeff[s], len(nz))**2 * Q(spec[s]**2, n*nr) for s in group)
        assert left <= right
    return out


def slice_id(bases):
    group = word(bases)
    n = len(group)
    f = {x: rng.randrange(-4, 5) for x in group}
    hats = {s: Q(sum(f[x]*parity(x,s) for x in group),n) for s in group}
    total = 0
    for select in product((False, True), repeat=len(bases)):
        def part(x, side):
            return tuple(i for i, b in zip(x, select) if b == side)
        exposed = word(part(bases, True))
        retained = word(part(bases, False))
        for theta in retained:
            line = [s for s in group if part(s, False) == theta]
            energy = 0
            for z in exposed:
                v = Q(sum(f[x]*parity(part(x, False), theta)
                          for x in group if part(x, True) == z),len(retained))
                assert v == sum(hats[s]*parity(part(s, True), z) for s in line)
                energy += v*v
                total += 1
            assert energy/len(exposed) == sum(hats[s]**2 for s in line)
    return total


def one_error(b):
    # Deleting 0,t from the binary group still leaves a dense matching.
    ans = 0
    for t, z in product(range(1, b+1), repeat=2):
        unmatched = [r for r in range(1, b+1) if r != t and (r ^ z) in (0,t)]
        assert len(unmatched) <= 2
        ans += 1
    return ans


def local_estimates():
    b = 2**14
    assert Q(24,25)*(1-Q(2,b-1))-Q(2,5)-Q(1,25) >= Q(1,2)
    assert Q(1,25)-Q(2,b-2) >= Q(1,b)
    assert 1024*b <= (b-2)**2
    assert 2*Q(1,8)+Q(1,16)**2 <= Q(1,2)
    assert (1-Q(2,b))**2 >= Q(1,2)
    assert Q(1,2)+Q(5,2*(b-1)) < Q(2,3)


def pure(b):
    # Exact zero-flag partial sum for functions of the first letter.
    def op(u, s):
        return u ^ s if u != s else u
    vals = [rng.randrange(-5,6) for _ in range(b)]
    a = {x: b*vals[x-1]-sum(vals) for x in range(1,b+1)}
    for u,v,w in product(a, repeat=3):
        m = {v,w}
        assert sum(a[op(u,s)] for s in a if s not in m) == -sum(
            a[op(u,s)] for s in m)
    return b**3


if __name__ == "__main__":
    local_estimates()
    print("first letter moves", sum(pure(b) for b in (3,7,15,31)))
    print("one-error matchings", sum(one_error(b) for b in (3,7,15,31,63)))
    print("slice identities", sum(slice_id(bs) for bs in
        ((7,), (3,7), (3,3,7), (1,1,1,3,3))))
    print("compressed convolution rows", sum(conv(bs) for bs in
        ((3,), (7,), (15,), (3,7), (7,7), (3,3,3))))

