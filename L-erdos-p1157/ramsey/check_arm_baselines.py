"""Exact margins, two product charges and atom-free lifts in arm-baselines.md."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157682)
counts = Counter()


def f(x):
    return x*(4-x)/(4+x)


def check_margins():
    z = Q(19,50)
    a = 16/(4+z)**2 - Q(1,2)
    c = Q(9,40) + (f(z)/2-z*a)
    k = 1-a-c
    assert k > 0 and a > 0
    for i in range(1001):
        x = Q(i, 1000)
        diff = 2*c - Q(9,20) + 2*a*x - f(x)
        assert diff == 32*(x-z)**2 / ((4+z)**2*(4+x))
        counts['tangent'] += 1
    for rate, deviation, floor in [(10**6, Q(0), Q(29,10**5)),
                                   (10**7, Q(1,500), Q(7,10**5))]:
        gap = k/12 - c/8 - (a+c+Q(9,40))*deviation
        coeff = Q(3,4)*Q(1369,500)
        assert gap > floor and (gap-floor)**2*rate > coeff**2
        assert k+c/2 > coeff*Q(4,3)/1000
        print('rate 1/', rate, 'margin >', floor)
        counts['margins'] += 1


def charges(n):
    # For one a with labels s,t matched by a permutation, b active at z.
    # We keep all indicators, without assigning asymptotic errors zero.
    for _ in range(50):
        t = rng.sample(range(n), n)
        P = [(rng.randrange(2), rng.randrange(2)) for b in range(n)]
        H = [[rng.randrange(2) for b in range(n)] for j in range(n)]
        L = [rng.randrange(10) for s in range(n)]
        R = [[rng.randrange(L[s]+1) for b in range(n)] for s in range(n)]
        V = [[rng.randrange(-9,10) for s in range(n)] for b in range(n)]
        U = [[rng.randrange(-9,10) for b in range(n)] for j in range(n)]
        signed = full = absolute = 0
        pos = neg = 0
        for b,s in product(range(n),repeat=2):
            A,chi = P[b]
            w = chi*H[t[s]][b]
            v = V[b][s]
            signed += w*A*R[s][b]*v
            full += w*A*L[s]*v
            absolute += w*A*L[s]*abs(v)
            pos += w*L[s]*max(0,v)
            neg += w*L[s]*max(0,-v)
        assert -neg <= signed <= pos
        assert 2*abs(signed) <= absolute+abs(full)
        counts['first'] += 1
        for s in range(n):
            values = [H[t[s]][b]*P[b][0]*U[t[s]][b] for b in range(n)]
            J = sum(R[s][b]*v for b,v in enumerate(values))
            JR = sum(R[s][b]*abs(v) for b,v in enumerate(values))
            JD = sum((L[s]-R[s][b])*abs(v) for b,v in enumerate(values))
            cap = min(JR, L[s]*abs(sum(values))+JD)
            assert abs(J) <= cap
            assert 2*cap <= L[s]*(abs(sum(values))+sum(map(abs,values)))
            counts['second'] += 1


def check_lift(n):
    # Translation by the top bit negates a, making the column vector law
    # symmetric for uniform lambda. No endpoint values allowed.
    for _ in range(20):
        a = [rng.randrange(-9,10) for i in range(n//2)]
        a += [-x for x in a]
        S = 10*sum(map(abs,a))
        for i,j in product(range(n),repeat=2):
            assert sum(a[i^b]*abs(a[j^b]) for b in range(n)) == 0
            assert sum((10-a[b])*abs(a[i^b]) for b in range(n)) == S
            counts['mixed moments'] += 1
        for _ in range(200):
            d = rng.randrange(n)
            x,y,z = [rng.randrange(n) for _ in range(3)]
            assert a[x^(z^d)]*abs(a[y^(z^d)]) == a[z^(x^d)]*abs(a[z^(y^d)])
            counts['divided lifts'] += 1


if __name__ == '__main__':
    check_margins()
    for n in (2,4,8,16,32):
        charges(n)
        check_lift(n)
    print(counts)

