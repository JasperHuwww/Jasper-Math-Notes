"""Finite accounting checks for rectangle-centres.md. No asymptotic inference."""
from collections import Counter
from itertools import product
from random import Random
from math import log

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def test_switch(n, E, radii, rng, stats):
    arcs, xy, xz, yz = triangles(n, E)
    x, y, z = radii
    v = range(n)
    k = rng.randrange(1, max(n // 4, 2))
    S = {b for b in v if y[b] <= k}
    left, right = {}, {}
    for tau in arcs.values():
        a, b, c, r, s, t = tau
        if b not in S or s not in S:
            continue
        assert abs(x[a]-x[r]) <= 2*k
        for p in v:
            if (p, b) not in xy:
                continue
            w = xy[p, b]
            W = ((p, c) in xz) == ((a, w) in xz)
            i = (p, s) in xy
            j = (s, w) in yz
            if i and not j:
                key = (b, s, t, xy[p, s])
                assert key not in left
                left[key] = (tau, p, W)
            if j and not i:
                key = (s, b, w, t)
                assert key not in right
                right[key] = (tau, p, W)
    good = set()
    for key in left.keys() & right.keys():
        (a, b, c, r, s, t), p, W = left[key]
        (q, S2, w, i, B2, u), test, W2 = right[key]
        assert s == S2 and b == B2 and a == test and p == i
        assert w == xy[p, b] and q == yz[b, xy[p, s]]
        stats['paired'] += 1
        e1 = ((i, c) in xz) == ((r, u) in xz)
        e2 = ((q, t) in xz) == ((r, u) in xz)
        assert (W != W2) == (e1 != e2)
        if W == W2:
            good.add(key)
            stats['equal'] += 1
    stats["unpaired"] += len(left) + len(right) - 2*len(left.keys() & right.keys())
    for r1, r2 in product([0, k, n//3], repeat=2):
        def ledger(table, j, l):
            return sum(not W and x[tau[3]] <= j and x[p] <= l
                       for tau, p, W in table.values())
        diff = ledger(left, r1, r2) - ledger(right, r2, r1)
        discrepancy = 0
        for key in good:
            (a, b, c, r, s, t), p, W = left[key]
            if not W and x[p] <= r2 and (x[a] <= r1) != (x[r] <= r1):
                assert abs(x[r]-r1) <= 2*k
                discrepancy += 1
        bad = len(set(left) | set(right)) - len(good)
        assert abs(diff) <= discrepancy + bad
        assert discrepancy <= len(S)**2 * n * sum(abs(d-r1) <= 2*k for d in x)
        stats["switch bounds"] += 1


def test_triples(n, E, radii, rng, stats):
    x, y, z = radii
    for i, b, t in E:
        assert abs(x[i]-y[b]) <= z[t] <= x[i]+y[b]
        stats["distance triples"] += 1
    k = rng.randrange(max(n//5, 1))
    r = rng.randrange(k, max(k+1, n//2+1))
    for b in range(n):
        if y[b] > k:
            continue
        image = {t for i, j, t in E if j == b and x[i] <= r}
        restricted = {t for i, j, t in E if j == b and z[t] <= r}
        assert all(abs(z[t]-r) <= k for t in image ^ restricted)
        stats["annulus"] += 1
    # Fresh-label Jensen with the actual size of the enlarged label window.
    for dual in (False, True):
        X, Z = (z, x) if dual else (x, z)
        cells = {(t, b): i for i, b, t in E} if dual else {(i, b): t for i, b, t in E}
        weights = [rng.randrange(1, 10) if a <= k else 0 for a in X]
        selected = {t for t in range(n) if Z[t] <= r and rng.randrange(2)}
        hit = {(i, t) for (i, b), t in cells.items()}
        W = sum(weights)
        d = {t: sum(weights[i] for i in range(n) if (i, t) in hit) for t in selected}
        q = sum(d.values())
        R = sum(a <= r+k for a in y)
        miss = sum(a*(W-a) for a in d.values())
        joint = faults = 0
        for b in range(n):
            acts = [(i, t) for (i, j), t in cells.items()
                    if b == j and t in selected and weights[i]]
            assert not acts or y[b] <= r+k
            joint += sum(weights[i] for i, t in acts)**2
            faults += sum(weights[i]*weights[j]
                          for (i, t), (j, u) in product(acts, repeat=2)
                          if (i, u) in hit and (j, t) in hit)
        assert q*q <= R*joint
        assert joint <= 2*miss + faults
        stats["activation"] += 1


def spectral(n, rng, stats):
    # Singular data of a sign convolution matrix on a binary group.
    signs = [rng.choice((-1, 1)) for _ in range(n)]
    chars = [[1-2*(bin(a & j).count("1") % 2) for j in range(n)] for a in range(n)]
    lamb = [sum(x*y for x, y in zip(v, signs)) for v in chars]
    order = sorted(range(n), key=lambda a: -abs(lamb[a]))
    rank = rng.randrange(1, n)
    A = [sum(lamb[a]*chars[a][j] for a in order[:rank]) for j in range(n)]
    g = [n*x for x in signs]
    assert sum(a*a for a in A) == sum(a*b for a, b in zip(A, g))
    stats["heads with overshoot"] += max(map(abs, A)) > n
    for _ in range(10):
        C = [i for i in range(n) if rng.randrange(2)]
        U = [i for i in range(n) if rng.randrange(2)]
        err = sum(abs(sum(A[i ^ t]*(g[i ^ t]-A[i ^ t]) for t in U)) for i in C)
        # Means use n^2 and the integer A is scaled by n.
        assert err**2 <= rank * lamb[order[rank]]**2 * n**6
        stats["rank tests"] += 1


def entropy_audit(rng, stats):
    # Check transcript conditioning, chain-rule charge and comparison masks.
    for _ in range(250):
        m, n = rng.randrange(2, 15), rng.randrange(2, 15)
        u = [[rng.choice((-1, 1)) for _ in range(5)] for _ in range(m)]
        v = [[rng.choice((-1, 1)) for _ in range(5)] for _ in range(n)]
        arr = [[rng.randrange(10) for _ in range(n)] for _ in range(m)]
        den = sum(map(sum, arr))
        if not den:
            continue
        def H(ws):
            t = sum(ws)
            return sum(w*log(t/w, 2) for w in ws if w)/t
        def sums(rows):
            return [sum(arr[i][j] for i in rows) for j in range(n)]
        groups = [list(range(m))]
        init = H(sums(groups[0]))
        bill = 0
        for step in range(5):
            Hbefore = sum(sum(sums(g))*H(sums(g)) for g in groups)/den
            extra = shift = 0
            nextgroups = []
            j0 = rng.randrange(5)
            for g in groups:
                s = sums(g)
                t = sum(s)
                one = [i for i in g if u[i][j0] > 0]
                neg = [i for i in g if u[i][j0] < 0]
                a = sums(one)
                extra += (t*H([sum(a),t-sum(a)]) -
                          sum(y*H([x,y-x]) for x,y in zip(a,s) if y))/den
                shift += 2*sum(v[j][j0]*(a[j]-s[j]*sum(a)/t) for j in range(n))/den
                for cell in (one, neg):
                    if sum(sums(cell)):
                        nextgroups.append(cell)
                stats["transcript cells"] += 1
            Hafter = sum(sum(sums(g))*H(sums(g)) for g in nextgroups)/den
            assert abs(Hbefore - Hafter - extra) < 1e-10
            assert shift**2 <= 2*log(2)*extra + 1e-10
            bill += extra
            groups = nextgroups
            assert len(groups) <= 2**(step+1)
            for A in (2, 3, 5):
                lost = sum(sum(sums(g)) for g in groups if A*2**(step+1)*sum(sums(g)) < den)
                assert A*lost <= den
                stats["transcript mass"] += 1
        assert bill <= init + 1e-10
        stats["information experiments"] += 1


def main():
    stats = Counter()
    rng = Random(700947)
    for n in (1, 2, 3):
        radii = ([0]*n, [0]*n, [0]*n)
        for E in partial_latin(n):
            test_switch(n, E, radii, rng, stats)
            stats["small systems"] += 1
    for n in (5, 7, 9, 13, 16, 23, 31):
        for _ in range(28):
            x, y, z = (rng.sample(range(n), n) for _ in range(3))
            inv = {t: i for i, t in enumerate(z)}
            E = [(i, b, inv[(x[i]+y[b]) % n]) for i, b in product(range(n), repeat=2)
                 if rng.randrange(10) < 6]
            radii = tuple([min(a, n-a) for a in v] for v in (x, y, z))
            test_triples(n, E, radii, rng, stats)
            test_switch(n, E, radii, rng, stats)
    for n in (8, 16, 32, 64):
        for _ in range(50):
            spectral(n, rng, stats)
    entropy_audit(rng, stats)
    from fractions import Fraction as Q
    L = Q(15, 32)+Q(1, 1000)
    assert (Q(487, 1000)-L)**2 > 4*Q(7, 10)/10000  # log 2 < 7/10
    assert Q(499, 1000)**2/L-Q(3, 2)+Q(500, 501) > Q(1, 40)
    assert 2*Q(499, 1000)/L > 2
    print(dict(stats))


if __name__ == "__main__":
    main()
