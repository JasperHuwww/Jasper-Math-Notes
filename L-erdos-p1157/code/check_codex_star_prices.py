"""Recheck the integer prices supplied by check_codex_star_twelve.

No use of the original profile, clipping, spectrum or scoring routines
outside the price search. All arithmetic on certificate values is integral.
"""
from functools import lru_cache
from itertools import accumulate
from collections import Counter
from check_codex_star_twelve import gap


def parts(total, cap, length, square):
    if total == 0:
        yield ()
    elif total <= min(length*cap, square):
        for i in range(min(total, cap), (total-1)//length, -1):
            if i*i <= square:
                for tail in parts(total-i, i, length-1, square-i*i):
                    yield (i,)+tail


def spectra(k):
    for neg in range((k*k-1-k)//2+1):
        for a in parts(neg, k-1, 4*k-1, k*k-1-neg-k):
            remaining = 4*k-1-len(a)
            for b in parts(k+neg, k-1, remaining, k*k-1-sum(i*i for i in a)):
                yield tuple(-v for v in a)+(0,)*(remaining-len(b))+b[::-1]


@lru_cache(None)
def profiles(k, z, cap):
    for_length = k+z
    top = k-abs(z)
    data = []
    for q in range(min(cap*for_length, k*k-1)+1):
        for row in parts(q, cap, for_length, q*q):
            heads = [0]
            for i in range(1, q+1):
                heads.append(min(i*top, sum(min(v, i) for v in row)))
                if heads[-1] == q:
                    break
            sq = sum((x-y)**2 for x, y in zip(heads[1:], heads))
            data.append((row, 4*sum(l*(l+2*z) for l in row), sq, q))
    return data


@lru_cache(None)
def maximum(k, z, L, offsets, high, rate, slope):
    best = None
    for row, base, sq, q in profiles(k, z, len(offsets)-1):
        if q > L:
            continue
        score = base + 4*min(sq, (k*k+L-z*z)//2)
        score -= sum(offsets[i] for i in row)
        score -= rate*(q if z == high else -min(q, k-abs(high))) + slope*q
        best = score if best is None else max(best, score)
    return best


def verify(k, values):
    expected, (one, more, rate), slope = gap(k, values)
    L = k*k-sum(i*i for i in values)
    assert len(values) == 4*k-1 and sum(values) == k and 0 < L
    assert min(one, more, rate) >= 0 and (not rate or values.count(values[-1]) == 1)
    def price(v):
        return 0 if v < 1 else one if v == 1 else more
    result = slope*2*L
    for z, count in Counter(values).items():
        other = list(values)
        other.remove(z)
        gaps = [0]+list(accumulate(b-a for a, b in zip(other, reversed(other))))
        cap = k-z
        while 2*cap > k-z+gaps[k-z-cap]:
            cap -= 1
        # Independently solve the positive-neighbour knapsack.
        limits = {(0, 0): 0}
        for v in other:
            if v > 0:
                for (j, weight), value in list(limits.items()):
                    key = (j+1, weight+v)
                    limits[key] = max(limits.get(key, 0), value+price(v))
        budget = k-z-sum(min(0, v) for v in other)
        fees = tuple(i*price(z)-max(value for (j, weight), value in limits.items()
                                   if j <= i and i+weight <= budget) for i in range(cap+1))
        result += count*maximum(k, z, L, fees, values[-1] if rate else 0, rate, slope)
    result -= 4*(k**3+(k+3)*L-sum(i**3 for i in values))
    assert result == expected < 0, (values, result, expected)
    return result


if __name__ == "__main__":
    for k in range(2, 9):
        results = [verify(k, s) for s in spectra(k)]
        print(2*k, len(results), max(results), flush=True)
