"""Check the combinatorial and rational steps of ambient-profile.md."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random

from check_codex_weighted_shadow import partial_systems


def certificate():
    a, b, p, c, r = [Q(t, 100) for t in (24, 32, 12, 16, 12)]
    L = Q(27, 160)
    s = Q(1, 2)-b
    assert 0 < a < b < Q(1, 2) and 0 < r <= s
    g, h, k = [s*r**j-j*r**(j+1)/(j+1) for j in (1, 2, 3)]
    H = 1+(b-a)/(2*p)
    K = a*a/4+((b-a)*(p*p+Q(1, 16))+((b-Q(1, 4))**3
                                       -(a-Q(1, 4))**3)/3)/(2*p)
    R = (Q(1, 4)-c/2)*g-h/4-k/(12*c)
    assert (H, K, R) == (Q(4, 3), Q(1823, 45000), Q(2007, 1000000))
    assert H*L == s+g/(2*c)
    value = Q(1, 8)+(2*K+s*L-R/L)/H
    assert value == Q(479107, 2400000) < Q(1, 5)
    return value


def shadow(n, blocks):
    mat = [[0]*n for _ in range(n)]
    for edge in blocks:
        for i, j, _ in permutations(edge):
            mat[i][j] = 1
    return mat


def test(n, blocks, rng):
    S = shadow(n, blocks)
    for x, row in enumerate(S):
        k = sum(row)//2
        if sum(row[y]*row[z]*S[y][z] for y in range(n)
               for z in range(n)) > k*(k+1):
            return False
    if any(sum(row[x] for x in edge) == 3 for edge in blocks for row in S):
        return False

    pi = [rng.randrange(6) for _ in range(n)]
    pi[rng.randrange(n)] += 1
    w = sum(pi)
    r = [sum(a*b for a, b in zip(row, pi)) for row in S]
    cov = [[sum(pi[i]*(w*S[x][i]-r[x])*(w*S[y][i]-r[y])
                for i in range(n))//w for y in range(n)] for x in range(n)]
    for edge in blocks:
        for x, y, z in permutations(edge):
            assert r[z]*(r[x]+r[y]-w) <= abs(cov[z][x])+abs(cov[z][y])
    order = sorted(range(n), key=r.__getitem__)
    for start in range(n):
        U, V = set(order[:start]), set(order[start:])
        sub = [t for t in blocks if V.issuperset(t)]
        submat = shadow(n, sub)
        for x in V:
            assert sum(S[x])-sum(submat[x]) <= 2*sum(S[x][y] for y in U)
        inside = sum(U.issuperset(t) for t in blocks)
        mixed = len(blocks)-len(sub)-inside
        assert 4*mixed == 2*sum(S[x][y] for x in V for y in U)
        lo = order[start:start+len(V)//2]
        hi = V.difference(lo)
        c = sum(submat[x][y] for x in hi for y in lo)
        bad = sum(sum(i in hi for i in t) >= 2 for t in sub)
        for j in range(len(lo)+1):
            low = sum(submat[x][y] for x in lo[:j] for y in lo[:j])
            waste = sum(submat[x][y] for x in lo[j:] for y in hi)
            assert c <= low+2*waste+2*bad
    return True


def main():
    rng = Random(706)
    count = 0
    for n in range(1, 8):
        for blocks in partial_systems(n):
            count += int(test(n, blocks, rng))
    print(count, "systems passed the local hypotheses and subset checks")
    print("rational upper bound", certificate())


if __name__ == "__main__":
    main()
