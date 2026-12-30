"""Exact integer checks for sidon-signed-determinant.md."""
from collections import Counter
from itertools import permutations, product, combinations
from math import factorial, comb
from random import Random


def det(a):
    a = [list(row) for row in a]
    sign, pivot = 1, 1
    for i in range(len(a)-1):
        if not a[i][i]:
            u = next((j for j in range(i+1, len(a)) if a[j][i]), None)
            if u is None:
                return 0
            sign = -sign
            a[i], a[u] = a[u], a[i]
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                num = a[j][k]*a[i][i] - a[j][i]*a[i][k]
                assert num % pivot == 0
                a[j][k] = num // pivot
        pivot = a[i][i]
    return sign*a[-1][-1]


def disc(a, b, d):
    poly = [0]*(d+1)
    for code in range(1 << d):
        mat = [[sum(x**(i+j) for x in (b if code >> j & 1 else a))
                for j in range(d)] for i in range(d)]
        w = bin(code).count('1')
        poly[w] += (-1)**w * det(mat)
    dp = [i*poly[i] for i in range(1, d+1)]
    syl = []
    for row in [poly, dp]:
        for shift in range(2*d-len(row)):
            syl.append([0]*shift + row + [0]*(2*d-1-shift-len(row)))
    num = det(syl)
    assert poly[-1] and num and num % poly[-1] == 0
    return abs(num // poly[-1])


def unmatched(a, q):
    c = Counter(x % q for x in a)
    return c[0] % 2 + sum(abs(c[r]-c[q-r]) for r in range(1, (q+1)//2))


def signed(a, d, p):
    c = Counter(x % p for x in a)
    occ = sum(c[r]+c[p-r] > 0 for r in range(1, (p+1)//2))
    t = sum((c[r]-c[p-r]) % p != 0 for r in range(1, (p+1)//2))
    val = max(0, d-t) + max(0, d-min(unmatched(a, p*p), 2*occ-t+(c[0]>0)))
    q = p**3
    while q <= 2*max(a):
        val += max(0, d-unmatched(a, q))
        q *= p
    return val


def projective(a, b, d, p):
    x = Counter(t % p for t in a)
    y = Counter(t % p for t in b)
    ratios = [(1, z) for z in range(p)] + [(0, 1)]
    t = min(sum((u*x[r]-v*y[r]) % p != 0 for r in range(p)) for u, v in ratios)
    s = max(d-t, 0)
    return s*(s-1)


def check():
    rng = Random(1109360)
    tests, s_nonzero, proj_nonzero = 0, 0, 0
    for d in range(2, 7):
        div = 1
        for j in range(d):
            div *= factorial(2*j+1)
            if j:
                div *= factorial(2*j)//2
        for _ in range(40):
            a = rng.sample(range(1, 201), rng.randint(d, d+9))
            b = [-x for x in rng.sample(range(1, 201), rng.randint(d, d+9))]
            h = det([[sum(x**(2*i+2*j+1) for x in a)
                      for i in range(d)] for j in range(d)])
            assert h > 0 and h % div == 0
            delta = disc(a, b, d)
            for p in (3, 5, 7, 11, 13, 17, 19, 23):
                v = signed(a, d, p)
                w = projective(a, b, d, p)
                assert h % p**v == 0 and delta % p**w == 0
                if p > 2*d:
                    assert (h//div) % p**v == 0
                s_nonzero += v > 0
                proj_nonzero += w > 0
                tests += 1
    print("determinant and pencil checks", tests, "positive lower valuations",
          s_nonzero, proj_nonzero)
    count = 0
    for d in range(2, 6):
        for s in range(d+1):
            heights = list(range(s, s+d-1)) + list(range(s-1, s+d-1))
            for perm in permutations(range(2*d-1)):
                assert sum(max(h-k, 0) for h, k in zip(heights, perm)) >= s*(s-1)
                count += 1
    print("Sylvester assignment bounds", count)


def alternating():
    rng = Random(1109361)
    tests, pos = 0, 0
    for b in (2, 3):
        for d in (b, b+1, b+2):
            for _ in range(10):
                sets = [rng.sample(range(11*j-17, 11*j-6), d-b+1) for j in range(b)]
                indices = list(combinations(range(d), b))
                T = [[0 for _ in indices] for _ in indices]
                for x in product(*sets):
                    den = det([[z**i for z in x] for i in range(b)])
                    assert den > 0
                    a = [det([[z**i for z in x] for i in I]) for I in indices]
                    assert all(v % den == 0 for v in a)
                    for i, v in enumerate(a):
                        for j, w in enumerate(a):
                            T[i][j] += v*w//den
                D = det(T)
                assert D > 0
                for p in (2, 3, 5):
                    val = 0
                    for h in (1, 2):
                        q = p**h
                        freq = [Counter(z % q for z in pop) for pop in sets]
                        t = min(sum(sum(u*n[r] for u, n in zip(vec, freq)) % q != 0
                                    for r in range(q))
                                for vec in product(range(q), repeat=b)
                                if any(z % p for z in vec))
                        val += len(list(combinations(range(d-t), b)))
                    assert D % (p**val) == 0
                    pos += val > 0
                    tests += 1
    print("alternating grid checks", tests, "positive lower valuations", pos)


def polynomial_rows():
    # Two populations with multiplicities 2 and 1, each attaining the
    # interpolation size threshold. Test all common exception sets mod p.
    rng = Random(9348)
    tests, extra = 0, 0
    for d in (3, 4, 5):
        for _ in range(10):
            left = sorted(rng.sample(range(-24, -1), d-1))
            right = sorted(rng.sample(range(1, 25), d-2))
            indices = list(combinations(range(d), 3))
            T = [[0 for _ in indices] for _ in indices]
            for (x, y), z in product(combinations(left, 2), right):
                den = (y-x)*(z-x)*(z-y)
                vals = [det([[x**i, y**i, z**i] for i in I]) for I in indices]
                for i, v in enumerate(vals):
                    for j, u in enumerate(vals):
                        T[i][j] += (y-x)*v*u//den
            D = det(T)
            assert D > 0
            for p in (2, 3, 5):
                a, b = Counter(x % p for x in left), Counter(x % p for x in right)
                vs = [[(u+v*r)*a[r]+w*b[r] for r in range(p)]
                      for u, v, w in product(range(p), repeat=3)]
                for t in range(min(d, p)+1):
                    for exc in combinations(range(p), t):
                        kersize = sum(all(j in exc or t0 % p == 0 for j, t0 in enumerate(vec))
                                     for vec in vs)
                        w = next(w for w in range(4) if p**w == kersize)
                        exponent = sum((w-i)*comb(t, i)*comb(d-t, 3-i) for i in range(w))
                        assert D % p**exponent == 0
                        extra += exponent > 0 and w > 1
                        tests += 1
    print("polynomial common-deletion checks", tests, "multi-row gains", extra)


if __name__ == "__main__":
    check()
    alternating()
    polynomial_rows()
