"""Finite bookkeeping tests for half-cap.md. No asymptotic claim is tested."""
from itertools import combinations, permutations, product
from random import Random


def shadow_test(n, triples, rng):
    vertices = range(n)
    owners = {}
    links = [[] for _ in vertices]
    for index, edge in enumerate(triples):
        for x, y, z in permutations(edge):
            assert (x, y) not in owners
            owners[x, y] = index
            links[z].append((x, y, index))
    configurations = {
        inds for inds in combinations(range(len(triples)), 4)
        if len(set().union(*(triples[i] for i in inds))) <= 7
    }
    triangles = sum(all((a, b) in owners for a, b in combinations(t, 2))
                    for t in combinations(vertices, 3))
    total_joins = violations = 0
    q_nontrivial = q_repeat = 0
    for link in links:
        for (x, y, i), (z, w, j) in combinations(link[::2], 2):
            assert i != j
            extra = [owners[u, v] for u in (x, y) for v in (z, w) if (u, v) in owners]
            total_joins += len(extra)
            if len(extra) > 1:
                violations += 1
            for k, l in combinations(extra, 2):
                assert tuple(sorted((i, j, k, l))) in configurations
        for (a, d, i), (b, c, j) in product(link, repeat=2):
            if (a, c) in owners and (b, d) in owners:
                if i == j:
                    q_repeat += 1
                else:
                    q_nontrivial += 1
                    assert tuple(sorted((i, j, owners[a, c], owners[b, d]))) in configurations
    assert q_repeat == 6 * len(triples)
    assert q_nontrivial <= 48 * len(configurations)
    assert violations <= 6 * len(configurations)
    assert total_joins == 3 * (triangles - len(triples))
    for _ in range(3):
        rows = {x for x in vertices if rng.getrandbits(1)}
        cols = {x for x in vertices if rng.getrandbits(1)}
        rectangles = singles = doubles = neither = pairs = 0
        column_uses = [0] * n
        for link in links:
            kept = [(x, y) for x, y, _ in link if x in rows and y in cols]
            left, right = {x for x, y in kept}, {y for x, y in kept}
            pairs += len(kept)**2
            rectangles += sum(z in owners for z in product(left, right))
            for y in right:
                column_uses[y] += 1
            for (a, d), (b, c) in product(kept, repeat=2):
                u, v = (a, c) in owners, (b, d) in owners
                singles += u
                doubles += u and v
                neither += not u and not v
        assert rectangles == singles
        assert 2 * rectangles == pairs + doubles - neither
        assert max(column_uses) <= len(rows)


def model_test(n, rng):
    # B_i is the numerator with denominator 10. W_i=(10-B_i)/20.
    vertices = range(n)
    models = [[[0] * n for _ in vertices] for _ in range(3)]
    for x in vertices:
        for y in range(x, n):
            a, b = sorted([rng.randrange(11) for _ in range(2)])
            for B, value in zip(models, [a, b-a, 10-b]):
                B[x][y] = B[y][x] = value
    def inner(A, B, x, y):
        return sum(A[x][z] * B[y][z] for z in vertices)
    kernels = []
    for B in models:
        W = [[10 - x for x in row] for row in B]
        K = [[inner(B, B, x, y) for y in vertices] for x in vertices]
        kernels.append(K)
        degree_sum = sum(map(sum, W))
        path_count = sum(sum(row)**2 for row in W)
        triangle_count = sum(W[x][y] * inner(W, W, x, y) for x, y in product(vertices, repeat=2))
        slack = sum(W[x][y] * K[x][y] for x, y in product(vertices, repeat=2))
        assert slack == 100*n*degree_sum - 20*path_count + triangle_count
    for i, j in combinations(range(3), 2):
        A, B = models[i], models[j]
        P, Q = kernels[i], kernels[j]
        overlap = 0
        for x, y in product(vertices, repeat=2):
            overlap += P[x][y] * Q[x][y]
            assert P[x][y] * Q[x][y] <= 10*n*((10-A[x][y])*P[x][y]+(10-B[x][y])*Q[x][y])
        assert overlap == sum(inner(A, B, z, w)**2 for z, w in product(vertices, repeat=2))
        assert n*n*overlap >= sum(sum(A[x]) * sum(B[x]) for x in vertices)**2


def main():
    rng = Random(1157)
    fano = [t for t in combinations(range(1, 8), 3) if t[0] ^ t[1] == t[2]]
    for mask in range(128):
        shadow_test(7, [tuple(x-1 for x in t) for i, t in enumerate(fano) if mask >> i & 1], rng)
    for _ in range(128):
        n = rng.randrange(6, 16)
        triples = list(combinations(range(n), 3))
        rng.shuffle(triples)
        used, chosen = set(), []
        for t in triples:
            pairs = set(combinations(t, 2))
            if used.isdisjoint(pairs) and rng.randrange(3):
                used.update(pairs)
                chosen.append(t)
        shadow_test(n, chosen, rng)
        model_test(n, rng)
    print("128 Fano subsets, 128 random linear systems, 768 restrictions, 128 model triples passed")


if __name__ == "__main__":
    main()
