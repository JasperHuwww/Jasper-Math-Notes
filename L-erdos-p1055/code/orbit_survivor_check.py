"""Finite audit of the possible-residue proof. Standard library only.

Letters are 2^e 3^f 5^g 7^h with e=1,2 and f,g,h in {0,1,2}.
The band is {3,5,7}. Use a rational upper bound for 1/sqrt(r).
"""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache

PRIMES = (2, 3, 5, 7)
UNITS = {p: frozenset(range(1, p)) for p in PRIMES}
LETTERS = [2**e * 3**f * 5**g * 7**h
           for e, f, g, h in product((1, 2), range(3), range(3), range(3))]


def forward(p, start, word):
    current = start
    loss = Q(1)
    cost = Q(1)
    hits = 0
    for a in word:
        if a % p:
            before = len(current)
            current = frozenset((x + 1) * pow(a, -1, p) % p
                                for x in current if x != p-1)
            if not current:
                break
            r = Q(len(current), before)
            # ((1+r)/(2r))^2 r >= 1, with exact arithmetic.
            cost *= (1+r)/(2*r)
            loss *= r
        elif p-1 in current:
            current = UNITS[p]
            if p != 2:
                cost /= 2
                hits += 1
        else:
            current = frozenset()
            break
    return current, loss, cost, hits


def backward(p, start, word):
    # A terminal value determines every earlier value, including at a hit.
    for y in UNITS[p]:
        x = y
        for a in reversed(word):
            x = (a*x-1) % p
            if x == 0:
                break
        if x in start:
            yield x, y



def local_check(p, start, depth):
    # All words over F_p, including ones outside the chosen alphabet.
    for word in product(range(p), repeat=depth):
        end, r, h, count = forward(p, start, word)
        pairs = list(backward(p, start, word))
        assert end == {y for x, y in pairs}
        if end:
            assert 0 < r <= 1 and h**2 * r >= Q(1, 4**count)
            if 0 not in word:
                assert r == Q(len({x for x, y in pairs}), len(start))
                assert len(end) == len(pairs)


@lru_cache(None)
def edge(p, start, residue):
    end, r, h, _ = forward(p, start, (residue,))
    ratio = Q(len(end), len(start))
    return end, ratio, h*ratio, r


def aggregate(start, depth):
    # Each entry records count, ordinary mass including size ratios,
    # charged mass including size ratios, and mass multiplied by loss only.
    states = {tuple(start[p] for p in PRIMES): (1, Q(1), Q(1), Q(1))}
    for step in range(1, depth+1):
        for p in PRIMES:
            local_check(p, start[p], step)
        updated = {}
        for state, (count, w, h, r) in states.items():
            for a in LETTERS:
                target = []
                base, charge, keep = w/a, h/a, r/a
                for p, s in zip(PRIMES, state):
                    end, ratio, c, t = edge(p, s, a % p)
                    if not end:
                        break
                    target.append(end)
                    base *= ratio
                    charge *= c
                    keep *= t
                else:
                    key = tuple(target)
                    n, x, y, z = updated.get(key, (0, 0, 0, 0))
                    updated[key] = (n+count, x+base, y+charge, z+keep)
        states = updated
        n, x, y, z = map(sum, zip(*states.values()))
        assert x <= 1 and y <= 1
        print(step, len(states), n, *(f"{float(u):.6f}" for u in (x, y, z)))


if __name__ == "__main__":
    print("depth states legal ordinary charged retained")
    aggregate(UNITS, 4)
    aggregate({p: frozenset(x for x in UNITS[p] if x % 2 == 1 or x == p-1)
               for p in PRIMES}, 4)
