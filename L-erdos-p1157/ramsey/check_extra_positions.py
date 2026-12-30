"""Local sign and injection tests for completed-grids section 6."""

from itertools import product
from random import Random

SEED = 1157280
rng = Random(SEED)


def signs():
    tested = clean = 0
    for A, B, D, E, U, V, W in product((-1, 1), repeat=7):
        # A=h(k,t), B=h(k,u), D=f(X,i), E=f(S,l)
        # U=g(p,c), V=g(X,w), W=g(S,v)
        failures = (A == D)+(B == E)+(V != -D*U)+(W != -E*U)
        assert int(V != A*B*W) <= failures
        clean += not failures
        tested += 1
    return tested, clean


def records(n):
    # Synthetic completed tables with exact mixed closures. These tests
    # impose no angle law on an entire host.
    I = list(range(0, n, 2))
    J = list(range(1, n, 2))
    seen = [set() for _ in range(4)]
    pairs = [set() for _ in range(2)]
    layers = {}
    trip = 0
    for a, i, p, j in product(range(n), I, range(n), J):
        t, u = a ^ i, p ^ j
        ell = a ^ u
        if ell not in I:
            continue
        x, v, w = t ^ j, a ^ j, i ^ p
        assert (ell ^ p) == v and (x ^ i) == v
        assert (u ^ j) == p
        for cnt, item in enumerate([(t, u, a, v), (t, u, a, w)]):
            assert item not in pairs[cnt]
            pairs[cnt].add(item)
        layers.setdefault((t, u, v, w), []).append(a)
        for k in J:
            X, S = k ^ t, k ^ u
            assert X ^ i == a ^ k == S ^ ell
            for cnt, item in enumerate([(a, i, k, p, j), (a, ell, k, p, i),
                                        (i, X, p, k, j), (ell, S, p, k, i)]):
                assert item not in seen[cnt]
                seen[cnt].add(item)
            trip += 1
    for group in layers.values():
        assert len(set(group)) == len(group)
    return len(pairs[0]), trip, len(layers)


def gains():
    cases = 0
    for n in range(1, 45):
        for _ in range(100):
            f = [rng.choice((-1, 1)) for _ in range(n)]
            z = [1 if a == 1 else rng.choice((-1, 1)) for a in f]
            e = sum(a != b for a, b in zip(f, z))
            assert sum(z) == sum(f) + 2*e
            # Add arbitrary failures on the required part.
            z = [(-a if rng.randrange(9) == 0 else a) for a in z]
            e = sum(a != b for a, b in zip(f, z))
            faults = sum(a == 1 and b == -1 for a, b in zip(f, z))
            assert sum(z) == sum(f)+2*e-4*faults
            cases += 1
    return cases


def conflicts():
    cases = 0
    for n in (4, 8, 16, 32):
        for _ in range(300):
            a, b = rng.sample(range(n), 2)
            K = [k for k in range(n) if rng.randrange(2)]
            U, V = [{k for k in K if rng.randrange(2)} for _ in range(2)]
            common = {a ^ k for k in U} & {b ^ k for k in V}
            passed = sum((b ^ z) in U and (a ^ z) in V for z in common)
            assert len(common)-passed <= len(U ^ V)
            cases += 1
    return cases


if __name__ == "__main__":
    tally = [0, 0, 0]
    for order in (2, 4, 8, 16):
        tally = [a+b for a, b in zip(tally, records(order))]
    print("seed", SEED, "sign tests and exact cases", signs(),
          "records, fourfold load tests, groups", tally, "gains", gains(),
          "conflict bounds", conflicts())
