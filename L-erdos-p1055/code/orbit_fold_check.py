"""Independent finite tests for OrbitFold and OrbitFoldRatio. Standard Python 3."""
from math import factorial, gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def three_factor(n):
    assert n % 4 == 3
    for p in range(3, isqrt(n) + 1, 2):
        if n % p == 0:
            return p if p % 4 == 3 else three_factor(n // p)
    return n


def descent(limit):
    pairs = lifts = singular = even = 0
    for b in range(1, limit // 4 + 1):
        for a in range(1, limit - 4 * b + 1):
            pairs += 1
            g = gcd(a, b)
            A, B = a // g, b // g
            z = (B & -B).bit_length() - 1
            even += z > 0
            v = (A & -A).bit_length() - 1
            u = A >> v
            j = 1 if u % 4 == 1 else 2
            p = three_factor(u + (B >> z) * 2**j)
            assert prime(p) and p % 4 == 3 and B % p
            pe, c = p, g
            while c % p == 0:
                pe *= p
                c //= p
            assert pe <= a + 4 * b
            singular += pe > p
            roots = [w for w in range(pe) if (b*w-a) % pe == 0]
            assert len(roots) == pe // p
            for w in roots:
                lifts += 1
                assert (2**z*w + 2**(j+v)) % p == 0
                for shift in range(3):
                    assert any((1+2**(shift+i)*w) % p == 0 for i in range(p-1))
    print("rational pairs, roots, singular pairs, even reduced b", pairs, lifts, singular, even)


def test_periods(limit):
    checks = 0
    for p in range(3, limit+1, 4):
        if not prime(p):
            continue
        pe = p
        while pe <= limit:
            period = factorial(pe)
            phi = pe - pe // p
            for h in range(1, 7):
                t = h + period
                assert pow(2, t, pe) == pow(2, h, pe)
                assert pow(2, pow(2, t, phi), pe) == pow(2, 2**h, pe)
                checks += 1
            pe *= p
    print("pairs of ordinary and dyadic period checks", checks)


def test_forms():
    # A toy step with B=1. The odd part B of the actual step
    # can equivalently be absorbed in both indices.
    count = 0
    for h in (1, 2):
        J = 2**h
        for r in range(1, 7):
            for q in range(7):
                a, b = 2**(J*r)+1, 2**(J*q+1)
                for k, y in enumerate((a-b, b-a, a*2**max(0, J*q-1)-1)):
                    if y <= 0 or y % 2 == 0:
                        continue
                    i = 1 if y % 4 == 1 else 2
                    p = three_factor(y+2**i)
                    assert prime(p) and p % 4 == 3
                    # Only the one witness modulus is needed in this test.
                    d = (p-1)//2
                    phi = d
                    n = d
                    for l in range(3, isqrt(d)+1, 2):
                        if n % l == 0:
                            phi -= phi // l
                            while n % l == 0:
                                n //= l
                    if n > 1:
                        phi -= phi // n
                    e = pow(2, h+phi, p-1)
                    u, v = pow(2, e*r, p)+1, pow(2, e*q+1, p)
                    w = (u-v, v-u, u*pow(2, (e*q-1) % (p-1), p)-1)[k]
                    assert (w-y) % p == 0 and (w+2**i) % p == 0
                    count += 1
    print("folded odd toy forms", count)


def squarefree():
    # Multiplication by 3 loses a residue modulo 3, even with all
    # odd primes congruent to 3 mod 4 through 9. This only tests cancel.
    ps = [p for p in range(3, 10, 4) if prime(p)]
    assert ps == [3, 7] and all((3*8-3) % p == 0 for p in ps)
    assert (8-1) % 3 and (3*8-3) % 9
    print("first-power cancellation fails at N=9, p=3, a=1, b=8")


if __name__ == "__main__":
    squarefree()
    descent(100)
    test_periods(200)
    test_forms()
