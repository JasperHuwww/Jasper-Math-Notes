"""Finite check for the divisor iteration. Use trial factor tables."""
from math import isqrt


def check(limit):
    bound = limit + isqrt(limit)+2
    side = [0]*bound
    for d in range(1, isqrt(bound-1)+1):
        for y in range(d*d, bound, d):
            side[y] = d
    n = composite = prime_before = tail = 0
    tight = []
    for x in range(1, limit+1):
        y = x
        i = 0
        first = None
        while 2*(y + side[y] - x)**2 < x:
            d = side[y]
            c = y//d
            assert c % 2 == 1 and d % (2**i)==0
            is_comp = side[c] != 1
            if is_comp:
                assert 4**i*y <= d**3
                if 4**i*y == d**3 and len(tight)<6:
                    tight.append((x,i,y,d,c))
                composite += 1
                if first is None:
                    first = i
                    prime_before += i > 0
            if i:
                assert d >= 2*last_d
                if not is_comp:
                    assert (last_c+1)%c == 0 and 2*c <= last_c+1
                    tail += 1
            last_d, last_c = d, c
            y += d
            assert y < bound
            if first is not None:
                assert 2**(3*i)*x <= (y-x)**3 * 2**first
            n += 1
            i += 1
    print("starts, slow prefixes, composite endpoints, first composite after prime, links",
          limit, n, composite, prime_before, tail)
    print("examples of equality in the local cube bound", tight)


if __name__ == "__main__":
    check(400000)
