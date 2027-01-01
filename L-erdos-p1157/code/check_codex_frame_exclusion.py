"""Exact local checks for frame-maxima, frame-turns and frame-exclusion.

Continuous statements rely on the hand proofs. The scalar loops sample
rational inputs. Integer parameter and graph checks use their full ranges.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product

stats = Counter()

# Original scale. Recover masses independently of the complementary readings.
for lo, hi in combinations(range(25, 50), 2):
    l, h = Q(lo, 50), Q(hi, 50)
    A = h + l
    m = (A/4-l/2)/(h*h-l*h)
    n = (Q(1, 2)-m*h)/l
    assert (4*h*m, 4*l*n) == (1, 1)
    assert 0 < h-l < Q(1, 2) <= l
    stats["unequal readings"] += 1

# In the rescaled system test all local choices of a sign at j, given
# a positive sign at i. If the inactive vertex hits, its completion is
# a k' with a single at i. Check determination of the sign, including
# the exceptional parameter 1/2 where only the mixed pair is needed.
for denominator in range(2, 65):
    for num in range(1, denominator):
        d = Q(num, denominator)
        cases = defaultdict(set)
        half = Q(1, 2)
        for t in (half, -half, half-d, -half-d, half+d, -half+d):
            if t > half or (t < half and 1+d+1+2*t <= 1):
                continue
            for sign in (-1, 1):
                dot = sign*half - t
                if dot and abs(t + (d if dot > 0 else -d)) != half:
                    continue
                cases[t].add(sign)
                stats["single choices"] += 1
        if d != half:
            assert all(len(signs) == 1 for signs in cases.values())
        else:
            assert cases == {-half: {-1}, 0: {-1, 1}, half: {1}}

# Check the mass equation by clearing denominators directly. All parameters
# in the next loop are integer multiples of 1/H, with H divisible by six.
def compatible(triple, b):
    good = True
    for R, C, D in (triple, triple[1:]+triple[:1], triple[2:]+triple[:2]):
        left = (b-R)*C*(R-C+D) - (b-C)*R*(C-R+D)
        assert left == (R-C)*(b*(R+C-D)-2*R*C)
        stats["mass identities"] += 1
        if left:
            good = False
    return good


H = 48
results = set()
for d in range(1, H//2+1):
    center = H//2+d
    b = H+d
    allowed = [x for x in range(-d+1, d)
               if center+abs(x) <= H]
    for x in allowed:
        if {2*(center+x), 2*(center-x)} <= {b, 2*H}:
            assert (d, abs(x)) in {(H//2, 0), (H//3, H//6)}
            stats["one short index"] += 1
    for x, y in product(allowed, repeat=2):
        for r in range(H//2+1, H+1):
            t = r-center
            if not compatible((r, center+x, center-y), b):
                continue
            if not compatible((r, center-x, center+y), b):
                continue
            stats["two short indices"] += 1
            if x == 0:
                assert t == y == 0
            else:
                assert abs(2*x) == abs(2*y) == abs(2*t) == d
                assert d*t == -2*x*y
            if 2*(center+abs(x)) in (b, 2*H):
                results.add((d, abs(x)))
assert results == {(H//2, 0), (H//3, H//6)}

for m in (2, 3):
    d = Q(1, m)
    residues = [Q(t, m) for t in range(-m, m+1) if t % m == 1]
    shift = Q(1, 6) if m == 3 else 0
    assert {abs(t+shift)/(1+d+shift) for t in residues} == {Q(1, 3)}
    for r in (5, 6, 7):
        dim = r+int(m == 3)
        bound = 8*dim//(9-dim)
        for b in range(1, bound//3+1):
            for a in range(1, (4-m)*b):
                if 2*a+(m+1)*b != r*b:
                    continue
                stats["mixed integer candidates"] += 1
                if m == 2:
                    assert b*b > a*(b-2)
                else:
                    assert m*(16+b-1) > 12*b

cases = []
for r in (5, 6, 7):
    for c in range(4, 1+2*(r+2)//(10-r)):
        if r*c % 2:
            continue
        if c*(10-r) == 2*(r+2):
            assert Q(1, 4*r) != Q(3, r*(r+2))
            continue
        cases.append((r, c))
assert cases == [(7, 4)]
r, c = cases[0]
L = r*c//2
s = Q(8, r)
assert s*L/2 == 2*c == 8 and s*L/2-4 == 2*c-4 == 4

# All labelled triangle-free two-regular graphs on the eight neighbours.
# Only C8 or C4+C4 can occur. Use the Gram matrix 2*<e_i,e_j>.
V = tuple(range(8))


def cycle(vertices):
    return frozenset(tuple(sorted(p))
                     for p in zip(vertices, vertices[1:]+vertices[:1]))


graphs = {cycle(p) for p in permutations(V)}
graphs.update(cycle(p[:4]) | cycle(p[4:]) for p in permutations(V))
assert len(graphs) == 2520+315
for edges in graphs:
    def g(i, j):
        if i == j:
            return 3
        return 1 if tuple(sorted((i, j))) in edges else -1

    assert all(sum(g(i, j) for j in V) == 0 for i in V)
    possible = True
    for mid in V:
        i, j = (v for v in V if g(mid, v) == 1)
        assert g(i, j) == -1
        # The candidate e_k must be e_i+e_j-e_mid.
        if not any(all(g(k, a) == g(i, a)+g(j, a)-g(mid, a) for a in V)
                   for k in V):
            possible = False
            break
        assert all(abs(g(i, v)+g(j, v)) == 2 for v in V)
        stats["repeated profile paths"] += 1
    stats["closed graphs" if possible else "failed closure"] += 1
assert stats["closed graphs"] == 315 and stats["failed closure"] == 2520
print(dict(stats))
