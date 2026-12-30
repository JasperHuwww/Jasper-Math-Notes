"""Finite certificate for the two-run estimate, with integer arithmetic only.

Each retained modulus has 2 of exact order p-1. The computation truncates
the running product DOWN to its leading 96 bits. A discrepancy in the lower
bound raises an error, even with Python optimizations enabled.
"""

from math import isqrt


def check(limit=2048):
    bound = 2 * limit**2 + 3
    # Sieve primes and retain small trial divisors for p-1.
    prime = bytearray(b"\1") * (bound + 1)
    prime[0] = prime[1] = 0
    trial = []
    for q in range(2, isqrt(bound) + 1):
        if prime[q]:
            trial.append(q)
            prime[q*q::q] = bytes((bound - q*q)//q + 1)

    def full(p):
        n = p - 1
        for q in trial:
            if q*q > n:
                break
            if n % q == 0:
                if pow(2, (p-1)//q, p) == 1:
                    return False
                while n % q == 0:
                    n //= q
        return n == 1 or pow(2, (p-1)//n, p) != 1

    top = 1
    shift = count = 0
    start = 3
    least = None
    for w in range(2, limit+1):
        end = 2*w*w + 3
        for p in range(start, end+1, 2):
            # Keeping a subset is sufficient.
            if prime[p] and p % 8 in (3, 5) and full(p):
                count += 1
                top *= p
                drop = max(0, top.bit_length() - 96)
                shift += drop
                top >>= drop
        start = end + 2
        bits = top.bit_length() - 1 + shift
        excess = bits - (w*w - 2*(w % 2))
        least = min(least or (excess, w), (excess, w))
        if excess < 0:
            raise ArithmeticError((w, count, bits))
        if w in {2, 13, 128, 512, 1024, limit}:
            print(w, end, count, bits, excess, flush=True)
    print("minimum margin and first index", least)


if __name__ == "__main__":
    check()
