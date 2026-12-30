"""Finite checks for the aggregate endpoint and tree arguments, stdlib only.

The trees are toy combinatorial examples, with no asymptotic number theory.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product, combinations
from random import Random

rng = Random(1109347)


def marginal(vertices):
    sums = Counter(x+y for x in vertices for y in vertices)
    energy = sum(z*z for z in sums.values())
    degrees = {x: sum(sums[x+y] for y in vertices) for x in vertices}
    assert sum(degrees.values()) == energy
    return energy, degrees


def check_marginals():
    checks = 0
    for _ in range(25):
        a = rng.sample(range(48), rng.randrange(3, 10))
        e, h = marginal(a)
        for k in range(len(a)+1):
            for subset in combinations(a, k):
                g = marginal(subset)[0]
                assert sum(h[x] for x in subset)**4 <= g*e**3
                assert g <= k**3
                checks += 1
        # The clipped expectation bound, up to float rounding.
        d = e**(1/3)
        mass = sum(min(1, (4/3)*d*h[x]/e) for x in a)
        assert d-1e-10 <= mass <= (4/3)*d+1e-10
    return checks


def check_overlap():
    checks = 0
    for q in (3, 5):
        for _ in range(20):
            a = [rng.randrange(6) for _ in range(q)]
            b = [rng.randrange(6) for _ in range(q)]
            a[0] += 1
            b[-1] += 1
            p = [Q(t, sum(a)) for t in a]
            r = [Q(t, sum(b)) for t in b]
            gap = min(sum(sorted(row, reverse=True)[q//2:]) for row in (p, r))
            for perm in permutations(range(q)):
                overlap = sum(min(p[j], r[perm[j]]) for j in range(q))
                corr = sum(p[j]*r[perm[j]] for j in range(q))
                assert overlap >= gap and q*corr >= overlap**2
                checks += 1
    return checks


def check_trees():
    # A toy alphabet of five symbols. Bad nodes may depend on the entire
    # path. Every good node has four children, and the pruned tree needs three.
    pool = tuple(range(12))
    size, depth, bound = 5, 3, 1
    factor = (len(pool)-depth)//bound
    eta = Q(1, 10)

    def children(node, p):
        excluded = (node*3+2*p+1) % size
        return [11*node+1+x+7*p for x in range(size) if x != excluded]

    @lru_cache(None)
    def cost(node, rest):
        if not rest:
            return 0
        p = rest[0]
        if (node*17+2) % len(pool) == p:
            return 1+cost(node, rest[1:])
        values = sorted(cost(v, rest[1:]) for v in children(node, p))
        return values[2]

    lists = list(permutations(pool, depth))
    for root in (1, 7):
        total = sum(factor**cost(root, indices) for indices in lists)
        assert total <= len(lists)*(1+1/eta)**depth
    # Exhaustively match all shift targets on the toy alphabet.
    def paths(node, rest, spent):
        if not rest:
            return [((), spent)]
        p = rest[0]
        if (node*17+2) % len(pool) == p:
            return [((None,)+s, z) for s, z in paths(node, rest[1:], spent+1)]
        choices = sorted(children(node, p), key=lambda v: cost(v, rest[1:]))[:3]
        return [((v-11*node-1-7*p,)+s, z) for v in choices
                for s, z in paths(v, rest[1:], spent)]

    checks = 0
    for seq in rng.sample(lists, 25):
        left, right = paths(1, seq, 0), paths(7, seq, 0)
        assert max(n for _, n in left) == cost(1, seq)
        assert max(n for _, n in right) == cost(7, seq)
        possible = set()
        for (u, n), (v, m) in product(left, right):
            options = [range(size) if x is None or y is None else [(x+y) % size]
                       for x, y in zip(u, v)]
            assert sum(x is None or y is None for x, y in zip(u, v)) <= n+m
            possible.update(product(*options))
        assert len(possible) == size**depth
        checks += len(possible)
    return len(lists), checks


if __name__ == "__main__":
    print("Quartet restrictions:", check_marginals())
    print("Permutations:", check_overlap())
    print("Tree lists and targets:", check_trees())
