"""Exact finite population and overlap checks for joint-lift-paths §§7–8.1.

Use two tested label pairs at primes 3 and 5. All unused bits would stay
independently fair. There are five vertices of each sign type. The monitored
edges join the first two vertices of each type. Their conditional coverage
probabilities are deliberately unequal.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

words = list(product((-1, 1), repeat=2))
vertices = [(w, i) for w in words for i in range(5)]
masks = [(), (0,), (1,), (0, 1)]
size = 2


def round_law(weights):
    # Systematic sampling on consecutive intervals of lengths in [0,1].
    cuts = [F(0)]
    keys = list(weights)
    for i in keys:
        cuts.append(cuts[-1] + weights[i])
    assert cuts[-1] == size and all(0 <= v <= 1 for v in weights.values())
    endpoints = sorted({v % 1 for v in cuts} | {F(1)})
    law = Counter()
    for lo, hi in zip(endpoints, endpoints[1:]):
        z = (lo + hi)/2
        subset = tuple(keys[j] for j in range(len(keys))
                       if any(cuts[j] < z+k < cuts[j+1] for k in range(size)))
        assert len(subset) == size
        law[subset] += hi-lo
    assert sum(law.values()) == 1
    for i, val in weights.items():
        assert sum(w for a, w in law.items() if i in a) == val
    return law


def project(word, mask):
    return tuple(word[i] for i in mask)


def test(biased):
    # The unweighted case uses all vertices. In the weighted case choose
    # either endpoint of each monitored edge, then apply seed conditioning.
    law = Counter()
    if biased:
        for state in product((0, 1), repeat=4):
            support = tuple((w, j) for i, w in enumerate(words) for j in (state[i], 2, 3, 4))
            law[support] = prod(F(2 if s == 0 else 3, 5) for s in state)
    else:
        law[tuple(vertices)] = F(1)
    t = {i: sum(w for j, w in law.items() if i in j) for i in vertices}
    assert (len(set(t.values())) > 1) == biased
    count, checks = 0, 0
    observed = {}
    for mask in masks:
        # The seed determines the two used bits. Group its possibilities by u_S.
        merged = Counter()
        for j, q in law.items():
            for word in sorted({project(w, mask) for w in words}):
                candidates = [i for i in j if project(i[0], mask) == word]
                joint = {i: q/(len(vertices)*t[i]) for i in candidates}
                mass = sum(joint.values())
                rho = {i: v/mass for i, v in joint.items()}
                subsets = round_law({i: size*r for i, r in rho.items()})
                for seed in candidates:
                    conditional = {a: v/(size*rho[seed]) for a, v in subsets.items() if seed in a}
                    assert sum(conditional.values()) == 1
                    for a, prob in conditional.items():
                        assert seed in a
                        assert all(project(i[0], mask) == word for i in a)
                        if biased:
                            assert not any((w, 0) in a and (w, 1) in a for w in words)
                        merged[a, seed[0]] += joint[seed]*prob
                        count += 1
        assert sum(merged.values()) == 1
        for sub in masks:
            if not set(sub) <= set(mask):
                continue
            actual = Counter()
            for (a, u), mass in merged.items():
                for i in a:
                    actual[i, project(u, sub)] += mass
            expected = Counter({(i, project(i[0], sub)): F(size, len(vertices)) for i in vertices})
            assert actual == expected
            if biased:
                for w in words:
                    cl = Counter()
                    for (a, u), mass in merged.items():
                        cl[project(u, sub), (w, 0) in a, (w, 1) in a] += mass
                    assert cl == observed.setdefault((w, sub), cl)
                    checks += 1
    return count, checks


if __name__ == "__main__":
    print("full-support and monitored seed cases", test(False), test(True))

