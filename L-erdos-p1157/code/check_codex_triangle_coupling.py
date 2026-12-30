"""Check sorted matching couplings and the auxiliary loss polynomial exactly."""
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_codex_diffuse_columns import partial


def check(n, m, edges, weights):
    v = [dict() for _ in range(2*n)]
    for x, i, z in edges:
        assert i not in v[x] and i not in v[n+z]
        v[x][i] = n+z
        v[n+z][i] = x
    w = sum(weights)
    r = [sum(weights[i] for i in t) for t in v]
    all_cost = success = 0
    for t, size in zip(v, r):
        hit = sum(weights[i]*weights[j]
                  for i, y in t.items() for j, z in t.items()
                  if i in v[z] and j in v[y])
        success += hit
        top = w
        cost = sumsq = 0
        for i in sorted(t, key=lambda a: -r[t[a]]):
            u = r[t[i]]
            bot = top-weights[i]
            cost += (top-u)**3-(bot-u)**3
            sumsq += weights[i]*u**2
            top = bot
        assert top == w-size
        assert 0 <= cost <= w**3-top**3-3*sumsq+3*w*hit
        all_cost += cost
    assert all_cost <= sum(3*w*w*s-3*w*s*s-2*s**3 for s in r)+3*w*success
    assert sum(2*w*s-3*s*s for s in r)+success >= 0


def main():
    count = 0
    for edges in partial(3):
        for weights in [(1, 1, 1), (3, 0, 7), (2, 5, 1)]:
            check(3, 3, edges, weights)
            count += 1
    rng = Random(698)
    for m in range(2, 15):
        for _ in range(80):
            n = rng.randrange(1, 13)
            board = [(x, i, z) for i in range(m)
                     for x, z in enumerate(rng.sample(range(n), n))
                     if rng.randrange(3)]
            check(n, m, board, [rng.randrange(12) for _ in range(m)])
            count += 1
    polynomials = 0
    for m in range(3, 251):
        value = 0
        for k in range(m+1):
            assert 6*(value-k**3) == (6*(m*m-1)*k-3*(2*m+5)*k*(k-1)
                                     -4*k*(k-1)*(k-2))
            value += (m-k)**2
            polynomials += 1
    assert Q(2, 3000**2)+Q(26, 3000) < Q(1, 100)
    assert 13**2 < 3*(13-Q(5, 2)-Q(8, 3))**2
    print(count, "weighted matchings and", polynomials, "polynomial cases passed")


if __name__ == "__main__":
    main()
