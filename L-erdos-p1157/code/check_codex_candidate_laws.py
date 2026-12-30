"""Exact small checks of the list estimates and the order of coupled words."""
from collections import Counter
from itertools import permutations, product, combinations
from math import prod
from random import Random

rng = Random(12233)
counts = Counter()


def check_mixture(n):
    k = rng.randrange(2, n+1)
    g = [[rng.choice((-1, 1)) for _ in range(n)] for _ in range(n)]
    keys = [(rng.sample(range(n), k), rng.choices(range(n), k=k)) for _ in range(3)]
    weights = [rng.randrange(1, 6) for _ in keys]
    for X, W in keys:
        err = max(sum(g[x][w] != 1 for x in X) for w in W)
        assert sum(g[x][w] for x in X for w in W) >= k*(k-2*err)
        diagonal = sum(g[x][w] == -1 for x, w in zip(X, W))
        assert max(Counter(W).values()) <= err + k-diagonal
        # The independent-set estimate with one-sided correlation.
        for m in range(1, len(set(W))+1):
            for S in combinations(sorted(set(W)), m):
                high = max([0] + [sum(row[a]*row[b] for row in g)
                                  for a, b in combinations(S, 2)])
                response = max(0, k-2*err)
                assert m*response**2 <= k*(n + (m-1)*high)
                counts["responses"] += 1
    for r in range(1, min(k, 3)+1):
        tuples = list(permutations(range(n), r))
        one = Counter()
        joint = Counter()
        for (X, W), weight in zip(keys, weights):
            q = Counter(W)
            for w in tuples:
                mass = weight*prod(q[j] for j in w)
                one[w] += mass
                for x in permutations(X, r):
                    joint[x, w] += mass
        # One denominator sum(weights)*k^r, joint denominator sum(weights)*k^(2r).
        lower = max(0, k-r*(r-1)//2)
        for w in tuples:
            assert sum(joint[x, w] for x in tuples) >= lower*k**(r-1)*one[w]
        assert n**r*sum(v*v for v in joint.values()) >= (
            lower**2*k**(2*r-2)*sum(v*v for v in one.values()))
        counts["joint costs"] += 1


def transpose(A):
    return list(zip(*A))


def multiply(A, B):
    cols = transpose(B)
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in A]


def block(A, B, diagonal):
    zero = [0]*len(A)
    return ([list(row)+zero if diagonal else zero+list(row) for row in A] +
            [zero+list(row) if diagonal else list(row)+zero for row in B])


def error(A, B, sign):
    return sum((x-sign*y)**2 for row, col in zip(A, B) for x, y in zip(row, col))


def check_word(n):
    g = [[rng.choice((-1, 1)) for _ in range(n)] for _ in range(n)]
    J = block(g, transpose(g), True)
    L, R, costs = [], [], []
    for _ in range(n):
        signs = rng.choices((-1, 1), k=n)
        q = rng.sample(range(n), n)
        U = [[signs[x]*int(q[x] == z) for z in range(n)] for x in range(n)]
        L.append(block(U, transpose(U), False))
        R.append(block(transpose(U), U, False))
        costs.append(error(multiply(L[-1], J), multiply(J, R[-1]), -1))
        failures = sum(signs[x]*g[y][q[x]] == signs[y]*g[x][q[y]]
                       for x, y in product(range(n), repeat=2))
        assert costs[-1] == 8*failures
        counts["one-letter matrices"] += 1
    for length in range(1, 7):
        seed = rng.choices(range(n), k=length)
        total = 0
        for offset in range(n):
            word = [(i+offset) % n for i in seed]
            left = right = J
            for i in reversed(word):
                left = multiply(L[i], left)
            for i in word:
                right = multiply(right, R[i])
            cost = error(left, right, (-1)**length)
            assert cost <= length*sum(costs[i] for i in word)
            total += cost
            counts["words"] += 1
        assert total <= length**2*sum(costs)
        counts["coupled laws"] += 1


if __name__ == "__main__":
    for n in range(2, 7):
        for run in range(12):
            check_mixture(n)
            check_word(n)
    print(dict(counts))
