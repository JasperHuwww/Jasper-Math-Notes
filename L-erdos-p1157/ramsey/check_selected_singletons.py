"""Exact finite checks for selected-singletons.md and agreement-masks.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

rng = Random(1157905)


def op(x, s):
    return s if x == s else x ^ s


def reverse_move(b):
    alphabet = range(1, b+1)
    count = 0
    for terminal in product(alphabet, repeat=3):
        hist = Counter()
        for last in alphabet:
            earlier = tuple(op(t, last) for t in terminal)
            # Middle step, conditioned on its first flag.
            s = earlier[1]
            middle_in = tuple(op(t, s) for t in earlier)
            assert middle_in[1] == s
            assert tuple(op(t, s) for t in middle_in) == earlier
            assert tuple(op(t, last) for t in earlier) == terminal
            assert (middle_in[2] == s) == (terminal[1] == terminal[2])
            hist[s] += 1
            count += 1
        assert set(hist) == set(alphabet) and all(v == 1 for v in hist.values())
    return count


def probes(bases):
    n = len(bases)
    sets = range(2**n)
    digits = lambda k: [i for i in range(n) if k >> i & 1]
    law = {k: prod(Q(1 if k >> i & 1 else b-1,b) for i,b in enumerate(bases))
           for k in sets}
    assert sum(law.values()) == 1
    J = {k: k & rng.randrange(2**n) for k in sets}
    rho = [b*sum(law[k] for k in sets if J[k] >> i & 1)
           for i,b in enumerate(bases)]
    assert sum(law[k]*sum(Q(1,bases[i]) for i in digits(J[k])) for k in sets) == sum(
        rho[i]/b**2 for i,b in enumerate(bases))
    count = 0
    for alpha in [Q(1,4), Q(1,2), Q(3,4), Q(1)]:
        light = sum(1 << i for i in range(n) if rho[i] <= alpha)
        paths = []
        for k in sets:
            for p in sets:
                if p & ~(k & light):
                    continue
                prob = law[k]*prod(rho[i] if p >> i & 1 else 1-rho[i]
                                   for i in digits(k & light))
                paths.append((J[k]&light, p, prob))
        assert sum(t for _,_,t in paths) == 1
        for s in sets:
            expected = sum(rho[i]/bases[i] for i in digits(s & light))
            x = y = yy = z = 0
            for j,p,t in paths:
                x += t*len(digits(s&j))
                y += t*len(digits(s&p))
                yy += t*len(digits(s&p))**2
                z += t*len(digits(s&p&j))
            assert x == expected == y and yy-y*y <= y and z <= alpha*y
            count += 1
    return count


def covariance(n):
    q = [[rng.randrange(6) for _ in range(6)] for i in range(n)]
    inner = lambda x,y: sum(a*b for a,b in zip(x,y))
    m = [Q(sum(row[i] for row in q), n) for i in range(6)]
    t = [[sum((row[i]-m[i])*(row[j]-m[j]) for row in q)/n
          for j in range(6)] for i in range(6)]
    a = sum((inner(x,y)-inner(m,m))**2 for x,y in product(q,repeat=2))/n**2
    b = 2*inner(m,[inner(row,m) for row in t])+sum(inner(row,row) for row in t)
    assert a == b
    return n**2


if __name__ == "__main__":
    print("last-step paths", sum(reverse_move(b) for b in (3,7,15)))
    print("probe moments", sum(probes(bs) for bs in
        ((3,), (3,7), (3,7,15), (3,7,7,31), (3,3,7,15,31))))
    print("ordered covariance pairs", sum(covariance(n) for n in range(2,30)))

