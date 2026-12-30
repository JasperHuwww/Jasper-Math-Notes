"""Local exact checks of the marked comparison and the placement of all marks."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from check_codex_pivots import partial_latin


def trial(n, E, rng, stats, marked_all=False):
    A = range(n)
    xy = {(p, b): z for p, b, z in E}
    xz = {(p, z): b for p, b, z in E}
    yz = {(b, z): p for p, b, z in E}
    P = set(A) if marked_all else {p for p in A if rng.random() < .83}
    D = {(x, b, t) for x, b, t in E if x in P and (marked_all or rng.random() < .79)}
    DD = defaultdict(dict)
    for x, b, t in D:
        DD[t][b] = x
    # Compute the word count separately from the arm formula.
    word = 0
    for p in P:
        for t, B in DD.items():
            for z, w in product(A, repeat=2):
                s = xz.get((p, z))
                b = xz.get((p, w))
                if b in B and s in B:
                    word += (B[b], z) in xz and (B[s], w) in xz
    fib = defaultdict(set)
    direct = complement = imbalance = 0
    comparison = unsupported = failed = 0
    first = Counter()
    q = rng.randrange(1, 4)
    colors = {(b, t): rng.randrange(q) for x, b, t in D}
    for t, B in DD.items():
        for p in P:
            labels = [b for b in B if (p, b) in xy]
            U = {B[b] for b in labels}
            V = {xy[p, b] for b in labels}
            imbalance += 2*sum((x, z) in xz for x in U for z in V) - len(labels)**2
            for b, s in product(labels, repeat=2):
                r, a = B[b], B[s]
                left = (r, xy[p, s]) in xz
                right = (a, xy[p, b]) in xz
                direct += left and right
                complement += not (left or right)
        for b, s in product(B, repeat=2):
            r, a = B[b], B[s]
            if (a, b) in xy:
                first[b, s, colors[s, t]] += 1
            if (a, b) in xy or (r, s) not in xy:
                continue
            c = xy[r, s]
            if (a, c) in xz or (b, c) in yz:
                continue
            assert s not in fib[a, b, c]
            fib[a, b, c].add(s)
            for p in P:
                if (p, b) not in xy or (p, s) not in xy:
                    continue
                sign = (p, c) in xz
                cross = (r, xy[p, s]) in xz
                other = (a, xy[p, b]) in xz
                comparison += sign != other
                failed += sign == cross
                stats['marked tests'] += 1
        for b in B:
            for s, e in product(B, repeat=2):
                a, p, r = B[s], B[e], B[b]
                if (a, b) in xy or (p, b) in xy or (a, e) not in xy or (p, s) in xy:
                    continue
                if (r, e) not in xy or (r, s) not in xy:
                    continue
                v = xy[a, e]
                if (p, v) in xz or (s, v) in yz:
                    continue
                assert (a, s, t) in D and (p, e, t) in D
                assert (a, e, v) in E and r in P and (r, s, xy[r, s]) in E
                first_sign = (p, xy[r, s]) in xz
                second_sign = (a, xy[r, e]) in xz
                aux = (r, v) in xz
                if first_sign == aux and second_sign != aux:
                    assert first_sign != second_sign
                    stats['unbroken auxiliary tests'] += 1
                stats['marked auxiliary triangles'] += 1
        for b, s in product(B, repeat=2):
            r, a = B[b], B[s]
            real = (a, b) in xy
            rev = (r, s) in xy
            if real != rev:
                if rev:
                    c, x, y = xy[r, s], a, b
                else:
                    c, x, y = xy[a, b], r, s
                if (x, c) not in xz and (y, c) not in yz:
                    continue
            for p in P:
                if (p, b) not in xy or (p, s) not in xy:
                    continue
                unsupported += (((r, xy[p, s]) in xz) == ((a, xy[p, b]) in xz))
    assert word == direct and imbalance == direct-complement
    assert abs(direct+complement-unsupported-2*comparison) <= 2*failed
    assert abs(2*(direct-comparison)) <= abs(imbalance)+unsupported+2*failed
    total = sum(v*v for v in first.values())
    assert total*n*n*q >= sum(first.values())**2
    errors = 0
    reps = Counter()
    count = 0
    for t, u in product(DD, repeat=2):
        K = set(DD[t]) & set(DD[u])
        J = {b for b in K if colors[b, t] == colors[b, u]}
        for i, j in product(K, J):
            x, p = DD[t][j], DD[u][j]
            if (x, i) not in xy or (p, i) not in xy:
                continue
            count += 1
            v, w = xy[x, i], xy[p, i]
            if ((p, v) in xz) == ((x, w) in xz):
                continue
            bad = {k for k in J if ((DD[u][k], v) in xz) != ((DD[t][k], w) in xz)}
            assert j in bad
            reps[t, u, v, w] += 1
            errors += len(bad)
            stats['diagonal tests'] += 1
    assert count == total and sum(v*v for v in reps.values()) <= errors
    stats['trials'] += 1
    stats['marked rectangles'] += count
    stats['arm pairs'] += direct
    stats['discrepancies'] += comparison
    stats['nonempty fibres'] += len(fib)
    stats['repeated fibres'] += sum(len(q) > 1 for q in fib.values())


if __name__ == '__main__':
    rng = Random(1157174)
    c = Counter()
    for E in partial_latin(3):
        trial(3, E, rng, c)
    for n in (5, 6, 8, 11, 13, 16, 19, 23):
        for j in range(12):
            p, q, r = [rng.sample(range(n), n) for _ in range(3)]
            rho = rng.uniform(.37, .82)
            E = [(p[i], q[k], r[(i+k) % n]) for i, k in product(range(n), repeat=2)
                 if rng.random() < rho]
            trial(n, E, rng, c, j == 0)
    print(dict(c))
