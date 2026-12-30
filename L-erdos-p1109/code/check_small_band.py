"""Exact regressions for small-band-amplifier and sidon-distinct-endpoints.
The tests do not certify the asymptotic savings.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod
from random import Random


def labelled_completion(rng):
    # All primes are in the same dyadic interval.
    ps = [53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    y = 100
    cases = Counter()
    for i in range(500):
        pair_mode = i % 2 == 0
        n = 2*rng.randint(3, 5) if pair_mode else rng.randint(3, 10)
        j = 2*(n//6) if pair_mode else n//3
        primes = rng.sample(ps, n)
        val = [rng.randint(0, 2 if pair_mode else 1) for _ in primes]
        val[-1] = 0
        L = prod(primes)**2
        delta = rng.choice([-1, 1])*rng.randint(1, 40)*prod(p**v for p, v in zip(primes, val))
        assert 0 < 2*abs(delta) < L
        labels = [delta*pow(L//(p*p), -1, p*p) % (p*p) for p in primes]
        assert sum(a*(L//(p*p)) for p, a in zip(primes, labels)) % L == delta % L
        assert val == [int(a % p == 0)+int(a == 0) for p, a in zip(primes, labels)]
        b = prod(primes[j:])
        frozen = prod(primes[:j])
        rems = {0}
        modulus = 1
        for p, a, v in zip(primes[:j], labels[:j], val[:j]):
            cases[pair_mode, v] += 1
            if v == 2:
                assert a == 0 and delta % (p*p) == 0
                continue
            h = p**(2-v)
            mult = (a//(p**v))*(frozen//p)**2
            res = delta//(p**v)*pow(mult, -1, h) % h
            roots = {z for z in range(h) if z*z % h == res}
            assert len(roots) == 2
            rems = {x + modulus*((z-x)*pow(modulus, -1, h) % h) for z in roots for x in rems}
            modulus *= h
        assert b % modulus in rems and len(rems) <= 2**j
        assert modulus*prod(p**v for p, v in zip(primes[:j], val[:j])) == frozen**2
        assert b <= y**(n-j)
        assert modulus*2**(2*j) >= y**(2*j-sum(val[:j]))
        # Count allowed products as integers, without factoring them.
        count = sum((y**(n-j)-rem)//modulus+1-int(rem == 0) for rem in rems)
        assert 1 <= count <= 2**(3*j+1)*y**(n-3*j+sum(val[:j]))
    print("500 signed completions, frozen positions by pair mode and valuation", dict(cases))


def trials(rng):
    ps = (3, 5, 7, 11)
    x0 = 103
    for _ in range(60):
        # Plant endpoint repetitions across multiple primes.
        B = {k*(p*q)**2-x0 for (p, q), k in zip(combinations(ps, 2), range(1, 7))}
        B.update(rng.sample(range(1, 5000), 3))
        B = tuple(sorted(B))
        cap = rng.randint(1, 5)
        kept = {}
        for p in ps:
            cell = Counter()
            kept[p] = set()
            for b in B:
                if cell[b % (p*p)] < cap:
                    kept[p].add(b)
                cell[b % (p*p)] += 1
            assert len(kept[p]) == sum(min(cap, t) for t in cell.values())

        def forbidden(x):
            return {b for b in B if any((x+b) % (p*p) == 0 for p in ps)}
        xs = (x0, rng.randrange(1, 1000), rng.randrange(1, 1000))
        for x in xs:
            hits = {p: {b for b in kept[p] if (x+b) % (p*p) == 0} for p in ps}
            assert len(set.union(*hits.values())) <= len(forbidden(x))
            I = sum(map(len, hits.values()))
            D = len(forbidden(x))
            def extensions(remaining, r):
                if not r:
                    return 1
                result = 0
                for p, q in combinations(remaining, 2):
                    pair = len(hits[p] & hits[q])
                    assert pair == sum((x+b) % ((p*q)**2) == 0 for b in kept[p] & kept[q])
                    result += 2*pair*extensions(remaining-{p,q}, r-1)
                return result
            for r in (1, 2):
                assert extensions(set(ps), r) >= prod(max(0, I-D-2*i*cap) for i in range(r))

        # Exact marginal, simultaneous, and two-candidate survivor probabilities.
        c = Counter()
        for a in combinations(B, 2):
            T = set(a)
            for b in combinations(set(B)-T, 2):
                U = set(b)
                c["total"] += 1
                for x in xs[:2]:
                    if not (T & forbidden(x)):
                        c["one", x] += 1
                        if not (U & forbidden(x)):
                            c["both", x] += 1
                if not ((T | U) & (forbidden(xs[0]) | forbidden(xs[1]))):
                    c["joint"] += 1
        M = len(B)
        for x in xs[:2]:
            mult = xs[:2].count(x)
            good = M-len(forbidden(x))
            assert F(c["one", x], c["total"]*mult) == F(comb(good, 2), comb(M, 2))
            assert F(c["both", x], c["total"]*mult) == F(comb(good, 4), comb(M, 4))
        good = M-len(forbidden(xs[0]) | forbidden(xs[1]))
        assert F(c["joint"], c["total"]) == F(comb(good, 4), comb(M, 4))
    print("60 exact disjoint-sampling, overlap, and matching instances passed")


def exponents():
    n = 0
    for k in range(2, 102):
        gamma = 1-F(1,k)
        assert 1-3*gamma/(12-gamma) == F(8*k+4, 11*k+1)
        for j in range(100):
            a = gamma*F(j,100)
            d = 4-(gamma+a)/3
            sig = (gamma-a)/d
            d2 = 4+(a-2)/3+F(4,3*k)
            assert d2 == (10+a+F(4,k))/3
            assert 0 < sig < 1/d2
            assert (4*3-3*gamma-3*a) != 0
            assert 5*(1-(gamma+a)/d)+6*(1-sig) == 11-(11*gamma-a)/d
            n += 1
    print(n, "band exponent comparisons passed")


if __name__ == "__main__":
    rng = Random(1109283)
    labelled_completion(rng)
    trials(rng)
    exponents()

