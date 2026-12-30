"""Finite checks for parallel-fillings.md and the counterexample in binary-factors.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

stats = Counter()
rng = Random(1157777)


def split_check(m):
    # All stages 0^m -> ... -> 01...(m-1), with the new letter merged into 0.
    for b in range(1, m):
        w = (0,)*(m-b)+tuple(range(1, b+1))
        v = list(w)
        v.remove(0)
        v.remove(b)
        eta = lambda a: 0 if a == b else a
        reps = {}
        for u in set(permutations(w)):
            for j in range(m):
                pair = (u[:j]+u[j+1:], (u[j],)+tuple(v))
                content = tuple(sorted(tuple(sorted(t)) for t in pair))
                assert reps.setdefault(eta(u[j]), content) == content
                assert Counter(pair[0]+pair[1]) == Counter(w+tuple(v))
                stats['split_slots'] += 1
        assert len(reps) == b
    for pi in permutations(range(m)):
        # Stabilizer of m-1 acting on the values of pi on the left.
        def s(j, a):
            return m-1 if a == j else (j if a == m-1 else a)
        for j in range(m):
            p = tuple(s(j, i) for i in pi)
            assert p.index(m-1) == pi.index(j)
            assert tuple(s(j, i) for i in range(m)).index(m-1) == j
            stats['orbit_indices'] += 1


def maps(d, e):
    # Table indexed by the nonzero bit vectors. Keep a dummy zero entry.
    n = 2**e-1
    for basis in permutations(range(1, n+1), d):
        values = [0]
        for a in basis:
            if a in values:
                break
            values += [a ^ b for b in values]
        if len(values) == 2**d:
            yield values


def pattern(typ, a, b):
    c = a ^ b
    assert a and b and c
    return {'A': (a, b, a, b), 'C': (a, c, b, a),
            'D': (b, a, a, c), 'O': (a, a, b, b)}[typ]


def kind(row):
    x, u, y, v = row
    mul = lambda a, b: (a ^ b) if a != b else a
    assert mul(u, y) == mul(x, v)
    if x == u:
        return 'O' if x != y else 'T'
    assert len({x, u, y, v}) == (2 if x == y else 3)
    if x == y:
        assert u == v
        return 'A'
    if u == y:
        return 'D'
    assert x == v
    return 'C'


def images(d, e):
    small, large = 2**d-1, 2**e-1
    g = range(1, small+1)
    pairs = list(permutations(g, 2))
    hits = {pair: Counter() for pair in pairs}
    total = 0
    for f in maps(d, e):
        total += 1
        for a, b in pairs:
            x, y = f[a], f[b]
            hits[a, b][x, y] += 1
            assert x ^ y == f[a ^ b]
        stats['linear_maps'] += 1
    for a, b in pairs:
        assert len(hits[a, b]) == large*(large-1)
        assert set(hits[a, b].values()) == {total//(large*(large-1))}
    stats['pair_images'] += total*len(pairs)
    return hits


def profiles():
    # A finite planted family of profiles with equal active sizes but unequal lengths.
    # This tests the final lifting and symbol choices, not the general Ramsey assertion.
    n = 7
    g = range(1, n+1)
    all_maps = list(maps(3, 3))
    pairs = list(permutations(g, 2))
    for q in range(1, 7):
        for h in (1, 2, 4):
            groups = []
            for j in range(2*q+1):
                ids = [rng.choice(all_maps) for _ in range(h)]
                slots = ids + [rng.choice(pairs) for _ in range(j % 4)]
                rng.shuffle(slots)
                labels = [rng.randrange(q) for _ in range(n+1)]
                a, b = next((a, b) for a, b in pairs if labels[a] == labels[b])
                groups.append((slots, labels[a], a, b))
            agreed = next(c for c in range(q) if sum(t[1] == c for t in groups) >= 3)
            chosen = [i for i, t in enumerate(groups) if t[1] == agreed][:3]
            outputs = []
            for j, (slots, _, a, b) in enumerate(groups):
                typ = 'ADC'[chosen.index(j)] if j in chosen else 'O'
                z = pattern(typ, a, b)
                for f in slots:
                    if isinstance(f, tuple):
                        outputs.append(pattern('O', *f))
                    else:
                        outputs.append(tuple(f[v] for v in z))
            cnt = Counter(map(kind, outputs))
            assert all(cnt[t] == h for t in 'ADC')
            assert cnt['O'] == len(outputs)-3*h
            stats['profile_lifts'] += 1
            for b in (31, 127, 511):
                if len(outputs) > h*(b+1):
                    continue
                total = Q(1, b*b)
                for t in 'ADCO':
                    rate = Q(len(outputs), h*(b+1))
                    mass = (1-Q(1, b*b))*(rate*Q(cnt[t], len(outputs))+
                                             (1-rate)*(t == 'O'))
                    assert mass/(b*(b-1)) == Q(b-2 if t == 'O' else 1, b**3)
                    total += mass
                    stats['type_probabilities'] += 1
                assert total == 1


def law():
    # Fixed template with several different source pairs and active multipliers.
    choices = [(3, 3), (3, 4), (3, 5)]
    for d, e in choices:
        n = 2**e-1
        hist = images(d, e)
        h = 2
        order = 'ACDODOOACO'
        assert Counter(order) == Counter(A=h, C=h, D=h, O=len(order)-3*h)
        dist = Counter()
        for typ in order:
            a, b = rng.choice(list(hist))
            c = hist[a, b]
            k = sum(c.values())
            for pair, num in c.items():
                p = pattern(typ, *pair)
                assert kind(p) == typ
                dist[p] += (1-Q(1, n*n))*Q(1, h*(n+1))*Q(num, k)
        for x in range(1, n+1):
            dist[x, x, x, x] += Q(1, n**3)
            for y in range(1, n+1):
                if x != y:
                    dist[x, x, y, y] += ((1-Q(1, n*n))*(1-Q(len(order), h*(n+1)))/
                                          (n*(n-1)))
        assert sum(dist.values()) == 1 and len(dist) == 4*n*(n-1)+n
        for p, q in dist.items():
            assert q == Q(n-2 if kind(p) == 'O' else 1, n**3)
            stats['law_atoms'] += 1


def counterexample(b):
    # Enumerate each atom then count the words with a single good diagonal per slot.
    states = Counter({(0,)*4: 1})
    base = Counter()
    for x, y, z in product(range(3), repeat=3):
        mass = (b-1 if z else 2 if x == y else (b-1)*(b-2))
        u, v = (x+z) % 3, (y+z) % 3
        cells = ((x, y), (u, y), (x, v), (u, v))
        signs = tuple(int(a == c) if a != c or not a else 2 for a, c in cells)
        base[signs] += mass
    assert sum(base.values()) == 6*b*b
    for _ in range(b):
        tmp = Counter()
        for p, u in states.items():
            for r, v in base.items():
                t = tuple(min(2, a+c) for a, c in zip(p, r))
                tmp[t] += u*v
        states = tmp
    tot = (6*b*b)**b
    one = Q(sum(x for p, x in states.items() if p[0] == 1), tot)
    four = Q(states[1, 1, 1, 1], tot)
    assert one == Q(b-1, b)**(b-1)/3
    assert four == one*Q(b-2, b)**(b-1)/b
    stats['bad_laws'] += 1


if __name__ == '__main__':
    for m in range(2, 8):
        split_check(m)
    profiles()
    law()
    for b in (7, 15, 31, 63, 127):
        counterexample(b)
    print(dict(stats))
