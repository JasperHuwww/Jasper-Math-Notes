"""Independent check of the cyclic starter in arXiv 2612.05220v2 (P1F of K64).
Written from Table 1 of the paper; does not use the authors' code.
Vertices 0..62 = Z_63, 63 = infinity.
"""
PAIRS = [(11,12),(30,32),(56,59),(3,62),(42,47),(34,40),(14,21),(17,25),(49,58),(7,60),
         (33,44),(10,22),(2,15),(6,20),(16,31),(35,51),(24,41),(28,46),(38,57),(9,29),
         (1,43),(26,48),(27,50),(13,52),(36,61),(8,45),(19,55),(18,53),(5,39),(4,37),(23,54)]
INF = 63

def factor(i):
    m = [None]*64
    def link(a, b):
        assert m[a] is None and m[b] is None, (i, a, b)
        m[a], m[b] = b, a
    link(i % 63, INF)
    for u, v in PAIRS:
        link((u+i) % 63, (v+i) % 63)
    assert all(x is not None for x in m)
    return m

# starter: differences 1..31 each exactly once
diffs = sorted(min((v-u) % 63, (u-v) % 63) for u, v in PAIRS)
assert diffs == list(range(1, 32)), diffs

F = [factor(i) for i in range(63)]

# every edge of K64 in exactly one factor
seen = {}
for i, m in enumerate(F):
    for a in range(64):
        e = (min(a, m[a]), max(a, m[a]))
        if e in seen:
            assert seen[e] == i, ("edge in two factors", e)
        seen[e] = i
assert len(seen) == 64*63//2

# every pair of factors is a Hamilton cycle (no symmetry reduction)
def ham(m1, m2):
    x, n = INF, 0
    while True:
        x = m2[m1[x]]
        n += 2
        if x == INF:
            return n == 64
bad = [(i, j) for i in range(63) for j in range(i+1, 63) if not ham(F[i], F[j])]
print("pairs checked:", 63*62//2, "non-Hamiltonian:", len(bad))
print("PERFECT" if not bad else bad[:10])
