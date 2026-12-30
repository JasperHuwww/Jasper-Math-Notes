"""Integer dual bounds for a defect at the star edge-colouring threshold.

Every score here is multiplied by four. No external solver.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement


def spectra(k):
    # Choose multiplicities at each possible nonzero deviation from k.
    # A full colour has already been handled.
    steps = [t for i in reversed(range(1, k)) for t in (i, -i)]

    def choose(i, left, budget, target, fixed):
        if abs(target) > budget or target*target > left*budget:
            return
        if i == len(steps):
            if target == 0:
                yield tuple(sorted(fixed + (0,)*left))
            return
        z = steps[i]
        for c in range(min(left, budget//(z*z))+1):
            yield from choose(i+1, left-c, budget-c*z*z, target-c*z, fixed+(z,)*c)
    yield from choose(0, 4*k-1, k*k-1, k, ())


@lru_cache(None)
def profiles(k, z, cap):
    # The degree list is sorted, so only finitely many histograms are needed.
    out = []
    for row in combinations_with_replacement(range(cap+1), k+z):
        q = sum(row)
        s = sum(t*t for t in row)
        conjugate = [sum(t >= i for t in row) for i in range(1, cap+1)]
        h = k-abs(z)
        clipped = []
        carry = 0
        for f in conjugate:
            take = min(h, carry+f)
            clipped.append(take)
            carry += f-take
        while carry:
            take = min(h, carry)
            clipped.append(take)
            carry -= take
        assert sum(clipped) == q and clipped == sorted(clipped, reverse=True)
        out.append((q, s+2*z*q, sum(t*t for t in clipped), row))
    return out


def environment(k, spectrum, z):
    others = list(spectrum)
    others.remove(z)
    def allowed(t):
        m = k-z-t
        return 2*t <= k-z + sum(others[len(others)-m:])-sum(others[:m])
    cap = max(t for t in range(k-z+1) if allowed(t))
    return cap

def fees(k, spectrum, z, cap, first, rest):
    if first == rest == 0:
        return (0,)*(cap+1)
    others = list(spectrum)
    others.remove(z)
    neg = sum(-w for w in others if w < 0)
    ones = others.count(1)
    larger = sorted(w for w in others if w > 1)
    price = (0 if z <= 0 else first if z == 1 else rest)
    def fee(t):
        # A graph with t edges incident at c requires all their distinct
        # other ends to fit in the palette subject to the total excess.
        budget = k-z+neg-t
        value = max(first*i+rest*j
                    for i in range(min(t, ones)+1)
                    for j in range(min(t-i, len(larger))+1)
                    if i+sum(larger[:j]) <= budget)
        return price*t-value
    return tuple(fee(t) for t in range(cap+1))


@lru_cache(None)
def local(k, z, L, fee, special):
    # Optimize at every total q before taking the affine majorant.
    best = {}
    for q, value, upper, row in profiles(k, z, len(fee)-1):
        if q > L:
            continue
        score = 4*(value + min(upper, (k*k+L-z*z)//2))
        if any(fee):
            score -= sum(fee[t] for t in row)
        if special:
            high, weight = special
            score -= weight*(q if z == high else -min(q, k-abs(high)))
        if q not in best or best[q] < score:
            best[q] = score
    return tuple(max(score-a*q for q, score in best.items()) for a in range(4*k, 4*k+17))


def gap(k, spec):
    L = k*k-sum(t*t for t in spec)
    assert L > 0 and sum(spec) == k and len(spec) == 4*k-1
    target = 4*(k**3 - sum(t**3 for t in spec) + (k+3)*L)
    answer = None
    data = [(z, count, environment(k, spec, z)) for z, count in Counter(spec).items()]
    menu = [(0, 0, 0), (4, 4, 0), (6, 6, 0), (4, 8, 0),
            (4, 6, 0), (4, 5, 8)]
    for first, rest, weight in menu:
        if weight and spec.count(max(spec)) != 1:
            continue
        special = (max(spec), weight) if weight else None
        test = [2*L*a-target for a in range(4*k, 4*k+17)]
        for z, count, cap in data:
            fee = fees(k, spec, z, cap, first, rest)
            test = [x+count*y for x, y in zip(test, local(k, z, L, fee, special))]
        cur = (min(test), (first, rest, weight), 4*k+test.index(min(test)))
        if answer is None or cur < answer:
            answer = cur
        if answer[0] < 0:
            break
    return answer


def run(k):
    scores = [(gap(k, s), s) for s in spectra(k)]
    if not scores:
        return
    bad = [s for a, s in scores if a[0] >= 0]
    print("order", 2*k, "spectra", len(scores), "nonnegative", len(bad),
          "prices", dict(Counter(a[1] for a, s in scores)), "worst", max(scores), flush=True)
    return bad


if __name__ == "__main__":
    for k in range(2, 9):
        assert not run(k)
