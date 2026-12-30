"""Small product-channel checks, weighted thresholds and repeated-majority examples."""
from itertools import product
from math import comb, exp, log, sqrt, cosh, pi, factorial
from random import Random
from collections import Counter

rng = Random(11571066)


def mul(seq):
    v = 1
    for x in seq:
        v *= x
    return v


def normalized(values):
    z = sum(values)
    return [x/z for x in values]


def rate(bs, eta):
    frequencies = Counter(bs)
    def D(z):
        return sqrt(sum(n*max(0, log(z/b))**2 for b, n in frequencies.items()))
    a, b = min(bs), exp(1)
    for _ in range(90):
        t = (a+b)/2
        if t*D(t) < eta:
            a = t
        else:
            b = t
    assert abs(b*D(b)-eta) < 1e-10
    return b, D(b)


def channel_test(sizes, K, probabilities, all_inputs):
    X = list(product(*(range(len(p)) for p in probabilities)))
    Y = list(product(*(range(s) for s in sizes)))
    bs = [min(min(col)/max(col) for col in zip(*M)) for M in K]
    mass = {x: mul(p[z] for z, p in zip(x, probabilities)) for x in X}
    kernel = {x: [mul(M[z][u] for M, z, u in zip(K, x, y)) for y in Y] for x in X}
    assert abs(sum(mass.values())-1) < 1e-10
    def gradient(f, x):
        return sqrt(sum(p*max(0, f[x]-f[x[:i]+(u,)+x[i+1:]])**2
                        for i, row in enumerate(probabilities) for u, p in enumerate(row)))
    def expectation(f):
        return sum(mass[x]*f(x) for x in X)
    var_tests = 0
    inputs = range(1, 2**len(X)) if all_inputs else [rng.randrange(1, 2**len(X)) for _ in range(150)]
    for mask in inputs:
        f = {x: (mask >> j) & 1 for j, x in enumerate(X)}
        a = expectation(lambda x: f[x])
        assert a*(1-a) <= pi*expectation(lambda x: gradient(f, x))+1e-11
        var_tests += 1
    H_tests = 0
    for mark in range(1, 2**len(Y)):
        F = {x: sum(k for j, k in enumerate(kernel[x]) if mark >> j & 1) for x in X}
        H = {x: -log(p) for x, p in F.items()}
        lam, D = rate(bs, rng.random())
        for x in X:
            assert gradient(H, x)**2 <= 2*H[x]/lam+D**2+1e-10
            divs = 0.
            for i, row in enumerate(probabilities):
                gains = [max(0, H[x]-H[x[:i]+(u,)+x[i+1:]]) for u in range(len(row))]
                divs += bs[i]*sum(p*((d-1)*exp(d)+1) for p, d in zip(row, gains))
                assert max(gains) <= -log(bs[i])+1e-10
            assert divs <= H[x]+1e-10
            H_tests += 1
    return var_tests, H_tests


def thresholds():
    count = 0
    # The equal weights reduce the central interval to a binomial sum.
    for n in (32768, 65536, 200000):
        centre = factorial(n)//factorial(n//2)**2
        for p in (1e-3, 1e-5, 1e-8):
            for eta in (.3, .5, .8):
                lam, D = rate([p]*n, eta)
                if eta*D <= 8*log(exp(1)/p):
                    continue
                u = log(lam/p)
                h = eta*D/8
                radius = int(h/(2*u))
                mid = centre
                total = mid
                for j in range(1, radius+1):
                    mid = mid*(n//2-j+1)//(n//2+j)
                    total += 2*mid
                assert total/(1 << n) <= eta
                assert n*log(1+p*(cosh(u/8)-1))-h/8 <= -eta*D/128+1e-9
                count += 1
    return count


def majority_test():
    def cdf(n, b, x):
        # Number of strings in [0,b-1]^n with coordinate sum ≤ x.
        return sum((-1)**j*comb(n, j)*comb(x-j*b+n, n) for j in range(x//b+1))
    def maj(u):
        return u*u*(3-2*u)
    for l in (2, 4, 8, 16, 32, 64, 128, 256, 512):
        q = 8*l
        mid = l*(q-1)//2
        ties = cdf(l, q, mid)-cdf(l, q, mid-1)
        theta = ties/q**l
        m = (l-1)*(q-2)//2
        win = cdf(l-1, q-1, m+q//8)-cdf(l-1, q-1, m-q//8-1)
        delta = ((l+3)//4)*win/q**l
        k = 0
        mu = (1-theta)/2
        while 1.5**k < sqrt(l):
            mu = maj(mu)
            delta = 1.5*delta-1.5*delta**2+delta**3
            k += 1
        # The lower estimate is allowed to be negative at small sizes.
        assert 0 < .5-mu <= 1.5**k*theta/2+1e-12
        dist_mass = sum(comb(l, i) for i in range((l+3)//4, l+1))/2**l
        print('copies, dimension, l*epsilon, variance lower bound',
              3**k, l, round(l*(.5-mu), 5), round(.5*dist_mass*max(0, delta-2*(.5-mu)), 5))
    # Verify the polynomial at all degree-three input patterns for a grid of correlations.
    for j in range(101):
        d = j/100
        mismatch = 0.
        for x, z in product(product(range(2), repeat=3), repeat=2):
            y = [a ^ b for a, b in zip(x, z)]
            if (sum(x) >= 2) != (sum(y) >= 2):
                mismatch += d**sum(z)*(1-d)**(3-sum(z))/8
        assert abs(mismatch-(1.5*d-1.5*d*d+d**3)) < 1e-10


if __name__ == '__main__':
    A, B = 0, 0
    for shape in ((2, 2, 2), (3, 3), (2, 3)):
        for t in range(4):
            xshape = shape if t == 0 else [rng.randrange(2, 5) for n in shape]
            law = [normalized([rng.randrange(1, 100) for _ in range(n)]) for n in xshape]
            K = [[normalized([rng.randrange(1, 100) for _ in range(m)]) for _ in range(n)]
                 for m, n in zip(shape, xshape)]
            if t == 0 and shape == (2, 2, 2):
                K = [[[1-p, p], [p, 1-p]] for p in (.001, .2, .5)]
                law = [[.5, .5]]*3
            a, b = channel_test(shape, K, law, t == 0)
            A += a
            B += b
    print('Variance and posterior bounds', A, B)
    majority_test()
    print('Nontrivial halfspace tests', thresholds())

