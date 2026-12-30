"""Exact finite checks of the fibre identities, including the error charges."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def test(n, edges, cnt, masks=None):
    data, xy, xz, yz = triangles(n, edges)
    lists = defaultdict(dict)
    keys = set()
    for a, b, c, r, s, t in data.values():
        assert (b, s, t) not in keys
        keys.add((b, s, t))
        fibre = lists[a, b, c]
        assert s not in fibre
        fibre[s] = r, t
    cnt["systems"] += 1
    for (a, b, c), rows in lists.items():
        A = {p for p in range(n) if (p, b) in xy}
        if masks is not None:
            A.intersection_update(masks[b])
        W = {p: 1 if ((p, c) in xz) == ((a, xy[p, b]) in xz) else -1 for p in A}
        V = {}
        for sigma in (-1, 1):
            Z, U, D, err = {}, {}, {}, {}
            for s, (r, t) in rows.items():
                D[s], V[s], Z[s], U[s] = set(), set(), {}, {}
                baseline = neg = err[s] = 0
                for p in A:
                    f = 2*int((p, s) in xy)-1
                    h = 2*int((s, xy[p, b]) in yz)-1
                    g = 2*int((p, t) in xz)-1
                    if f == h:
                        D[s].add(p)
                        if f == 1:
                            V[s].add(p)
                    Z[s][p] = (f+h)//2
                    U[s][p] = sigma*g*((f-h)//2)
                    val = Z[s][p]+U[s][p]
                    assert val == (f if g == sigma else h)
                    baseline += val == 1
                    neg += val == 1 and W[p] == -1
                    err[s] += val != W[p]
                    cnt["branch cells"] += 1
                assert len(A)+sum(W.values()) == 2*(baseline+err[s]-2*neg)
            for s, j in product(rows, repeat=2):
                change = len(D[j]-D[s])
                ip = sum(U[s][p]*Z[j][p] for p in A)
                assert abs(ip-change) <= 2*(err[s]+err[j])
                assert sum((p, s) not in xy for p in V[j]) <= change+err[s]+err[j]
                cnt["mixed tests"] += 1
                cnt["off diagonal"] += s != j
        for j in rows:
            # Counts below use a common denominator n times the squared list size.
            miss = sum((p, s) not in xy for s in rows for p in V[j])
            singles = len(rows)*len(V[j])-miss
            both = equal = boxed = 0
            for z in range(n):
                good = [s for s in rows if yz.get((s, z)) in V[j]]
                both += len(good)**2
                equal += len(good)
                for s, d in product(good, repeat=2):
                    if s != d and (yz[s, z], d) in xy and (yz[d, z], s) in xy:
                        boxed += 1
            assert singles**2 <= n*both
            assert both <= 2*miss*len(rows)+equal+boxed
            cnt["activation tests"] += 1
            cnt["nontrivial fibres"] += int(len(rows) >= 2)


def main():
    cnt = Counter()
    rng = Random(82971)
    for n in range(1, 4):
        for edges in partial_latin(n):
            test(n, edges, cnt)
    for n in range(4, 17):
        for trial in range(24):
            rows, cols = (rng.sample(range(n), n) for _ in range(2))
            edges = [(p, s, (rows[p]+cols[s]) % n)
                     for p, s in product(range(n), repeat=2) if rng.randrange(2)]
            test(n, edges, cnt)
    # Disjoint representations at a single outer triple, with spectator matchings.
    for n in range(4, 14):
        test(n, [(0, i, i) for i in range(1, n)]
                + [(i, 0, i) for i in range(1, n)]
                + [(i, i, 0) for i in range(1, n)], cnt)
    assert cnt["off diagonal"] > 0
    print(dict(cnt))


if __name__ == "__main__":
    main()
