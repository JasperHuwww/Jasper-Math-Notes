"""Direct finite audit of scaling, normalization and distinct multipliers."""
from itertools import combinations
from math import comb, isqrt, prod


def dense(a):
    # The least unused factor is the cheapest extension of the prefix.
    prefix = 1
    while a != 1:
        p = next((p for p in range(2, isqrt(a)+1) if a%p == 0), a)
        if p > 2*prefix:
            return False
        prefix *= p
        a //= p
    return True


def check(limit):
    bound = limit+12*isqrt(limit)+100
    side = [0]*bound
    for d in range(1, isqrt(bound-1)+1):
        for v in range(d*d, bound, d):
            side[v] = d

    def gap(x, s):
        z = x
        for _ in range(s):
            z += side[z]
        return z-x

    direct = inverse = normal = pairs = 0
    table = [False]+[dense(a) for a in range(1, limit+1)]
    for s in range(1, 5):
        g = [gap(i, s) for i in range(limit+1)]
        for a in range(1, limit+1):
            for x in range(a, limit+1, a):
                y = x//a
                if table[a]:
                    lhs = side[x] == a and 2*g[x]**2 < x and g[x]**3 < a*a*x
                    rhs = y > 1 and side[y] == 1 and g[y]**3 < y and 2*a*g[y]**2 < y
                    assert lhs == rhs
                    pairs += 1
                if a*g[y]**2 < y:
                    assert g[x] == a*g[y]
                    direct += 1
                if table[a] and 2*g[x]**2 < x:
                    assert g[x] == a*g[y] and side[x]%a == 0
                    inverse += 1
                    if a == side[x] and g[x]**3 < a*a*x:
                        assert g[y]**3 < y
                        normal += 1
    print("scale, unscale, normalize, dense pairs", direct, inverse, normal, pairs)
    assert not table[3] and 2*gap(27,1)**2 < 27
    assert gap(27,1)**3 < side[27]**2*27 and gap(9,1)**3 >= 9
    # Three steps with successive large factors 1059313, 529657, 264829.
    y, n, k = 1059313, 20, 2
    B = n//(k+4)
    primes = [p for p in range(2, 2**B+1)
              if all(p%d for d in range(2,isqrt(p)+1))]
    a_set = {1} | {2**B*prod(S) for S in combinations(primes, k)}
    assert len(a_set) == 1+comb(len(primes), k)
    for a in a_set:
        x = a*y
        assert 2**n < x < 2**(2*n) and dense(a)
        z = x
        for expected in [a, 2*a, 4*a]:
            d = next(u for u in range(isqrt(z), 0, -1) if z%u == 0)
            assert d == expected
            z += d
        assert z-x == 7*a and 2*(z-x)**2 < x and (z-x)**3 < a*a*x
    print("finite three-step replications", sorted(a_set))


if __name__ == "__main__":
    check(100000)
