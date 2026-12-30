"""Independent finite tests for cross-trees.md. No network or nonstandard libraries."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations as choose
from math import comb
from random import Random
from check_components import components
from check_closures import closure
from clustercheck import layer, petals

stats = Counter()


def upper(r, m):
    if m == 2:
        return 1
    i = next(i for i in range(3, m+1) if comb(i, 2) >= m)
    return min(comb(m, 2) - max(m - 1 - r, 0), 2*m-3 + (r-1)*(2*m-3-i)//2)


def connectivity(edges):
    V = set().union(*edges)
    reached = {min(V)}
    size = 0
    while len(reached) != size:
        size = len(reached)
        for e in edges:
            if reached.intersection(e):
                reached.update(e)
    assert reached == V
    return len(V)


def audit(H, r, previous=None, full=True):
    cs = list(components(H))
    owner = {a: i for i, (_, K, _) in enumerate(cs) for a in K}
    if previous is not None:
        ids = []
        for _, K, _ in previous:
            hosts = {owner[a] for a in K}
            assert len(hosts) == 1
            ids.extend(hosts)
        assert len(set(ids)) == len(ids)
        stats['nonmergers'] += len(ids)
    covered = {p for e in H for p in choose(sorted(e), 2)}
    for B, K, L in cs:
        A, m = len(K), len(B)
        assert A <= upper(r, m) and L == A-m+1
        assert len(set().union(*(H[i] for i in B))) == (r-2)*m+3
        F = 0
        for i in B:
            edges = [H[j]-H[i] for j in B if tuple(sorted((i, j))) in K]
            d = Counter(z for e in edges for z in e)
            F += sum(comb(t-1, 2) for t in d.values())
            assert connectivity(edges) == 1+(r-2)*len(edges)
        assert F == L-m+2 and F-m == 3*L-2*A
        stats['components'] += 1
        if full:
            data = defaultdict(list)
            for i, j in K:
                for x in H[i]-H[j]:
                    for y in H[j]-H[i]:
                        p = tuple(sorted((x, y)))
                        if p not in covered:
                            data[p].append((i, j))
            for edges in data.values():
                assert connectivity(edges) == len(edges)+1
                stats['trees'] += 1
                stats['nontrivial'] += len(edges) > 1
            # Reconstruct a growth order from an arbitrary member angle.
            order = list(max(K))
            points = H[order[0]] | H[order[1]]
            while len(order) < m:
                f = min(i for i in B if i not in order and len(H[i] & points) >= 2)
                order.append(f)
                points |= H[f]
            assert sum(not any(H[g] & (H[i]-H[j]) and H[g] & (H[j]-H[i])
                               for g in order[:max(order.index(i), order.index(j))])
                       for i, j in K) == 1
        if r == 3 and m >= 8 and F >= m-1:
            targets = petals([H[i] for i in sorted(B)],
                             {(sorted(B).index(i), sorted(B).index(j)) for i, j in K})
            assert targets
            for i, j in targets:
                pair = sorted(B)[i], sorted(B)[j]
                D = B & closure(H, pair)[0]
                assert len(D) >= 2 and F <= 2*(m-len(D))
                assert (2*len(D) <= m+1 and not any(set(a) <= D for a in K))
                stats['overlaps'] += 1
    return cs


def growth(r, rng):
    H = [frozenset(range(r)), frozenset([0, *range(r, 2*r-1)])]
    n = 2*r-1
    cs = audit(H, r)
    for step in range(12):
        pairs = set(choose(range(n), 2)) - {p for e in H for p in choose(sorted(e), 2)}
        if step % 4:
            K = cs[0][1]
            pairs = {tuple(sorted((x, y))) for i, j in K for x in H[i]-H[j]
                     for y in H[j]-H[i]} & pairs or pairs
        pair = rng.choice(sorted(pairs))
        H.append(frozenset([*pair, *range(n, n+r-2)]))
        n += r-2
        cs = audit(H, r, cs)
    stats['histories'] += 1


def thresholds(r, s):
    tau = max(3-3*Q(m-1, upper(r, m)) for m in range(2, s+1))
    b = min(Q(m, upper(r, m)) for m in range(2, s+1))
    local = min(1, Q(s-2, 2*(r-2)))
    old = min(3-Q(6, s), Q(3*r, r+1))
    assert tau <= min(old, 3-Q(3*(s-1), (r+1)*s-3*r))
    assert b >= min(2, Q(s, (r+1)*s-3*r))
    flag = lambda x: Q(2*(r-1), r) / (2*(r-2)+x)
    # Compare simultaneously to both of the previous basic inequalities.
    prevb = min(2, Q(1, r+1)+Q(3*r, (r+1)*comb(s, 2)))
    projection = Q((r-1)*(s-1), r*((r-2)*(s-1)+1))
    prior = min((local+old/(r-1))/r, flag(prevb), projection)
    now = min((local+tau/(r-1))/r, flag(b), projection)
    assert now <= prior
    return prior, now


def rounding(r, s, tau, colors):
    C = min(Q(1), Q(s-2, 2*(r-2)))
    b = 1+tau/(C*(r-1))
    a = b.numerator//b.denominator
    x = Q(r, colors)/C
    w = 0 if C == 1 else 2*r-6
    return (2*a+1-b)*x-a*(a+1)-w*x*(b-x)


def compare(r, s):
    pre, post = thresholds(r, s)
    old = min(3-Q(6, s), Q(3*r, r+1))
    tau = max(3-3*Q(m-1, upper(r, m)) for m in range(2, s+1))
    result = []
    for t, rate in [(old, pre), (tau, post)]:
        c = (rate.denominator-1)//rate.numerator
        while rounding(r, s, t, c+1) > 0:
            c += 1
        result.append(c)
    return result


if __name__ == "__main__":
    rng = Random(490245)
    for r in range(3, 10):
        for rep in range(24):
            growth(r, rng)
    for m in range(2, 9):
        for H in layer(m):
            audit(H, 3)
            stats['cache'] += 1
    H = [frozenset(x) for x in 'abc ade bdf afg beh ahi bgj dgk dhl efm egn'.split()]
    audit(H, 3)
    print(dict(stats))
    assert stats['overlaps'] > 0
    raised = []
    for r in range(3, 22):
        for s in range(3, 61):
            old, new = thresholds(r, s)
            colors = lambda x: (x.denominator-1)//x.numerator
            if colors(new) > colors(old):
                raised.append((r, s+1, str(old), str(new), colors(old), colors(new)))
    print('strict colour changes vs many and basic flag', len(raised), raised[:15])
    for r, k, c in [(6, 9, 5), (14, 22, 14), (11, 15, 12), (13, 22, 12), (4, 6, 3)]:
        s = k-1
        tt = max(3-3*Q(m-1, upper(r, m)) for m in range(2, s+1))
        old = min(3-Q(6, s), Q(3*r, r+1))
        print(r, k, c, old, tt, rounding(r, s, old, c), rounding(r, s, tt, c), compare(r, s))
    print('strict changes with rounding', [(r, s+1, *x) for r in range(3, 35)
          for s in range(r+2, 2*r+1) if (x := compare(r, s))[0] < x[1]])
    for s in range(11, 10001):
        b1 = Q(1, 3)+Q(1, 9*(s+1))+Q(1, comb(s, 2))
        b2 = Q(1, 3)+Q(1, 6*s-21)+(1-Q(6, 6*s-21))/(9*(s+1))
        assert Q(s, 3*s-5) > max(b1, b2)
        assert 11*s >= 5*(2*s-1) and 16*s >= 5*(3*s+1)
    print('triple comparisons and cluster endpoints through s=10000 OK')
