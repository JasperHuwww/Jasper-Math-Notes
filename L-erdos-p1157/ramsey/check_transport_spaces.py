"""Exact checks for crossed-spectrum.md, sections 6 and 7."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

from check_crossed_spectrum import dot, mm

rng = Random(1157247)
counts = Counter()


def transpose(A):
    return list(zip(*A))


def tensor(A):
    return [[x*y for x in a for y in b] for a in A for b in A]


def crossed(ops):
    n = len(ops[0])
    L = [[0]*n**2 for _ in range(n**2)]
    for B in ops:
        for i, row in enumerate(tensor(B)):
            L[i] = [x+y for x, y in zip(L[i], row)]
    gram = mm(transpose(L), L)
    T = [[gram[i*n+l][k*n+j] for k, l in product(range(n), repeat=2)]
         for i, j in product(range(n), repeat=2)]
    tau = Q(sum(x*x for row in mm(T, T) for x in row), len(ops)**8)
    return T, tau


def residual(v, basis):
    r = list(v)
    for y in basis:
        a, b = dot(r, y), dot(y, y)
        r = [b*x-a*z for x, z in zip(r, y)]
        g = max(1, gcd(*r))
        r = [x//g for x in r]
    assert all(dot(y, r) == 0 for y in basis)
    assert dot(r, v) >= 0
    return tuple(r)


def square_test(u, ops, y):
    return Q(sum(dot(u, [dot(row, y) for row in B])**2 for B in ops),
             len(ops)*len(y)*dot(y, y))


def generate_basis(ops, tests, tau, eps):
    # Finite search for all normalized residuals from the actual tests.
    # This version runs on a finite probe list only.
    basis = []
    total = Q()
    while True:
        for u, v, _, _ in tests:
            y = residual(v, basis)
            if not any(y):
                continue
            p = square_test(u, ops, y)
            if p > eps**2:
                basis.append(y)
                total += p
                assert (total/len(basis))**8 * len(basis) <= tau
                assert len(basis)*eps**16 < tau
                counts["orthogonal_steps"] += 1
                break
        else:
            return basis


def overlap(u, B, y):
    return dot(u, [dot(row, y) for row in B])


def mult(cols, labels):
    def entry(a):
        s = 1
        for j in labels:
            s *= cols[j][a]
        return s
    return tuple(entry(a) for a in range(len(cols)))


def test(n, case):
    ids = list(range(n))
    indices = list(product(ids, repeat=2))
    matching = [[(x+i)%n if case == 0 or rng.random() < 0.7 else -1
                 for x in ids] for i in ids]
    sign = lambda: rng.choice((-1, 1))
    C = [[sign() for _ in ids] for _ in indices]
    U = [tuple(sign() for _ in ids) for k in ids]
    V = [tuple(sign() for _ in ids) for k in ids]
    S = [set(k for k in ids if case == 0 or rng.random() < 0.67) for _ in indices]
    scalars = [[sign() for _ in ids] for _ in indices]
    eps = Q(1+case%3, 10)
    families = []
    for odd in (0, 1):
        families.append([[[int(matching[i][x] == t)*C[w][x]**odd for t in ids]
                          for x in ids] for w, (i, j) in enumerate(indices)])
    errors = 0
    for w, (i, j) in enumerate(indices):
        for k in S[w]:
            errors += sum((U[k][x]-scalars[w][k]*C[w][x]*V[k][t])**2
                          for x, t in enumerate(matching[i]) if t >= 0)
    zeta = Q(errors, n**4)
    tests = [[], []]
    for b in (1, 2, 3, 4):
        error_sum = 0
        for labels in product(ids, repeat=b):
            u, v = mult(U, labels), mult(V, labels)
            R = []
            for w in range(n*n):
                if set(labels) <= S[w]:
                    s = 1
                    for k in labels:
                        s *= scalars[w][k]
                    R.append((w, s))
            err = sum(2*(sum(t >= 0 for t in matching[indices[w][0]]) -
                         s*overlap(u, families[b%2][w], v)) for w, s in R)
            error_sum += err
            tests[b%2].append((u, v, R, err))
            counts["products"] += 1
        assert Q(error_sum, n**(b+3)) <= b*zeta
    for dual in (False, True):
        for odd, family in enumerate(families):
            ops = [transpose(A) for A in family] if dual else family
            T, tau = crossed(ops)
            if not odd:
                bound, tau0 = T, tau
            assert tau <= tau0
            assert all(abs(x) <= y for a, b in zip(T, bound) for x, y in zip(a, b))
            counts["trace_tests"] += 1
            L = [(v, u, R, e) if dual else (u, v, R, e) for u, v, R, e in tests[odd]]
            basis = generate_basis(ops, L, tau, eps)
            for u, v, R, err in L:
                y = residual(v, basis)
                if not any(y) or not R:
                    continue
                assert square_test(u, ops, y) <= eps**2
                # Check both errors before applying the cut estimate.
                # All inner products below are on the raw integer scale.
                signed = sum(s*overlap(u, ops[w], y) for w, s in R)
                mask = sum(dot([int(any(col)) * a for col, a in
                                zip(transpose(ops[w]), v)], y) for w, _ in R)
                assert (signed-mask)**2 <= len(R)*err*dot(y, y)
                assert signed**2 <= len(R)*len(ops)*eps**2*n*dot(y, y)
                # The mask correction equals the column test of its sign.
                signs = [sum((2*int(any(col))-1)*a*z for col, a, z in
                             zip(transpose(A), v, y)) for A in ops]
                assert 2*mask-len(R)*dot(v, y) == sum(signs[w] for w, _ in R)
                assert (2*mask-len(R)*dot(v, y))**2 <= len(R)*dot(signs, signs)
                counts["residual_mask_tests"] += 1


if __name__ == "__main__":
    for n in range(2, 6):
        for case in range(6):
            test(n, case)
    print(dict(counts))
