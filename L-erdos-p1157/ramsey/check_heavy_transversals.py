"""Finite incidence, sampling and sign tests for heavy-transversals.md and sail-alternatives.md."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction


def reduced_coordinates(vectors):
    # Row reduce the span by first nonzero coordinate. Recover each tuple
    # member from its entries at the pivot columns.
    rows = list(vectors)
    pivots = []
    for j in range(max(rows).bit_length()):
        k = len(pivots)
        r = next((i for i in range(k, len(rows)) if (rows[i] >> j) & 1), None)
        if r is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(len(rows)):
            if i != k and (rows[i] >> j) & 1:
                rows[i] ^= rows[k]
        pivots.append(j)
    result = []
    for v in vectors:
        u = 0
        z = 0
        for i, j in enumerate(pivots):
            if (v >> j) & 1:
                z ^= rows[i]
                u += 1 << i
        assert z == v
        result.append(u)
    return result


def line(p, q):
    assert p != q and p and q
    a, b = next((a,b) for a,b in permutations((p,q,p^q),2)
                if (a&-a) < (b&-b) and not a & (b&-b))
    # Verify the canonical basis independently by elimination.
    assert reduced_coordinates([a, b]) == [1, 2]
    return a, b, a ^ b


D = sorted({line(i, j) for i, j in combinations(range(1, 8), 2)})


def marked(p, partners):
    p, *others = reduced_coordinates([p] + list(partners))
    return p, tuple(sorted(line(p, q) for q in others))


def pair_type(p, a, b):
    p, pair = marked(p, (a, b))
    return p, D.index(pair[0]), D.index(pair[1])


def sublists(n=14):
    cases = 0
    for p in (1, 2, 3):
        partners = [2 if p == 1 else 1] + [1 + (1 << j) for j in range(2, n)]
        for size in range(1, len(partners)+1):
            flags = Counter(marked(p, s) for s in combinations(partners, size))
            assert len(flags) == 1
            cases += sum(flags.values())
        assert pair_type(p, *partners[:2]) == (p, 0, (1, 5, 6)[p-1])
    print("nonempty sublists", cases)


def replications(a=60):
    direct = {(1, 0, 1), (2, 0, 5), (3, 0, 6)}
    extra = {(1, 1, 2), (4, 1, 3), (4, 1, 4), (4, 3, 4), (5, 1, 5)}
    total = 0
    for p, j, k in extra:
        if p == 1:
            fixed = 1 << (a+1)
            copies = [fixed + (1 << i) for i in range(1, a+1)]
        else:
            fixed = next(q for q in D[k] if q != p)
            copies = [D[j][0] + (1 << i) for i in range(3, a+3)]
        for v in copies:
            assert pair_type(p, fixed, v) == (p, j, k)
            total += 1
        for v, w in combinations(copies, 2):
            assert pair_type(p, v, w) in direct
            total += 1
    B = D[1]
    for h in (2, 7):
        assert tuple(D.index(line(p, h)) for p in B) == ((0, 3, 5) if h == 2 else (2, 4, 5))
        for p in B:
            assert pair_type(p, next(q for q in B if q != p), h) in direct | extra
    assert (1, 0, 2) not in direct | extra
    for i, h, expected in [(4,1,(3,2,3)),(0,7,(1,2,1)),(3,1,(2,2,2))]:
        assert tuple(line(p,h).index(p)+1 for p in D[i]) == expected
    print("marked pairs", total)


def sign_test():
    parts = [(1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1)]
    count = 0
    for roles in permutations(parts):
        for c in range(4):
            for a,b,v,d,w in product((-1,1), repeat=5):
                x = a*v*w*roles[0][c]*roles[1][c]*roles[0][c]
                y = b*d*w*roles[0][c]*roles[1][c]*roles[0][c]
                assert x*y == (a*b)*(v*d)
                count += 1
    print("sign changes", count)


def planes():
    # For each point, vary B and two different planes through B, choosing
    # one of the two remaining lines at that point in each plane.
    count = 0
    for k in (4,5,6):
        p = 1
        L = list(range(2, 1 << k, 2))
        law = Counter()
        for v in L:
            three = [(a,a^v) for a in L if a != v and a < (a^v)]
            assert len(three) == ((1 << k)-4)//4
            for x, y in permutations(three, 2):
                for i, j in product(x, y):
                    assert line(p,i) != line(p,j)
                    law[i,j] += 1
        assert set(law.values()) == {len(L)-3}
        assert len(law) == len(L)*(len(L)-1)
        count += sum(law.values())
    print("external ordered line samples", count)


def moments():
    # Independent exchangeable binary rows of fixed weights. Pair products
    # need not equal products of empirical means at fixed finite length.
    count = 0
    for m in range(2, 9):
        for k, l in product(range(m+1), repeat=2):
            z = []
            for s in combinations(range(m), l):
                z.append(Fraction(m*sum(x < k for x in s)-k*l, m*m))
            assert sum(z) == 0
            assert sum(x*x for x in z)/len(z) == Fraction(k*l*(m-k)*(m-l), (m-1)*m**4)
            count += len(z)
    print("hypergeometric pair averages", count)


if __name__ == "__main__":
    sublists()
    replications()
    sign_test()
    planes()
    moments()
