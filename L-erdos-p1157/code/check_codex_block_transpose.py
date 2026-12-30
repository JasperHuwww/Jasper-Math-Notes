"""Block transposition tests on arbitrary finite masks, with every defect kept."""
from collections import Counter
from itertools import product, permutations
from random import Random


rng = Random(12234)
counts = Counter()


def check(m, xor):
    n = 2*m
    all_indices = range(n)
    bit = lambda x: x//m
    Q = {}
    for bx, by in product(range(2), repeat=2):
        X, Y, Z = (rng.sample(range(m), m) for _ in range(3))
        for x, y in product(range(m), repeat=2):
            t = (X[x]+Y[y]) % m
            Q[x+bx*m, y+by*m] = (x ^ y if xor else Z[t]) + (bx ^ by)*m
    T = {(i, t): x for (x, i), t in Q.items()}
    N = {(t, x): i for (x, i), t in Q.items()}
    assert len(T) == len(N) == n*n
    f = {(x, i): rng.choice((-1, 1)) for x, i in Q}
    g = {(x, t): f[x, i] for (x, i), t in Q.items()}
    h = {(i, t): f[x, i] for (x, i), t in Q.items()}
    multiplicity = Counter()
    for x, i in Q:
        if f[x, i] != 1:
            continue
        t = Q[x, i]
        for j in all_indices:
            u = Q[x, j]
            if j != i and f[x, j] == h[i, u] == 1:
                multiplicity[T[i, u], j, t] += 1
    for bx, by in product(range(2), repeat=2):
        X = [x for x in all_indices if bit(x) == bx]
        I = [i for i in all_indices if bit(i) == by]
        R = [r for r in all_indices if bit(r) != bx ^ by]
        D = rng.sample(R, rng.randint(1, m))
        common = lambda a, b: 4*sum(g[a, r]*g[b, r] for r in D) >= len(D)
        degree = {a: sum(common(a, b) for b in X) for a in X}
        samples = []
        second = [set() for _ in range(5)]
        old_block = [r for r in all_indices if r not in R]
        lifts = [set() for _ in range(4)]
        for x, i, j in product(X, I, I):
            if f[x, i] < 0 or f[x, j] < 0 or i == j:
                continue
            t, u = Q[x, i], Q[x, j]
            a, b = T[i, u], T[j, t]
            if h[i, u] == 1 and h[j, t] == -1:
                # One of the four crossing cells is missing. Count the ambient
                # row choices and check the product expansion including defects.
                weights = [0]*16
                selected = 0
                used = set()
                for s in range(m*(1-bx), m*(2-bx)):
                    bits = (f[s, i], f[s, j], g[s, t], -g[s, u])
                    for mask in range(16):
                        term = 1
                        for slot, val in enumerate(bits):
                            if (mask >> slot) & 1:
                                term *= val
                        weights[mask] += term
                    if min(bits) != 1:
                        continue
                    selected += 1
                    ii, jj, tt, uu = N[t, s], N[u, s], Q[s, i], Q[s, j]
                    assert ii not in used
                    used.add(ii)
                    cells = [(x, i, t, ii, tt, -1), (x, j, u, jj, uu, 1),
                             (a, i, u, jj, tt, 1), (b, j, t, ii, uu, 1)]
                    valid = True
                    for slot, (row, label, value, l, w, sign) in enumerate(cells):
                        key = (row, label, s, j if slot == 0 else
                               i if slot == 1 else x)
                        assert key not in second[slot]
                        second[slot].add(key)
                        assert Q[row, label] == value
                        assert f[row, label]+f[s, label]+g[s, value] >= 1
                        assert sign == -f[row, label]*f[s, label]*g[s, value]
                        valid &= Q[row, l] == w and f[row, l] == sign
                        counts["row slide slots"] += 1
                    if not valid:
                        continue
                    counts["intact slides"] += 1
                    assert T[ii, uu] == b and T[jj, tt] == a
                    for r in old_block:
                        key = (x, ii, jj, r, s)
                        assert key not in second[-1]
                        second[-1].add(key)
                        if g[x, r] == h[ii, r] == 1:
                            counts["second activations"] += 1
                            y, z, k = T[ii, r], T[jj, r], N[r, x]
                            if Q[y, k] == tt and Q[z, k] == uu:
                                bad = (f[y, k] != 1,
                                       f[z, k] != -h[jj, r],
                                       g[y, uu]*g[z, tt] != -f[y, k]*f[z, k],
                                       g[y, uu]*g[b, r] != -h[ii, uu],
                                       g[z, tt]*g[a, r] != -h[jj, r]*h[jj, tt],
                                       h[ii, uu]*h[jj, tt] != 1)
                                assert (g[a, r] != g[b, r]) == (sum(bad) % 2 == 1)
                                counts["second parity"] += 1
                assert sum(weights) == 16*selected
                counts["activation expansions"] += 1
            for p in old_block:
                first = -h[i, u]*g[a, p]
                last = -h[j, t]*g[b, p]
                assert (first == last) == ((h[i, u] == h[j, t]) ^ (g[a, p] != g[b, p]))
                if h[i, p] == 1:
                    assert (first == g[T[i, p], u]) == (
                        g[a, p]*g[T[i, p], u] == -h[i, p]*h[i, u])
                counts["transposed move tests"] += 1
            if h[i, u] == 1 and h[j, t] == -1 and common(a, b):
                samples.append((a, b, j, t))
            for r in R:
                A, B, C = g[x, r], h[i, r], h[j, r]
                if not (A == 1 or B == C == 1):
                    continue
                y, z, k = T[i, r], T[j, r], N[r, x]
                for seen, key in zip(lifts, [(k, y, z, r), (i, y, a, x),
                                             (j, z, b, x), (x, i, j, r)]):
                    assert key not in seen
                    seen.add(key)
                counts["activated angles"] += 1
                if Q[y, k] != t or Q[z, k] != u:
                    counts["entry exceptions"] += 1
                    continue
                defects = (f[y, k] != -A*B, f[z, k] != -A*C,
                           g[y, u]*g[z, t] != -f[y, k]*f[z, k],
                           g[y, u]*g[a, r] != -B*h[i, u],
                           g[z, t]*g[b, r] != -C*h[j, t],
                           h[i, u]*h[j, t] != -1)
                assert (g[a, r] != g[b, r]) == (sum(defects) % 2 == 1)
                counts["parity identities"] += 1
                counts["no-defect angles"] += int(not any(defects))
        for side in range(2):
            for threshold in (1, 2, 4, n):
                small = Counter()
                for sample in samples:
                    a, b, j, t = sample
                    vertex = sample[side]
                    mass = multiplicity[a, j, t]
                    assert mass >= 1
                    if mass*degree[vertex] <= threshold:
                        small[vertex] += 1
                assert max(small.values(), default=0) <= n*threshold
                counts["local loads"] += len(X)
        records = set()
        for x, p in permutations(X, 2):
            for i, j in permutations(I, 2):
                for r in R:
                    if min(g[x, r], g[p, r], h[i, r], h[j, r]) < 0:
                        continue
                    image = T[i, r], T[j, r], N[r, x], N[r, p]
                    key = (x, p, i, j, image)
                    assert key not in records
                    records.add(key)
                    assert Q[image[0], i] == r
                    if all(Q[T[l, r], N[r, w]] == Q[w, l] and
                           f[T[l, r], N[r, w]] == -f[w, l]
                           for w, l in product((x, p), (i, j))):
                        counts["intact rectangles"] += 1
        counts["rectangle images"] += len(records)
    counts["squares"] += 1


if __name__ == "__main__":
    for m in (2, 3, 4, 5, 6, 8):
        for run in range(16):
            check(m, m in (2, 4, 8) and run % 2 == 0)
    print(dict(counts))
