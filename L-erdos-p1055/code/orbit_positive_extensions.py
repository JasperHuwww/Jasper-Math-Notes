"""Two P1055 finite exclusions with common order limit 4620.

The first search uses nine powers of two. The second uses seven copies
of a block of ones of the same arbitrary odd width. Python 3.8+.
"""
from itertools import combinations_with_replacement
from math import prod

from orbit_positive_check import BOUND, STEPS, canonical, layers, lifts, probes

LIMIT = 4620
POWER_STEPS = STEPS + (17, 29)
BLOCK_STEPS = STEPS + (19, 17)


def odd_blocks():
    tests = list(probes(BOUND, prod(BLOCK_STEPS), LIMIT))
    m = 1
    # Group surviving widths by the multiset of shifts.
    state = {(0,) * 7: {1}}
    for t in BLOCK_STEPS:
        new = [f for f in tests if m * t % f[1] == 0 and m % f[1] != 0]
        # At a full-order prime, 2^width - 1 is nonzero for odd width.
        # Thus the full-order constraints apply to the unscaled sum.
        divisor = prod(p for p, r, _, _ in new if r == p - 1)
        checks = [f for f in new if f[1] != f[0] - 1]
        following = {}
        for x, widths in state.items():
            if m == 1:
                rows = ((0,) + y for y in combinations_with_replacement(range(t), 6)
                        if (1 + sum(1 << a for a in y)) % divisor == 0)
                choices = range(1, t, 2)
            else:
                rows = lifts(x, m, t, divisor)
                choices = [u for d in widths for u in range(d, m * t, m)]
            for y in rows:
                constraints = [(p, r, h, bad, sum(h[a % r] for a in y) % p)
                               for p, r, h, bad in checks]
                valid = {u for u in choices
                         if all((h[u % r] - 1) * s % p not in bad
                                for p, r, h, bad, s in constraints)}
                if valid:
                    following.setdefault(canonical(y, m * t), set()).update(valid)
        m *= t
        state = following
        yield m, sum(map(len, state.values()))
        if not state:
            return
    raise RuntimeError("odd block survivors remain")


if __name__ == "__main__":
    print("mode cutoff terms modulus rotated")
    tests = list(probes(BOUND, prod(POWER_STEPS), LIMIT))
    for m, state in layers(9, LIMIT, tests, POWER_STEPS):
        print("powers", LIMIT, 9, m, len(state), flush=True)
    for m, count in odd_blocks():
        print("blocks", LIMIT, 7, m, count, flush=True)
