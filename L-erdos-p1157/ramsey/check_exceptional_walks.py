"""Integer tests of the common-sample inequality and the mark sign count."""
from itertools import product, permutations
from random import Random

rng = Random(260103)


def smooth(n, m, s):
    P = [[rng.randrange(2) for u in range(n)] for x in range(n)]
    H = [[rng.randrange(-5, 6) for v in range(m)] for u in range(n)]
    U = [rng.randrange(n) for _ in range(s)]
    D = sum(map(sum, P))
    # Clear all denominators at once by n^3*s.
    total = err = signed = pulled = 0
    tests = {}
    groups = {}
    for x, row in enumerate(P):
        key = tuple(row[i] for i in U)
        group = groups.setdefault(key, [0]*n)
        for u in range(n):
            group[u] += n*n*row[u]-D
        for v in range(m):
            c = D*s*sum(h[v] for h in H)
            target = n*n*s*sum(b*h[v] for b, h in zip(row, H))-c
            approx = n**3*sum(row[u]*H[u][v] for u in U)-c
            total += abs(target)
            err += abs(target-approx)
            sign = 1 if approx > 0 else -1
            assert tests.setdefault((key, v), sign) == sign
            signed += target*sign
            pulled += s*sum((n*n*row[u]-D)*sign*H[u][v] for u in range(n))
    budget = s*max(sum(map(abs, h)) for h in H)*sum(abs(v) for g in groups.values() for v in g)
    assert total <= 2*err+signed and signed == pulled and abs(pulled) <= budget


def angles(n):
    perm = list(range(n))
    rng.shuffle(perm)
    triples = [(x, y, (perm[x]+y) % n) for x, y in product(range(n), repeat=2)
               if rng.randrange(3)]
    F = {(x, y) for x, y, _ in triples}
    G = {(x, z) for x, _, z in triples}
    J = {tuple(sorted((x, u))) for x, u in permutations(range(n), 2) if rng.randrange(5) == 0}
    N = [{x for x in range(n) if tuple(sorted((x, u))) in J} for u in range(n)]
    pp = nn = sf = sg = bad = paths = 0
    for u, y, z in triples:
        for x in N[u]:
            a, b = 2*int((x, y) in F)-1, 2*int((x, z) in G)-1
            sf += a
            sg += b
            pp += int(a == b == 1)
            nn += int(a == b == -1)
            for v in N[u]:
                paths += 1
                bad += int(a*(2*int((v, y) in F)-1) != b*(2*int((v, z) in G)-1))
    assert sf == sum(2*int((x, y) in F)-1 for u, y in F for x in N[u])
    assert sg == sum(2*int((x, z) in G)-1 for u, z in G for x in N[u])
    assert sf+sg == 2*(pp-nn)
    assert bad <= 2*max(map(len, N))*(pp+nn)
    return paths


if __name__ == "__main__":
    for n, m, s in product(range(2, 13), range(1, 8), range(1, 7)):
        smooth(n, m, s)
    print("sample tests", 11*7*6)
    print("path tests", sum(angles(n) for n in range(3, 19) for _ in range(6)))
