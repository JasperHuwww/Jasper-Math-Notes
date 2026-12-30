"""Arithmetic tests for horizontal-copies, horizontal-coupling, horizontal-mixed.

No simulation of an asymptotic regularity assertion is intended.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(780783)


def pair_records():
    count = wrong = rare = 0
    for j in (2, 3):
        for _ in range(1200):
            k = rng.randrange(2, 9)
            # Unequal laws and conditional observations, with absent records.
            weights = [[rng.randrange(11) for _ in range(k)] for _ in range(j)]
            for row in weights:
                row[rng.randrange(k)] += 1
            pi = [[F(x, sum(row)) for x in row] for row in weights]
            target = [F(rng.randrange(9), 8) for _ in range(k)]
            H = [rng.randrange(2) for _ in range(k)]
            U = [[F(rng.randrange(9), 8) for _ in range(k)] for row in pi]
            small = [min(col) for col in zip(*pi)]
            d = 1 - sum(small)
            assert d <= sum(sum(abs(x-y) for x, y in zip(pi[0], row))
                            for row in pi[1:]) / 2
            errors = sum(m * abs(x-y) for row, vals in zip(pi, U)
                         for m, x, y in zip(row, vals, target))
            gained = F(0)
            for s in range(k):
                w = small[s] * H[s]
                for h in range(j):
                    assert small[s] + (pi[h][s] - small[s]) == pi[h][s]
                    w *= U[h][s]
                gained += w
            want = sum(pi[0][s]*H[s]*target[s]**j for s in range(k))
            assert gained >= want - d - errors
            if min(small) == 0:
                rare += 1
            # The flag on the common branch may lose positive mass.
            if sum(small[s] * H[s] for s in range(k)) < sum(
                    pi[0][s]*H[s] for s in range(k)):
                wrong += 1
            count += 1
    assert wrong and rare
    return count, rare, wrong


def positions():
    # The alternating law on two projected coordinates with cyclic centre.
    good = inactive = sub = fail = 0
    for T, P in ((3, 5), (9, 25), (27, 35)):
        m = T * P

        def mul(x, y):
            a, b, u = x
            c, d, v = y
            return (a+c) % m, (b+d) % m, (u+v+a*d-b*c) % m

        def div(x, y):
            return mul(x, tuple(-u for u in y))

        for _ in range(1200):
            def val():
                return rng.randrange(m)
            dx, dy, ex, ey = val(), val(), val(), val()
            a = val(), val(), val()
            b = val(), val(), val()
            t, u = val(), val()
            i = mul(a, (dx, dy, t))
            k = mul(a, (ex, ey, u))
            h = rng.randrange(3)
            det = (dx*ey - dy*ex) % m
            for r in range(3):
                c = val()
                f = (c + det + (0 if h == r else T * rng.randrange(1, P))) % m
                yi = mul(b, (-dx, -dy, -t+2*c))
                yk = mul(b, (-ex, -ey, -u+2*f))
                l1, l2 = div(i, yk), div(k, yi)
                assert l1[:2] == l2[:2] and (l1[2]-l2[2]) % T == 0
                assert (l2[2]-l1[2]) % m == 2*(f-c-det) % m
                if h == r:
                    g = mul(tuple(-v for v in i), k)
                    assert mul(yk, g) == yi and l1 == l2
                    good += 1
                else:
                    assert l1 != l2
                    inactive += 1
                    # Recode the second symbol by the first orientation.
                    assert (l2[2] + 2*(det-f+c)) % m == l1[2]
                    sub += 1
            if (dx*ey-dy*ex) % m != ((dx % T)*(ey % T)-(dy % T)*(ex % T)) % m:
                fail += 1
    assert fail
    return good, inactive, sub, fail


def conditional_rank():
    # T = F3, three independent lifts, three generators, K=0.
    # Check every triple given the chosen generators, including degenerate ones.
    words = list(product(range(3), repeat=3))
    total = len(words)**3
    tested = full = 0
    rank3 = []
    for a, b, c in product(words, repeat=3):
        x, y, z = a
        u, v, w = b
        i, j, k = c
        d = x*(v*k-w*j) - y*(u*k-w*i) + z*(u*j-v*i)
        if d % 3:
            rank3.append((a, b, c))
    assert len(rank3) == (27-1)*(27-3)*(27-9)
    global_full = Counter()
    for generators in words:
        def image(a):
            return sum(x*y for x,y in zip(generators, a)) % 3
        column = Counter(map(image, words))
        ok = Counter(tuple(image(a) for a in matrix) for matrix in rank3)
        E = F(0)
        for t in words:
            n = column[t[0]]*column[t[1]]*column[t[2]]
            if n:
                defect = 1 - F(ok[t], n)
                assert 0 <= defect <= 1
                E += defect*n/total
                tested += 1
            else:
                assert not ok[t]
        assert E == 1-F(len(rank3), total)
        global_full.update(ok)
        full += sum(ok.values())
    assert all(global_full[t] == len(rank3) for t in words)
    return tested, full


def powers():
    # A shared ternary address with varying nonternary characters.
    # The 3 powers must be applied conditional on this address.
    count = fails = 0
    for p in (5, 7, 11, 25, 35):
        for _ in range(128):
            offsets = [rng.randrange(p) for _ in range(3)]
            coeffs = [rng.randrange(p) for _ in range(3)]
            sets = [set(rng.sample(range(p), rng.randrange(p+1))) for _ in range(3)]
            for j in (2, 3):
                scores = [0]*j
                moments = [0]*j
                hits = 0
                c = rng.randrange(p)
                for t in range(3):
                    def mark(y, i):
                        z = (coeffs[t]*y + offsets[t]) % p
                        return ((z+1) % p in sets[t]) + (i+1)*(z in sets[t])
                    for x, y in product(range(p), repeat=2):
                        v = (x+y, x-2*y-c, y-2*x+c)
                        bits = [mark(z,i) for i,z in enumerate(v[:j])]
                        hits += product_int(bits)
                        for i in range(j):
                            scores[i] += bits[i]
                            moments[i] += bits[i]**j
                assert hits**j <= product_int(moments)
                if hits*(3*p*p)**(j-1) > product_int(scores):
                    fails += 1
                count += 1
    assert fails
    return count, fails


def product_int(xs):
    a = 1
    for x in xs:
        a *= x
    return a


if __name__ == "__main__":
    print("couplings, missing atoms, strict flag loss:", pair_records())
    print("edges, inactive mismatches, substitutions, low-only mismatches:", positions())
    print("conditional profiles, rank-three samples:", conditional_rank())
    print("power tests, failures of multiplying marginals:", powers())
