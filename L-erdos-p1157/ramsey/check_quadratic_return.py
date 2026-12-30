"""Exact finite tests for quadratic-return, including non-identical derivative laws."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

rng = Random(1157924)


def dot(a,b):
    return bin(a & b).count("1") % 2


def model(n):
    count = 0
    for _ in range(32):
        matrix = [rng.randrange(1 << n) for _ in range(n)]
        def M(x,y):
            return sum(dot(r,y) for i,r in enumerate(matrix) if x >> i & 1) & 1
        def q(x):
            return M(x,x)
        for a,b,c in permutations(range(n),3):
            i, j0, k0 = 1 << a, 1 << b, 1 << c
            for _ in range(4):
                z, x, u = [rng.randrange(1 << n) for _ in range(3)]
                z &= ~i
                j, k = rng.randrange(2)*j0, rng.randrange(2)*k0
                x = (x & ~(j0 | k0)) | (z & j0) | k
                u = (u & ~(j0 | k0)) | (z & k0) | j
                y = x ^ z ^ j
                v = u ^ z ^ k
                s = x ^ u ^ z
                assert (u ^ y ^ j) == s == (x ^ v ^ k)
                assert ((u ^ y) & j0) == ((x ^ v) & k0) == 0
                assert not (x ^ y) & i and not (u ^ v) & i
                B1 = M(x,y) ^ q(x) ^ q(y) ^ q(j) ^ M(z,j)
                B2 = M(u,v) ^ q(u) ^ q(v) ^ q(k) ^ M(z,k)
                assert M(u^j,y^j) ^ M(x^k,v^k) == B1 ^ B2 ^ q(z) ^ q(s)
                count += 1
    return count


def derivative(n):
    # Rank-free estimate (14) with the actual uniform zero position.
    V = range(1 << n)
    count = 0
    for _ in range(16):
        matrix = [rng.randrange(1 << n) for _ in range(n)]
        P = [r ^ sum((matrix[j] >> i & 1) << j for j in range(n))
             for i,r in enumerate(matrix)]
        signs = [rng.choice([-1,1]) for _ in range(n)]
        weights = Counter(P)
        order = sorted(weights,key=lambda x:(-weights[x],x))
        for m in range(0,n+1):
            keep = set(order[m:])
            vec = [sum(t*(-1)**dot(y,p) for y,t in zip(P,signs) if y in keep)
                   for p in V]
            total = sum(v*v*(n-bin(p).count("1")) for p,v in enumerate(vec))
            val = Q(total, n*n*n*(1 << (n-1)))
            assert val <= Q(1,m+1)+Q(1,n)
            count += 1
    return count


def fibre():
    # Finite affine supports. The point law on the old side is allowed
    # to be concentrated arbitrarily inside the uniform fresh support.
    count = 0
    V = range(4)
    for r in V:
        for t in V:
            if not r and t:
                continue
            support = [v for v in V if dot(v,r)==(t & 1)]
            for old in support:
                for h in product((0,1), repeat=4):
                    for q in V:
                        assert not h[q ^ old] or sum(h[q ^ d] for d in support) > 0
                        count += 1
    return count


def erasure_gap(n):
    # Q(p) is the sum of all unordered pairs of bits.
    # D_i(p) is the total parity off the i-th bit.
    # At the erased bit it equals full parity exactly.
    old, full = Counter(), Counter()
    for i in range(n):
        for p in range(1 << n):
            err = dot(p,(1 << n)-1) ^ dot(p, ((1 << n)-1) ^ (1 << i))
            full[err] += 1
            if not p >> i & 1:
                old[err] += 1
    assert old == Counter({0:n*(1 << (n-1))})
    assert full[0] == full[1] == old[0]
    return sum(full.values())


def tilt():
    # Finite row law independent of the two base states.
    # Check preservation of the side marginal without any assumption
    # that the side bits are independent of their own row.
    law = [Q(1,7),Q(2,7),Q(4,7)]
    count = 0
    for part in ((0,0,0),(0,1,1),(0,1,2)):
        for _ in range(24):
            marks = [[rng.randrange(7) for _ in law] for _ in range(2)]
            first = Counter()
            pair = Q(0)
            for z,i,j in product(range(2), range(3), range(3)):
                if part[i] != part[j]:
                    continue
                mass = sum(a for a,k in zip(law,part) if k == part[i])
                w = Q(1,2)*law[i]*law[j]/mass
                first[z,i] += w
                pair += w*marks[z][i]*marks[z][j]
                count += 1
            assert all(first[z,i] == law[i]/2 for z,i in first)
            assert pair >= sum(w*marks[z][i] for (z,i),w in first.items())**2
    return count


if __name__ == "__main__":
    print("sides", model(7))
    print("derivative", sum(derivative(n) for n in range(3,10)))
    print("support",fibre())
    print("erasure",erasure_gap(10))
    print("tilt",tilt())
