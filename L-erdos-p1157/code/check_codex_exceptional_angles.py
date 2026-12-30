"""Exact tests of the finite exceptional-pair charges and phase-space inequalities."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

rng = Random(23148)
stats = Counter()


def inspect(A, L, triples):
    # Compute N independently of the marked-pair enumeration.
    all_bad = {frozenset(four) for four in combinations(triples, 4)
               if len(set().union(*four)) <= 7}
    E = [e for e in triples if all(e & part for part in A)]
    J = {frozenset(e-L): e for e in triples
         if len(e & L) == 1 and any(len(e & part) == 2 for part in A)}
    def pair(x, y):
        return frozenset((x, y))
    H = {pair(x, y): e for e in E for x, y in combinations(e, 2)}
    for i in range(3):
        I, X, Y = A[i], A[(i+1) % 3], A[(i+2) % 3]
        JX = [(x, y) for x in X for y in X if pair(x, y) in J]
        JY = [(x, y) for x in Y for y in Y if pair(x, y) in J]
        counted = sum(pair(x, z) in H and pair(y, z) in H for x, y in JX+JY for z in I)
        B = Qboth = marks = 0
        exceptions = Counter()
        for e in E:
            z, x, y = [next(iter(e & S)) for S in (I, X, Y)]
            f = lambda p, q: int(pair(p, q) in H)
            partners = [e2 for e2 in E if z in e2]
            b = q = at = errors = 0
            for e2 in partners:
                p, d = [next(iter(e2 & S)) for S in (X, Y)]
                crosses = [H[t] for t in (pair(x, d), pair(p, y)) if t in H]
                b += not crosses
                q += len(crosses) == 2
                if e == e2:
                    continue
                m = [J[t] for t in (pair(x, p), pair(y, d)) if t in J]
                at += len(m)
                if len(m) == 2:
                    W = frozenset([e, e2]+m)
                    assert W in all_bad
                    errors += 1
                    exceptions[W] += 1
                    stats["overlap"] += 1
                if m and crosses:
                    W = frozenset((e, e2, m[0], crosses[0]))
                    assert W in all_bad
                    errors += 1
                    exceptions[W] += 1
                    stats["occupied cross"] += 1
                stats["ordered angles"] += 1
            assert at <= b+errors
            assert at == sum(f(z, u) for s, u in JX if s == x)+sum(f(z, u) for s, u in JY if s == y)
            assert 2*(b-q) == -sum(f(z, d)*(2*f(x, d)-1) for d in Y)-sum(
                    f(z, p)*(2*f(p, y)-1) for p in X)
            B += b
            Qboth += q
            marks += at
            stats["root expansions"] += 1
        assert marks == counted
        assert max(exceptions.values(), default=0) <= 12
        assert marks <= B+12*len(all_bad)
        stats["pivots"] += 1


for a, b, c in ((2, 2, 2), (3, 3, 3), (3, 5, 4), (5, 5, 5), (4, 6, 5)):
    A = [set(range(a)), set(range(a, a+b)), set(range(a+b, a+b+c))]
    L = set(range(a+b+c, a+b+c+3))
    for mode in range(22):
        candidates = [frozenset(e) for e in product(*A)] + [
            frozenset((x, y, z)) for part in A for x, y in combinations(part, 2) for z in L]
        rng.shuffle(candidates)
        used = []
        for e in candidates:
            if all(len(e & t) < 2 for t in used):
                used.append(e)
        if mode % 2:
            used = [e for e in used if rng.randrange(3)]
        inspect(A, L, used)

# Leading inequalities in rational coordinates, in units of partial/24.
for s in product(range(5), repeat=3):
    sig = sum(s)
    for ell in range(12*sig, 12*sig+61, 3):
        upper = [Q(24)+6*si-Q(2*ell, 3) for si in s]
        if sum(upper) < 0:
            continue
        assert ell <= 48 and sig <= 4
        for i in range(3):
            assert upper[i]+Q(2*ell, 3) <= 48
            assert Q(ell, 3)+sum(upper)-upper[i] <= 48-Q(ell, 2)
        stats["scalar cases"] += 1
print(dict(stats))
